"""
detection_worker.py — Background detection thread for VisionGuard AI.

Architecture overview
---------------------
DetectionWorker owns all the heavy-lifting objects (camera, detectors,
event logger) and runs an infinite loop on a daemon thread.  For each
frame it:
  1. Runs motion + face detection.
  2. Submits a frame to the async YOLO background thread every Nth frame
     (config.YOLO_EVERY_N_FRAMES); reads the latest completed result each
     frame so overlays never blink and the loop is never blocked.
  3. Logs events via EventLogger (cooldown + DB flush).
  4. Draws overlays (cv2 only — no Tkinter touches).
  5. Pushes the rendered frame + snapshot counts into a queue.Queue(maxsize=1)
     using drop-oldest semantics so the UI always gets the freshest frame.

snapshot_counts design
----------------------
Each queue item is a 2-tuple: ``(frame_bgr_with_overlays, snapshot_counts)``.

``snapshot_counts`` is a plain dict::

    {
        "motion": bool,          # True if motion was detected this frame
        "faces": int,            # number of face detections this frame
        "objects_by_class": dict # label -> count  (always {} until Task 5)
    }

The UI reads this dict but ALSO calls ``analytics.stats()`` to get the
cumulative totals shown in the sidebar.  snapshot_counts is therefore just
a per-frame signal, not a replacement for analytics.

Threading contract
------------------
* DetectionWorker NEVER touches any Tkinter widget or calls any Tkinter
  function.  All cv2 / numpy work is done here; PIL / ImageTk work is done
  in the Tk main thread inside ui.py.
* The queue is the only shared state between worker and UI.
"""

import queue
import threading
import time

import cv2

import config
from camera import CameraSystem
from motion_detector import MotionDetector
from face_detector import FaceDetector
from event_logger import EventLogger
from object_detector import ObjectDetector

# How many frames to skip between YOLO runs (from config).
# YOLO_EVERY_N_FRAMES is also used as the guard below even though Task 4
# does not wire up any ObjectDetector.
_YOLO_EVERY_N_FRAMES = config.YOLO_EVERY_N_FRAMES


