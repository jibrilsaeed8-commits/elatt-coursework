# VisionGuard AI

Real-time security monitoring desktop application for Windows. Combines motion detection, face detection, and YOLOv11 object detection in a live Tkinter dashboard. All detections are logged to a local SQLite database for audit trails.

**Features:**
- ✅ Live camera feed with real-time overlays
- ✅ Motion detection via frame differencing
- ✅ Face detection using Haar Cascade classifiers
- ✅ Object detection using YOLOv11m (configurable)
- ✅ Event logging with cooldown-based deduplication
- ✅ Analytics dashboard showing detection counts
- ✅ Multi-backend camera support (DirectShow, Media Foundation)
- ✅ Asynchronous inference to keep UI responsive

## Quick Start (5 minutes)

### 1. Prerequisites
- Windows 10/11
- Python 3.10+ (download from [python.org](https://www.python.org/downloads/))
- Webcam or USB camera

### 2. Clone and Setup
```bash
# Create virtual environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run
```bash
python main.py
```

**That's it!** The app will:
- Auto-download YOLOv11m weights (~39 MB) on first launch
- Create a database for event logging
- Start the Tkinter dashboard

## System Requirements

- Windows 10/11
- Python 3.10+
- Webcam or USB camera
- 4GB RAM minimum (8GB+ recommended for YOLOv11m)

## Configuration

Edit `config.py` to customize detection sensitivity and model:

```python
# Use lighter/faster model
YOLO_MODEL = "yolo11n.pt"  # 6MB vs 50MB default

# Reduce inference resolution for speed
YOLO_IMGSZ = 640  # default 1280

# Increase motion sensitivity
MOTION_THRESHOLD = 15  # default 25
```

For detailed tuning options, see the **Settings Reference** section below.

## Running with VS Code

1. **Select Python interpreter:** `Ctrl+Shift+P` → "Python: Select Interpreter"
2. **Choose:** `.venv/Scripts/python.exe`
3. **Press F5** or click Run

## Testing

```bash
# Fast unit tests only (no model loading)
pytest

# Include YOLO smoke test (loads model, ~30 seconds)
pytest -m slow
```

## File Reference

| File | Purpose |
|------|---------|
| `main.py` | Application entry point (creates Tkinter root window) |
| `ui.py` | Tkinter dashboard: controls, live feed, analytics sidebar |
| `detection_worker.py` | Background thread: camera capture loop + detector orchestration |
| `camera.py` | OpenCV camera wrapper with multi-backend fallback |
| `motion_detector.py` | Frame-difference motion detection |
| `face_detector.py` | Haar Cascade face detection |
| `object_detector.py` | YOLOv11 wrapper with lazy loading + async inference thread |
| `event_logger.py` | Cooldown-based event deduplication |
| `database.py` | SQLite event log schema + query functions |
| `analytics.py` | Event statistics for the dashboard |
| `config.py` | Configurable constants (thresholds, model names, paths) |
| `tests/` | Pytest suite (unit + integration tests) |

## Architecture

```
UI Thread (Tkinter)
  ↓ [queue.Queue]
Detection Worker (daemon thread)
  ├─ CameraSystem (OpenCV)
  ├─ MotionDetector (frame differencing)
  ├─ FaceDetector (Haar Cascade)
  ├─ ObjectDetector (YOLOv11)
  │  └─ [Async inference thread]
  ├─ EventLogger (cooldown + dedup)
  └─ Database (SQLite)
```

## Settings Reference

### Motion Detection
- `MOTION_BLUR_KSIZE`: Gaussian blur kernel (higher = smoother)
- `MOTION_THRESHOLD`: Difference threshold (lower = more sensitive)
- `MOTION_CONTOUR_AREA`: Min movement size in pixels (lower = catches smaller movements)
- `MOTION_BANNER_PERSIST_SECONDS`: How long to show "Motion Detected" banner after motion stops

### Face Detection
- `FACE_SCALE_FACTOR`: Cascade scale (lower = more thorough but slower)
- `FACE_MIN_NEIGHBORS`: Minimum neighbors (higher = stricter, fewer false positives)

### Object Detection
- `YOLO_MODEL`: Model size (nano/small/medium/large)
- `YOLO_CONF`: Confidence threshold (higher = stricter)
- `YOLO_IMGSZ`: Inference resolution (higher = slower but more accurate)
- `YOLO_EVERY_N_FRAMES`: Run YOLO every N frames (throttle inference)

### Other
- `COOLDOWN_SECONDS`: Delay between repeated event logs
- `UI_REFRESH_MS`: Dashboard refresh rate (milliseconds)
- `DB_PATH`: Event log database filename

## Deployment Notes

For production use:
- Test with your camera hardware (resolution/codec support varies)
- Monitor memory usage on long-running instances
- Consider containerization (Docker) for easy distribution
- Adjust thresholds for your lighting/environment

## Troubleshooting

### "ModuleNotFoundError: No module named 'cv2'"
Make sure your virtual environment is activated:
```bash
.venv\Scripts\activate
```

### Camera won't open
1. Check Windows Settings → Privacy & security → Camera is enabled
2. Ensure no other app is using the webcam (Teams, Zoom, browser tabs)
3. Try plugging in a different USB camera

### YOLO inference is slow
- Reduce `YOLO_IMGSZ` in `config.py` (trade accuracy for speed)
- Use a lighter model: `YOLO_MODEL = "yolo11n.pt"`
- Increase `YOLO_EVERY_N_FRAMES` to run inference less frequently

### High false positives
Tune thresholds in `config.py`:
- `MOTION_THRESHOLD`: Increase to reduce motion sensitivity
- `FACE_MIN_NEIGHBORS`: Increase to reduce face false positives
- `YOLO_CONF`: Increase to reduce object false positives

## License

MIT (see LICENSE file if present)
