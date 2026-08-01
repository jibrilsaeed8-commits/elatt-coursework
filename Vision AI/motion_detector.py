
"""Frame-difference motion detection."""

import cv2

import config


class MotionDetector:
    """Frame-difference motion detector.
    
    Detects motion by computing the absolute difference between consecutive
    frames, thresholding, and looking for contours above a minimum area.
    """

    def __init__(self, blur_ksize=None, threshold=None, min_contour_area=None):
        """Initialize the motion detector.
        
        Parameters
        ----------
        blur_ksize : tuple | None
            Gaussian blur kernel size. Defaults to config.MOTION_BLUR_KSIZE.
        threshold : int | None
            Difference threshold for binary thresholding. Defaults to config.MOTION_THRESHOLD.
        min_contour_area : int | None
            Minimum contour area to trigger motion. Defaults to config.MOTION_CONTOUR_AREA.
        """
        # Pull defaults from config so live edits to config.py take effect.
        self.blur_ksize = blur_ksize if blur_ksize is not None else config.MOTION_BLUR_KSIZE
        self.threshold = threshold if threshold is not None else config.MOTION_THRESHOLD
        self.min_contour_area = (
            min_contour_area if min_contour_area is not None else config.MOTION_CONTOUR_AREA
        )
        self.previous = None

    def detect(self, frame):
        """Detect motion in a frame.
        
        Parameters
        ----------
        frame : ndarray
            BGR image frame from OpenCV.
            
        Returns
        -------
        bool
            True if motion was detected, False otherwise.
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, self.blur_ksize, 0)

        motion = False

        if self.previous is None:
            self.previous = gray
            return motion

        diff = cv2.absdiff(self.previous, gray)
        thresh = cv2.threshold(diff, self.threshold, 255, cv2.THRESH_BINARY)[1]

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for c in contours:
            if cv2.contourArea(c) > self.min_contour_area:
                motion = True

        self.previous = gray

        return motion
