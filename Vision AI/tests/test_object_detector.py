"""
tests/test_object_detector.py — Unit + integration tests for ObjectDetector.

Fast tests (no model load):
  - test_instantiation_does_not_load_model
  - test_detect_black_frame_returns_empty_with_mocked_model

Slow test (loads real YOLO weights — downloads ~6 MB on first run):
  - test_real_detect_black_frame_returns_empty
"""

import numpy as np
import pytest

import config
from object_detector import ObjectDetector


# ---------------------------------------------------------------------------
# Fast tests (unmarked — always run)
# ---------------------------------------------------------------------------


def test_instantiation_does_not_load_model():
    """ObjectDetector.__init__ must NOT load the model."""
    detector = ObjectDetector()
    assert detector._model is None
    assert detector.model_name == config.YOLO_MODEL
    assert detector.conf_threshold == config.YOLO_CONF


def test_detect_black_frame_returns_empty_with_mocked_model(monkeypatch):
    """detect() returns [] on a black frame when the model reports no boxes."""
    detector = ObjectDetector()

    # Patch _ensure_loaded so the real weights are never touched.
    monkeypatch.setattr(detector, "_ensure_loaded", lambda: None)

    # Build a fake YOLO result whose .boxes attribute is None.
    class _FakeBoxes:
        pass

    class _FakeResult:
        boxes = None

    class _FakeModel:
        names = {}

        def __call__(self, frame, conf, verbose, **kwargs):
            result = _FakeResult()
            return [result]

    detector._model = _FakeModel()

    black_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    result = detector.detect(black_frame)
    assert result == []


def test_detect_returns_empty_when_results_list_is_empty(monkeypatch):
    """detect() returns [] when the model returns an empty results list."""
    detector = ObjectDetector()
    monkeypatch.setattr(detector, "_ensure_loaded", lambda: None)

    class _FakeModel:
        names = {}

        def __call__(self, frame, conf, verbose, **kwargs):
            return []  # empty results list

    detector._model = _FakeModel()

    black_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    assert detector.detect(black_frame) == []


# ---------------------------------------------------------------------------
# Slow test — loads real YOLO weights (downloads ~6 MB on first run)
# ---------------------------------------------------------------------------


@pytest.mark.slow
def test_real_detect_black_frame_returns_empty():
    """End-to-end: real YOLO model, black frame → no detections."""
    detector = ObjectDetector()
    black_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    result = detector.detect(black_frame)
    assert isinstance(result, list)
    assert result == []
