
"""Face detection using Haar Cascade classifier."""

import cv2

import config


class FaceDetector:
    """Haar Cascade face detector.
    
    Uses OpenCV's pre-trained Haar Cascade classifier to detect frontal faces
    in each frame. Parameters are drawn from config for easy tuning.
    """

    def __init__(self, scale_factor=None, min_neighbors=None):
        """Initialize the face detector.
        
        Parameters
        ----------
        scale_factor : float | None
            Image pyramid scale factor. Lower = more thorough but slower.
            Defaults to config.FACE_SCALE_FACTOR.
        min_neighbors : int | None
            Minimum neighbors for cascade detection. Higher = more restrictive.
            Defaults to config.FACE_MIN_NEIGHBORS.
        """
        self.scale_factor = (
            scale_factor if scale_factor is not None else config.FACE_SCALE_FACTOR
        )
        self.min_neighbors = (
            min_neighbors if min_neighbors is not None else config.FACE_MIN_NEIGHBORS
        )
        self.cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

    def detect(self, frame):
        """Detect faces in a frame.
        
        Parameters
        ----------
        frame : ndarray
            BGR image frame from OpenCV.
            
        Returns
        -------
        ndarray
            Array of detected face rectangles as (x, y, w, h) tuples.
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = self.cascade.detectMultiScale(
            gray,
            self.scale_factor,
            self.min_neighbors
        )

        return faces
