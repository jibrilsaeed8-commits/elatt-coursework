"""
tests/test_object_detector_async.py — Fast tests for ObjectDetector async API.

All tests use stubs / mocks — no real YOLO weights are loaded.

Coverage:
  - test_get_latest_results_empty_before_start
  - test_submit_frame_drop_oldest
  - test_results_lock_thread_safety
  - test_stop_joins_thread_cleanly
"""

import threading
import time

import numpy as np
import pytest

from object_detector import ObjectDetector


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _black_frame():
    return np.zeros((480, 640, 3), dtype=np.uint8)


def _make_stub_detector(inference_fn=None):
    """Return a detector whose _run_inference is replaced by *inference_fn*.

    If *inference_fn* is None the stub simply returns an empty list
    immediately so start/stop sequences are fast.
    """
    detector = ObjectDetector()
    if inference_fn is None:
        detector._run_inference = lambda frame: []
    else:
        detector._run_inference = inference_fn
    return detector


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_get_latest_results_empty_before_start():
    """get_latest_results() returns [] when no inference has completed yet."""
    detector = ObjectDetector()
    assert detector.get_latest_results() == []


def test_submit_frame_drop_oldest():
    """submit_frame() drops the stale frame when the queue is already full.

    We use an inference stub that blocks on an Event until we release it,
    so the first submitted frame stays in the queue long enough for us to
    submit a second one.  After releasing, the worker processes exactly one
    frame (the replacement), not the original stale one.
    """
    # Sentinel objects used to distinguish frame1 from frame2.
    frame1 = np.full((2, 2, 3), 1, dtype=np.uint8)
    frame2 = np.full((2, 2, 3), 2, dtype=np.uint8)

    processed_frames = []
    release_event = threading.Event()

    def blocking_inference(frame):
        # Block until the test releases us.
        release_event.wait()
        processed_frames.append(frame.copy())
        return []

    detector = _make_stub_detector(inference_fn=blocking_inference)
    detector.start()

    # Submit frame1 — it lands on the queue immediately.
    detector.submit_frame(frame1)

    # Give the worker thread a moment to pick frame1 off the queue and start
    # blocking inside blocking_inference.
    time.sleep(0.05)

    # Now the queue is empty (worker is busy inside the stub).
    # Submit frame1 again to pre-fill the queue, then immediately submit
    # frame2 — this exercises the drop-oldest path.
    detector.submit_frame(frame1)   # fill the queue
    detector.submit_frame(frame2)   # should replace frame1 in the queue

    # Release the worker and let it also process the queued frame.
    release_event.set()

    # Wait for the second frame to be processed.
    deadline = time.time() + 2.0
    while len(processed_frames) < 2 and time.time() < deadline:
        time.sleep(0.02)

    detector.stop()

    # The frame that was waiting in the queue after the drop-oldest should be
    # frame2 (pixel value 2), NOT frame1 (pixel value 1).
    assert len(processed_frames) >= 2
    # Last processed frame must have been the replacement (frame2).
    last = processed_frames[-1]
    assert int(last[0, 0, 0]) == 2, (
        f"Expected frame2 (pixel=2) to replace stale frame1 (pixel=1), "
        f"but got pixel={int(last[0, 0, 0])}"
    )


def test_results_lock_thread_safety():
    """get_latest_results() does not crash under concurrent reads and writes.

    This is a smoke test that confirms the Lock pattern works — it doesn't
    prove perfect safety in every possible interleaving, but it verifies
    the basic mechanics under light concurrency.
    """
    results_store = []
    inference_count = [0]

    def fast_inference(frame):
        inference_count[0] += 1
        # Return a non-empty list so readers see changing data.
        return [("cat", 0.9, (0, 0, 10, 10))]

    detector = _make_stub_detector(inference_fn=fast_inference)
    detector.start()

    errors = []

    def reader():
        for _ in range(50):
            try:
                r = detector.get_latest_results()
                # Basic sanity: must always be a list.
                assert isinstance(r, list)
            except Exception as exc:  # noqa: BLE001
                errors.append(exc)
            time.sleep(0.001)

    # Submit frames rapidly while readers run concurrently.
    reader_threads = [threading.Thread(target=reader) for _ in range(4)]
    for t in reader_threads:
        t.start()

    for _ in range(20):
        detector.submit_frame(_black_frame())
        time.sleep(0.005)

    for t in reader_threads:
        t.join(timeout=2.0)

    detector.stop()

    assert errors == [], f"Thread-safety errors: {errors}"


def test_stop_joins_thread_cleanly():
    """start() then stop() — the worker thread is no longer alive afterwards."""
    detector = _make_stub_detector()
    detector.start()

    assert detector._thread is not None
    assert detector._thread.is_alive()

    detector.stop(timeout=2.0)

    # After stop(), _thread reference is cleared and the thread has exited.
    assert detector._thread is None or not detector._thread.is_alive()
