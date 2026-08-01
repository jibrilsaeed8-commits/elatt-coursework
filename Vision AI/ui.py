
"""VisionGuard UI — Tkinter dashboard for real-time monitoring.

Provides a live camera feed, detection overlays, control buttons, analytics
bar, and event log viewer.
"""

import queue
import time
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from database import setup, get_logs, clear_logs
from analytics import stats
import config

# Initialize database on module load
setup()

# ============================================================================
# THEME COLORS
# ============================================================================
COLOR_BG_MAIN = "#1e1e2f"      # Dark background
COLOR_BG_SIDE = "#2d2d44"      # Sidebar background
COLOR_BTN_PRIMARY = "#4CAF50"  # Green (success/active)
COLOR_BTN_DANGER = "#f44336"   # Red (stop/danger)
COLOR_TEXT_PRIMARY = "white"   # Primary text
COLOR_TEXT_MUTED = "#aaaacc"   # Muted text
COLOR_DOT_INACTIVE = "#555577" # Inactive status dot
COLOR_DOT_ACTIVE = "#4CAF50"   # Active status dot
COLOR_INFO = "#3498db"         # Info button color

# ============================================================================
# UI PERFORMANCE
# ============================================================================
# Number of timestamps to retain for FPS computation.
_FPS_WINDOW = 30

# Update the FPS label every N frames rendered (avoids distracting flicker).
_FPS_UPDATE_EVERY = 10


def _fit_frame(img_pil: Image.Image, max_w: int = 850, max_h: int = 500) -> Image.Image:
    """Resize *img_pil* to fit inside max_w × max_h, preserving aspect ratio.

    Returns a new PIL Image of exactly max_w × max_h with the resized original
    centered and any leftover area filled black (letterbox).
    Uses PIL.Image.LANCZOS for smooth downscaling.
    """
    src_w, src_h = img_pil.size
    # Compute scale that fits both dimensions.
    scale = min(max_w / src_w, max_h / src_h)
    new_w = int(src_w * scale)
    new_h = int(src_h * scale)

    resized = img_pil.resize((new_w, new_h), Image.LANCZOS)

    canvas = Image.new("RGB", (max_w, max_h), (0, 0, 0))
    x_off = (max_w - new_w) // 2
    y_off = (max_h - new_h) // 2
    canvas.paste(resized, (x_off, y_off))
    return canvas


