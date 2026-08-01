"""
object_detector.py — Lazy-loading YOLOv8 wrapper for VisionGuard AI.

The model is NOT loaded at construction time.  The first call to detect()
(synchronous path) or the first inference on the background thread
(async path) triggers _ensure_loaded(), which imports ultralytics and
instantiates the YOLO model.  This keeps app startup fast and lets unit
tests that don't exercise real inference skip the ~6 MB weight download.

Async API (non-blocking)
------------------------
Call ``start()`` once to spawn a daemon thread.  Feed frames via
``submit_frame(frame)`` and read back results with ``get_latest_results()``.
Call ``stop()`` during shutdown.

The synchronous ``detect(frame)`` method is retained for backwards
compatibility (used by the @pytest.mark.slow test).
"""

import queue
import threading

import config


class ObjectDetector:
    """Thin wrapper around ultralytics.YOLO with lazy model loading.

    Parameters
    ----------
    model_name : str | None
        Path or name of the YOLO model weights file (e.g. ``"yolov8n.pt"``).
        Defaults to ``config.YOLO_MODEL`` when None.
    conf_threshold : float | None
        Minimum confidence score to include a detection.
        Defaults to ``config.YOLO_CONF`` when None.
    """

    def __init__(self, model_name=None, conf_threshold=None, imgsz=None):
        self.model_name: str = model_name if model_name is not None else config.YOLO_MODEL
        self.conf_threshold: float = (
            conf_threshold if conf_threshold is not None else config.YOLO_CONF
        )
        # Inference resolution. Higher = more accurate but slower.
        self.imgsz: int = imgsz if imgsz is not None else getattr(config, "YOLO_IMGSZ", 640)
        # Model is intentionally NOT loaded here (lazy, first-inference load).
        self._model = None

        # --- Async background-thread state ---
        self._input_queue: queue.Queue = queue.Queue(maxsize=1)
        self._stop_event: threading.Event = threading.Event()
        self._latest_results: list = []
        self._results_lock: threading.Lock = threading.Lock()
        self._thread: "threading.Thread | None" = None

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _ensure_loaded(self) -> None:
        """Load YOLO weights on first call (no-op on subsequent calls)."""
        if self._model is None:
            from ultralytics import YOLO  # local import keeps startup fast

            self._model = YOLO(self.model_name)

    def _run_inference(self, frame) -> list:
        """Run YOLO inference on *frame* and return detections.

        Separated from detect() so tests can stub just this method without
        needing to mock the full synchronous path.
        """
        self._ensure_loaded()

        results = self._model(
            frame,
            conf=self.conf_threshold,
            imgsz=self.imgsz,
            verbose=False,
        )

        if not results:
            return []

        boxes = results[0].boxes
        if boxes is None:
            return []

        detections = []
        for box in boxes:
            confidence = float(box.conf[0])
            if confidence < self.conf_threshold:
                continue

            class_id = int(box.cls[0])
            label = self._model.names[class_id]

            x1, y1, x2, y2 = box.xyxy[0].tolist()
            x = int(x1)
            y = int(y1)
            w = int(x2 - x1)
            h = int(y2 - y1)

            detections.append((label, confidence, (x, y, w, h)))

        return detections

    def _worker_loop(self) -> None:
        """Background thread: pull frames, run inference, store results."""
        while not self._stop_event.is_set():
            try:
                frame = self._input_queue.get(timeout=0.1)
            except queue.Empty:
                # No frame yet — loop back and check stop_event.
                continue

            detections = self._run_inference(frame)

            with self._results_lock:
                self._latest_results = detections

    # ------------------------------------------------------------------
    # Public API — synchronous (backwards-compatible)
    # ------------------------------------------------------------------

    def detect(self, frame) -> list:
        """Run object detection on *frame* synchronously and return detections.

        Parameters
        ----------
        frame : numpy.ndarray
            BGR image array (as returned by OpenCV).

        Returns
        -------
        list[tuple[str, float, tuple[int, int, int, int]]]
            Each element is ``(label, confidence, (x, y, w, h))`` where
            ``x, y`` is the top-left corner and ``w, h`` are width/height,
            all in pixels (ints).  Returns an empty list when no objects
            are detected or on edge-case results.

        Notes
        -----
        This method is synchronous — it blocks until inference completes
        (~300 ms on CPU with yolov8m).  Prefer the async API
        (``start`` / ``submit_frame`` / ``get_latest_results``) in the
        main capture loop.
        """
        return self._run_inference(frame)

    # ------------------------------------------------------------------
    # Public API — async (non-blocking background thread)
    # ------------------------------------------------------------------

    def start(self) -> None:
        """Spawn the background inference thread (idempotent)."""
        if self._thread is not None and self._thread.is_alive():
            return  # already running
        self._stop_event.clear()
        self._thread = threading.Thread(
            target=self._worker_loop,
            daemon=True,
            name="ObjectDetectorWorker",
        )
        self._thread.start()

    def stop(self, timeout: float = 2.0) -> None:
        """Signal the background thread to stop and wait up to *timeout* s."""
        self._stop_event.set()
        if self._thread is not None:
            self._thread.join(timeout=timeout)
            self._thread = None

    def submit_frame(self, frame) -> None:
        """Push *frame* onto the inference queue (drop-oldest if full).

        Parameters
        ----------
        frame : numpy.ndarray
            BGR image array.  A new frame replaces any unprocessed stale
            frame already waiting in the queue.
        """
        try:
            self._input_queue.put_nowait(frame)
        except queue.Full:
            # Drain the stale frame and replace it with the new one.
            try:
                self._input_queue.get_nowait()
            except queue.Empty:
                pass
            self._input_queue.put_nowait(frame)

    def get_latest_results(self) -> list:
        """Return a snapshot of the most recent inference results.

        Returns
        -------
        list[tuple[str, float, tuple[int, int, int, int]]]
            The last completed inference result, or ``[]`` if no inference
            has finished yet.  Thread-safe; takes a brief lock.
        """
        with self._results_lock:
            return list(self._latest_results)
