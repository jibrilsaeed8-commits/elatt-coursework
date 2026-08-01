"""Configuration for VisionGuard AI.

Tunable parameters for detection sensitivity, model selection, and UI behavior.
Edit these values to customize the application for your environment.
"""

# ============================================================================
# MOTION DETECTION
# ============================================================================
# Gaussian blur kernel size (must be odd). Larger = smoother but slower.
MOTION_BLUR_KSIZE = (21, 21)

# Difference threshold for binary thresholding (0-255). Lower = more sensitive.
MOTION_THRESHOLD = 25

# Minimum contour area to trigger motion (pixels^2). Lower = catches smaller
# movements but increases false positives.
MOTION_CONTOUR_AREA = 1500

# Duration to keep "MOTION DETECTED" banner on screen after motion stops (sec).
# Prevents flicker from frame-diff motion being only true while actively moving.
MOTION_BANNER_PERSIST_SECONDS = 1.5

# ============================================================================
# FACE DETECTION
# ============================================================================
# Cascade classifier scale factor (1.0-2.0). Lower = thorough but slower.
FACE_SCALE_FACTOR = 1.3

# Minimum neighbors for cascade detection (3-10). Higher = stricter, fewer false positives.
FACE_MIN_NEIGHBORS = 5

# ============================================================================
# OBJECT DETECTION (YOLOv11)
# ============================================================================
# Model size (pick ONE of the following):
#   yolo11n.pt  — nano,   ~6 MB,   fastest, lower accuracy
#   yolo11s.pt  — small,  ~22 MB
#   yolo11m.pt  — medium, ~50 MB   ← current (good balance)
#   yolo11l.pt  — large,  ~80 MB   (slower, higher accuracy)
# Smaller = faster but fewer detections; larger = slower but more accurate.
YOLO_MODEL = "yolo11m.pt"

# Confidence threshold (0.0-1.0). Higher = stricter, fewer false positives but
# may miss distant/partially-visible objects.
YOLO_CONF = 0.4

# Inference resolution (320, 640, 1280). Higher = slower but more accurate for
# small objects. Default is 640; use 1280 for detailed environments.
YOLO_IMGSZ = 1280

# Run YOLO every N frames (throttle due to slow inference). Higher = faster UI
# but less frequent object detection. 12 = ~every 0.4 sec at 30 FPS.
YOLO_EVERY_N_FRAMES = 12

# ============================================================================
# DATABASE
# ============================================================================
# Event log database filename.
DB_PATH = "visionguard.db"

# ============================================================================
# EVENT LOGGING
# ============================================================================
# Cooldown between repeated events (seconds). Prevents log spam when same event
# fires repeatedly (e.g., person stays in frame triggering face detection repeatedly).
COOLDOWN_SECONDS = 5

# ============================================================================
# UI
# ============================================================================
# UI refresh rate (milliseconds). 33 ms ≈ 30 FPS. Lower = smoother but uses more CPU.
UI_REFRESH_MS = 33