class VisionGuardUI:

    def __init__(self, root):

        self.root = root
        self.running = False
        self.worker = None

        # Shared frame queue: worker pushes, UI drains.
        self._frame_queue: queue.Queue = queue.Queue(maxsize=1)

        # ---- FPS tracking ----
        # Ring buffer of timestamps (time.perf_counter()) for rendered frames.
        self._frame_times: list = []
        self._fps_render_count: int = 0  # increments each rendered frame

        # ---- Model-status tracking ----
        # Tracks whether the model was observed as loaded on the last tick.
        self._model_loaded: bool = False

        # ------------------------------------------------------------------
        # Left sidebar
        # ------------------------------------------------------------------
        side = tk.Frame(root, bg=COLOR_BG_SIDE, width=240)
        side.pack(side="left", fill="y")

        tk.Label(
            side,
            text="VisionGuard AI",
            bg=COLOR_BG_SIDE,
            fg=COLOR_TEXT_PRIMARY,
            font=("Segoe UI", 18, "bold")
        ).pack(pady=20)

        tk.Button(
            side,
            text="Start Camera",
            bg=COLOR_BTN_PRIMARY,
            fg=COLOR_TEXT_PRIMARY,
            width=22,
            command=self.start_camera
        ).pack(pady=10)

        tk.Button(
            side,
            text="Stop Camera",
            bg=COLOR_BTN_DANGER,
            fg=COLOR_TEXT_PRIMARY,
            width=22,
            command=self.stop_camera
        ).pack(pady=10)

        tk.Button(
            side,
            text="View Logs",
            bg=COLOR_INFO,
            fg=COLOR_TEXT_PRIMARY,
            width=22,
            command=self.show_logs
        ).pack(pady=10)

        # ---- Detector-status row (item 3) ----
        # Small frame showing live green/gray indicators per detector.
        status_frame = tk.Frame(side, bg=COLOR_BG_SIDE)
        status_frame.pack(pady=(10, 4), fill="x", padx=10)

        tk.Label(
            status_frame,
            text="Detectors",
            bg=COLOR_BG_SIDE,
            fg=COLOR_TEXT_MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        indicators_frame = tk.Frame(status_frame, bg=COLOR_BG_SIDE)
        indicators_frame.pack(anchor="w")

        self._motion_dot = tk.Label(
            indicators_frame,
            text="Motion: ●",
            bg=COLOR_BG_SIDE,
            fg=COLOR_DOT_INACTIVE,
            font=("Segoe UI", 9)
        )
        self._motion_dot.pack(side="left", padx=(0, 8))

        self._faces_dot = tk.Label(
            indicators_frame,
            text="Faces: ●",
            bg=COLOR_BG_SIDE,
            fg=COLOR_DOT_INACTIVE,
            font=("Segoe UI", 9)
        )
        self._faces_dot.pack(side="left", padx=(0, 8))

        self._objects_dot = tk.Label(
            indicators_frame,
            text="Objects: ●",
            bg=COLOR_BG_SIDE,
            fg=COLOR_DOT_INACTIVE,
            font=("Segoe UI", 9)
        )
        self._objects_dot.pack(side="left")

        # ------------------------------------------------------------------
        # Center panel
        # ------------------------------------------------------------------
        center = tk.Frame(root, bg=COLOR_BG_MAIN)
        center.pack(side="left", expand=True, fill="both")

        tk.Label(
            center,
            text="Smart Security Monitoring System",
            bg=COLOR_BG_MAIN,
            fg=COLOR_TEXT_PRIMARY,
            font=("Segoe UI", 20, "bold")
        ).pack(pady=15)

        # ---- Webcam-error banner (item 2) — normally hidden ----
        self._error_banner = tk.Label(
            center,
            text="",
            bg=COLOR_BG_MAIN,
            fg="red",
            font=("Segoe UI", 11, "bold"),
            wraplength=820,
        )
        # Not packed yet; we pack it only when there's an error.

        # ---- FPS counter label (item 1) ----
        self._fps_label = tk.Label(
            center,
            text="FPS: --",
            bg=COLOR_BG_MAIN,
            fg=COLOR_TEXT_MUTED,
            font=("Segoe UI", 10)
        )
        self._fps_label.pack(pady=(0, 4))

        self.video = tk.Label(center, bg="black")
        self.video.pack(pady=10)

        # ---- Model-status label (item 5) ----
        self._model_label = tk.Label(
            center,
            text="Model: loading…",
            bg=COLOR_BG_MAIN,
            fg="#888899",
            font=("Segoe UI", 9)
        )
        self._model_label.pack(pady=(4, 0))

        # ------------------------------------------------------------------
        # Right panel — Analytics
        # ------------------------------------------------------------------
        right = tk.Frame(root, bg="#25253a", width=260)
        right.pack(side="right", fill="y")

        tk.Label(
            right,
            text="Analytics",
            bg="#25253a",
            fg=COLOR_TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold")
        ).pack(pady=20)

        self.motion_label = tk.Label(
            right,
            text="Motion Events: 0",
            bg="#25253a",
            fg="lightgreen"
        )
        self.motion_label.pack(pady=10)

        self.face_label = tk.Label(
            right,
            text="Face Detections: 0",
            bg="#25253a",
            fg="lightblue"
        )
        self.face_label.pack(pady=10)

        # Clean shutdown when the window's X button is clicked.
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ------------------------------------------------------------------
    # Camera lifecycle
    # ------------------------------------------------------------------

    def start_camera(self):
        """Construct and start the DetectionWorker, then begin rendering."""
        # Import here to avoid a circular import at module load time and to
        # keep ui.py decoupled from detection details.
        from detection_worker import DetectionWorker

        # Reset error banner and model-status for fresh start.
        self._error_banner.pack_forget()
        self._error_banner.config(text="")
        self._model_loaded = False
        self._model_label.config(text="Model: loading…", fg="#888899")

        # Reset FPS tracking.
        self._frame_times = []
        self._fps_render_count = 0
        self._fps_label.config(text="FPS: --")

        # Create a fresh queue and worker each time the camera is started.
        self._frame_queue = queue.Queue(maxsize=1)
        self.worker = DetectionWorker(frame_queue=self._frame_queue)
        self.worker.start()

        self.running = True
        self.update_frame()

    def stop_camera(self):
        """Stop the worker thread and mark the UI as idle."""
        self.running = False
        if self.worker is not None:
            self.worker.stop()
            self.worker = None

    # ------------------------------------------------------------------
    # Rendering (Tk main thread only)
    # ------------------------------------------------------------------

    def update_frame(self):
        """Pure renderer: drain the queue, display the latest frame, reschedule."""
        if not self.running:
            return

        # ---- Poll for worker errors (item 2) ----
        if self.worker is not None and self.worker.error_message is not None:
            msg = self.worker.error_message
            self._error_banner.config(text=f"⚠ Camera error: {msg}")
            self._error_banner.pack(before=self._fps_label, pady=(4, 0))
            self.stop_camera()
            return

        # ---- Poll model-loaded status (item 5) ----
        if not self._model_loaded and self.worker is not None:
            try:
                if self.worker.object_detector._model is not None:
                    self._model_loaded = True
                    self._model_label.config(
                        text=f"Model: {self.worker.object_detector.model_name}",
                        fg="#4CAF50"
                    )
            except AttributeError:
                pass

        # Drain the queue, keeping only the most-recent item.
        latest = None
        while True:
            try:
                latest = self._frame_queue.get_nowait()
            except queue.Empty:
                break

        if latest is not None:
            frame_bgr, snapshot_counts = latest

            import cv2
            from PIL import Image as _PILImage, ImageTk as _ImageTk

            rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
            img = _PILImage.fromarray(rgb)
            img = _fit_frame(img, 850, 500)
            photo = _ImageTk.PhotoImage(image=img)

            self.video.configure(image=photo)
            self.video.image = photo  # hold a reference to prevent GC

            # ---- FPS computation (item 1) ----
            now = time.perf_counter()
            self._frame_times.append(now)
            # Keep only the last _FPS_WINDOW timestamps.
            if len(self._frame_times) > _FPS_WINDOW:
                self._frame_times = self._frame_times[-_FPS_WINDOW:]

            self._fps_render_count += 1
            if self._fps_render_count % _FPS_UPDATE_EVERY == 0:
                n = len(self._frame_times)
                if n >= 2:
                    fps = (n - 1) / (self._frame_times[-1] - self._frame_times[0])
                    self._fps_label.config(text=f"FPS: {fps:.1f}")
                else:
                    self._fps_label.config(text="FPS: --")

            # ---- Detector-status indicators (item 3) ----
            self._update_detector_dots(snapshot_counts)

        self.update_analytics()

        self.root.after(config.UI_REFRESH_MS, self.update_frame)

    def _update_detector_dots(self, snapshot_counts: dict) -> None:
        """Update the sidebar detector indicator colors from snapshot_counts."""
        motion_color = "#4CAF50" if snapshot_counts.get("motion") else "#555577"
        faces_color = "#4CAF50" if snapshot_counts.get("faces", 0) > 0 else "#555577"
        objects_color = (
            "#4CAF50" if len(snapshot_counts.get("objects_by_class", {})) > 0
            else "#555577"
        )
        self._motion_dot.config(fg=motion_color)
        self._faces_dot.config(fg=faces_color)
        self._objects_dot.config(fg=objects_color)

    def update_analytics(self):
        """Read cumulative counts from analytics and refresh sidebar labels."""
        data = stats()

        self.motion_label.config(
            text=f"Motion Events: {data['motion']}"
        )

        self.face_label.config(
            text=f"Face Detections: {data['faces']}"
        )

    # ------------------------------------------------------------------
    # View Logs
    # ------------------------------------------------------------------

    def show_logs(self):

        win = tk.Toplevel(self.root)

        win.title("Detection Logs")
        win.geometry("700x500")

        # Toolbar with Clear Logs + Refresh
        toolbar = tk.Frame(win, bg=SIDE)
        toolbar.pack(side="top", fill="x")

        txt = tk.Text(win, font=("Consolas", 10))
        txt.pack(expand=True, fill="both")

        def render():
            txt.delete("1.0", tk.END)
            for row in get_logs(newest_first=True):
                details = row[3] if len(row) > 3 and row[3] else ""
                detail_part = f" | {details}" if details else ""
                txt.insert(
                    tk.END,
                    f"ID: {row[0]} | {row[1]} | {row[2]}{detail_part}\n"
                )

        def on_clear():
            n = clear_logs()
            render()
            messagebox.showinfo(
                "Logs cleared",
                f"Deleted {n} log entries.",
                parent=win,
            )

        tk.Button(
            toolbar,
            text="Clear Logs",
            bg="#c0392b",
            fg="white",
            command=on_clear,
        ).pack(side="left", padx=6, pady=4)

        tk.Button(
            toolbar,
            text="Refresh",
            bg=BTN,
            fg="white",
            command=render,
        ).pack(side="left", padx=6, pady=4)

        render()

    # ------------------------------------------------------------------
    # Window close handler
    # ------------------------------------------------------------------

    def _on_close(self):
        """Cleanly stop the worker before destroying the window."""
        self.stop_camera()
        self.root.destroy()
