
"""Camera system wrapper with multi-backend support."""

import cv2

# Hush OpenCV's verbose VideoIO warnings — MSMF / DSHOW backends like to
# spam stderr on every failed grabFrame, which floods the terminal when a
# camera opens but can't deliver frames. We surface our own clear error
# message via DetectionWorker.error_message instead.
try:
    cv2.setLogLevel(cv2.LOG_LEVEL_ERROR)  # OpenCV >= 4.7
except AttributeError:
    pass

# Preferred backends on Windows, in order. CAP_DSHOW (DirectShow) is far
# more reliable than CAP_MSMF for built-in laptop webcams and most USB
# cameras. We try each in order until one delivers a real frame.
_BACKEND_PREFERENCES = [
    (cv2.CAP_DSHOW, "DirectShow"),
    (cv2.CAP_MSMF,  "Media Foundation"),
    (cv2.CAP_ANY,   "default"),
]


class CameraSystem:
    """Multi-backend camera wrapper.
    
    Attempts to open the camera using DirectShow first (most reliable on Windows),
    falls back to Media Foundation, then tries default. Validates each backend
    by confirming we can actually read a frame.
    """

    def __init__(self, device_index: int = 0):
        """Initialize camera system.
        
        Parameters
        ----------
        device_index : int
            Index of the camera device to use (0 = default).
        """
        self.cap = None
        self.running = False
        self.device_index = device_index
        self.backend_name = None  # populated by start()

    def start(self):
        """Open the webcam, trying multiple backends until one delivers a frame.

        Raises RuntimeError with a clear message if every backend fails.
        """
        errors = []
        for backend, name in _BACKEND_PREFERENCES:
            cap = cv2.VideoCapture(self.device_index, backend)
            if not cap.isOpened():
                cap.release()
                errors.append(f"{name}: could not open device")
                continue

            # The camera might "open" but fail to deliver frames (the MSMF
            # bug Jibril hit). Confirm we can actually read one frame
            # before accepting this backend.
            ok, _ = cap.read()
            if not ok:
                cap.release()
                errors.append(f"{name}: opened but cannot read frames")
                continue

            self.cap = cap
            self.backend_name = name
            self.running = True
            return

        raise RuntimeError(
            "Could not open camera (index {}). Tried: {}. "
            "Check Windows Settings → Privacy & security → Camera is enabled, "
            "and that no other app (Teams, Zoom, browser tab) is using the webcam."
            .format(self.device_index, "; ".join(errors))
        )

    def stop(self):
        """Close the camera connection."""
        self.running = False

        if self.cap:
            self.cap.release()

    def get_frame(self):
        """Read a single frame from the camera.
        
        Returns
        -------
        ndarray | None
            BGR frame if successful, None otherwise.
        """
        if not self.cap:
            return None

        success, frame = self.cap.read()

        if success:
            return frame

        return None