class DetectionWorker(threading.Thread):
    """Background thread that captures frames and runs all detectors.

    Parameters
    ----------
    frame_queue : queue.Queue | None
        If provided, the worker pushes rendered frames here.  If None a
        new ``queue.Queue(maxsize=1)`` is created automatically.  Pass an
        explicit queue when the UI needs to share the reference.
    """

    def __init__(
        self,
        frame_queue: "queue.Queue | None" = None,
        object_detector: "ObjectDetector | None" = None,
    ):
        super().__init__(daemon=True, name="DetectionWorker")

        # ---- Detection sub-systems ----
        self.camera = CameraSystem()
        self.motion_detector = MotionDetector()
        self.face_detector = FaceDetector()

        # ObjectDetector: uses lazy loading so model weights are only fetched
        # on the first inference call.  Accept an injectable instance so tests
        # can pass a stub without loading real weights.
        self.object_detector: ObjectDetector = (
            object_detector if object_detector is not None else ObjectDetector()
        )
        # Spawn the background YOLO thread so the capture loop is never blocked
        # by a ~300 ms inference call.
        self.object_detector.start()

        # ---- Event persistence ----
        self.event_logger = EventLogger()

        # ---- Frame queue (drop-oldest semantics, capacity=1) ----
        self.frame_queue: queue.Queue = (
            frame_queue if frame_queue is not None else queue.Queue(maxsize=1)
        )

        # ---- Control ----
        self._stop_event = threading.Event()
        self._frame_idx = 0

        # ---- Motion banner persistence ----
        # Frame-diff motion is only True while you're actively moving, which
        # makes the banner flicker.  Track the wall-clock time of the last
        # motion event so we can keep the banner on screen for a short tail.
        self._last_motion_time: float = 0.0

        # ---- Error reporting ----
        # Set to a non-None string if the worker encounters a fatal error
        # (e.g. camera failed to open).  The UI polls this each tick.
        self.error_message: "str | None" = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def stop(self, timeout: float = 2.0) -> None:
        """Signal the worker to stop and wait up to *timeout* seconds."""
        self._stop_event.set()
        self.object_detector.stop()
        self.join(timeout=timeout)

    # ------------------------------------------------------------------
    # Thread entry point
    # ------------------------------------------------------------------

    def run(self) -> None:
        """Main detection loop.  Runs until stop() is called."""
        try:
            self.camera.start()
        except Exception as exc:
            self.error_message = str(exc)
            return

        # Watchdog: if the camera opens but never delivers a frame, bail out
        # within ~2 seconds instead of spinning forever spamming warnings.
        consecutive_none = 0
        MAX_CONSECUTIVE_NONE = 200  # ~2 s at sleep(0.01)

        try:
            while not self._stop_event.is_set():
                frame = self.camera.get_frame()

                if frame is None:
                    consecutive_none += 1
                    if consecutive_none >= MAX_CONSECUTIVE_NONE:
                        self.error_message = (
                            "Camera opened but is not delivering frames. "
                            "Check Windows camera privacy settings, or close "
                            "any other app (Teams/Zoom/browser) that may be "
                            "holding the webcam."
                        )
                        return
                    # Camera not ready yet — avoid busy-spin.
                    time.sleep(0.01)
                    continue

                consecutive_none = 0  # reset on successful frame

                self._frame_idx += 1
                frame_idx = self._frame_idx

                # ---- Motion detection ----
                motion_detected: bool = self.motion_detector.detect(frame)

                # ---- Face detection ----
                faces = self.face_detector.detect(frame)
                # detectMultiScale may return an ndarray or a tuple; normalise
                # to a plain list of (x, y, w, h) tuples so downstream code
                # is consistent.
                try:
                    face_list = [tuple(f) for f in faces]
                except TypeError:
                    face_list = []

                # ---- Object detection ----
                # Submit a frame to the background YOLO thread every N frames
                # (no point flooding it at 30 fps when it runs at ~3 fps).
                if frame_idx % _YOLO_EVERY_N_FRAMES == 0:
                    self.object_detector.submit_frame(frame)
                # Always read the latest completed results — cheap (lock + copy).
                objects = self.object_detector.get_latest_results()

                # ---- Event logging ----
                events = self.event_logger.process(motion_detected, face_list, objects)
                self.event_logger.flush(events)

                # ---- Draw overlays on a copy (pure cv2 — no Tkinter) ----
                rendered = frame.copy()

                # Motion banner persists for a short tail after motion stops,
                # so it doesn't flicker on/off every frame you pause moving.
                if motion_detected:
                    self._last_motion_time = time.time()
                if time.time() - self._last_motion_time < config.MOTION_BANNER_PERSIST_SECONDS:
                    cv2.putText(
                        rendered,
                        "MOTION DETECTED",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 0, 255),  # red (BGR)
                        3,
                    )

                for (x, y, w, h) in face_list:
                    cv2.rectangle(
                        rendered,
                        (x, y),
                        (x + w, y + h),
                        (0, 255, 0),  # green (BGR)
                        2,
                    )

                # ---- Object overlays ----
                # objects is always a list (possibly empty) — draw directly.
                for obj_label, obj_conf, (ox, oy, ow, oh) in objects:
                    # Cyan-yellow colour (BGR) to distinguish from face-green.
                    cv2.rectangle(
                        rendered,
                        (ox, oy),
                        (ox + ow, oy + oh),
                        (0, 200, 255),  # cyan-yellow (BGR)
                        2,
                    )
                    cv2.putText(
                        rendered,
                        f"{obj_label} {obj_conf:.2f}",
                        (ox, max(oy - 6, 0)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        (0, 200, 255),
                        2,
                    )

                # ---- Build per-frame snapshot counts ----
                # objects is always a list — build counts directly.
                objects_by_class: dict = {}
                for label, _confidence, _bbox in objects:
                    objects_by_class[label] = objects_by_class.get(label, 0) + 1

                snapshot_counts = {
                    "motion": motion_detected,
                    "faces": len(face_list),
                    "objects_by_class": objects_by_class,
                }

                # ---- Push to queue (drop-oldest) ----
                # If the queue is full, drain the stale frame before putting
                # the new one so the UI always gets the freshest result.
                try:
                    self.frame_queue.put_nowait((rendered, snapshot_counts))
                except queue.Full:
                    try:
                        self.frame_queue.get_nowait()
                    except queue.Empty:
                        pass
                    self.frame_queue.put_nowait((rendered, snapshot_counts))

        finally:
            self.camera.stop()
