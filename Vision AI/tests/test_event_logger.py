"""
Tests for event_logger.EventLogger.

All tests inject a fake clock and a stub save_batch so neither
database.py nor the system clock are touched.
"""
import json
import pytest
from event_logger import EventLogger


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_logger(cooldown=5, times=None):
    """
    Return (logger, saved_batches_list).

    ``times`` is a list of floats consumed left-to-right by the fake clock.
    If omitted a mutable counter starting at 0 is used (increment via
    returned ``tick`` helper).
    ``saved_batches_list`` collects every argument passed to flush().
    """
    saved = []

    if times is not None:
        time_iter = iter(times)
        clock = lambda: next(time_iter)  # noqa: E731
    else:
        state = [0.0]
        clock = lambda: state[0]  # noqa: E731

    logger = EventLogger(
        cooldown_seconds=cooldown,
        clock=clock,
        save_batch=lambda rows: saved.append(list(rows)),
    )
    return logger, saved, clock


# ---------------------------------------------------------------------------
# Motion cooldown
# ---------------------------------------------------------------------------

class TestMotionCooldown:
    def test_only_first_emits_within_cooldown(self):
        logger, saved, _ = make_logger(cooldown=5, times=[0, 1, 2])
        r1 = logger.process(True, [], [], now=0)
        r2 = logger.process(True, [], [], now=1)
        r3 = logger.process(True, [], [], now=2)
        assert len(r1) == 1 and r1[0][0] == "Motion Detected"
        assert r2 == []
        assert r3 == []

    def test_emits_again_after_cooldown_expires(self):
        logger, saved, _ = make_logger(cooldown=5, times=[0, 10])
        logger.process(True, [], [], now=0)
        r = logger.process(True, [], [], now=10)
        assert len(r) == 1 and r[0][0] == "Motion Detected"

    def test_no_motion_no_event(self):
        logger, _, _ = make_logger()
        assert logger.process(False, [], []) == []


# ---------------------------------------------------------------------------
# Face cooldown
# ---------------------------------------------------------------------------

class TestFaceCooldown:
    def test_only_first_emits_within_cooldown(self):
        faces = [(10, 20, 30, 40)]
        logger, _, _ = make_logger(cooldown=5)
        r1 = logger.process(False, faces, [], now=0)
        r2 = logger.process(False, faces, [], now=3)
        assert len(r1) == 1 and r1[0][0] == "Face Detected"
        assert r2 == []

    def test_emits_again_after_cooldown(self):
        faces = [(0, 0, 1, 1)]
        logger, _, _ = make_logger(cooldown=5)
        logger.process(False, faces, [], now=0)
        r = logger.process(False, faces, [], now=6)
        assert len(r) == 1 and r[0][0] == "Face Detected"

    def test_empty_faces_no_event(self):
        logger, _, _ = make_logger()
        assert logger.process(False, [], [], now=0) == []


# ---------------------------------------------------------------------------
# Object cooldown per class
# ---------------------------------------------------------------------------

class TestObjectCooldown:
    def test_same_label_suppressed_within_cooldown(self):
        objs = [("person", 0.9, (0, 0, 1, 1))]
        logger, _, _ = make_logger(cooldown=5)
        r1 = logger.process(False, [], objs, now=0)
        r2 = logger.process(False, [], objs, now=3)
        assert len(r1) == 1 and r1[0][0] == "Object Detected"
        assert r2 == []

    def test_new_label_emits_while_old_suppressed(self):
        logger, _, _ = make_logger(cooldown=5)
        logger.process(False, [], [("person", 0.9, (0, 0, 1, 1))], now=0)
        objs2 = [("person", 0.9, (0, 0, 1, 1)), ("car", 0.8, (5, 5, 2, 2))]
        r = logger.process(False, [], objs2, now=3)
        # person suppressed; car is new → should emit
        labels = [json.loads(row[2])["label"] for row in r]
        assert "car" in labels
        assert "person" not in labels


# ---------------------------------------------------------------------------
# Highest-confidence-wins
# ---------------------------------------------------------------------------

class TestMultipleInstances:
    def test_all_instances_of_same_class_in_one_event(self):
        """Two people in one frame produce ONE log entry with both instances,
        sorted by confidence descending."""
        objs = [
            ("person", 0.6, (0, 0, 10, 10)),
            ("person", 0.95, (5, 5, 10, 10)),
        ]
        logger, _, _ = make_logger()
        r = logger.process(False, [], objs, now=0)
        assert len(r) == 1
        details = json.loads(r[0][2])
        assert details["label"] == "person"
        assert details["count"] == 2
        # Strongest match listed first.
        assert details["instances"][0]["confidence"] == pytest.approx(0.95)
        assert details["instances"][1]["confidence"] == pytest.approx(0.6)


# ---------------------------------------------------------------------------
# Face count in details
# ---------------------------------------------------------------------------

class TestFaceCountDetails:
    def test_count_matches_number_of_faces(self):
        faces = [(0, 0, 1, 1), (10, 10, 1, 1), (20, 20, 1, 1)]
        logger, _, _ = make_logger()
        r = logger.process(False, faces, [], now=0)
        assert len(r) == 1
        details = json.loads(r[0][2])
        assert details["count"] == 3


# ---------------------------------------------------------------------------
# objects=None doesn't emit
# ---------------------------------------------------------------------------

class TestObjectsNone:
    def test_none_objects_returns_empty(self):
        logger, _, _ = make_logger()
        r = logger.process(False, [], None, now=0)
        assert r == []


# ---------------------------------------------------------------------------
# flush() behaviour
# ---------------------------------------------------------------------------

class TestFlush:
    def test_flush_empty_does_not_call_save_batch(self):
        logger, saved, _ = make_logger()
        logger.flush([])
        assert saved == []

    def test_flush_non_empty_calls_save_batch_once(self):
        logger, saved, _ = make_logger()
        rows = [("Motion Detected", "2024-01-01 00:00:00", None)]
        logger.flush(rows)
        assert len(saved) == 1
        assert saved[0] == rows


# ---------------------------------------------------------------------------
# Time-string formatting
# ---------------------------------------------------------------------------

class TestTimeStringFormat:
    def test_format_is_yyyy_mm_dd_hh_mm_ss(self):
        from datetime import datetime
        # Pick a deterministic timestamp
        ts = datetime(2024, 6, 15, 14, 30, 45).timestamp()
        logger, _, _ = make_logger()
        r = logger.process(True, [], [], now=ts)
        assert len(r) == 1
        assert r[0][1] == "2024-06-15 14:30:45"


# ---------------------------------------------------------------------------
# All three event types in one process() call
# ---------------------------------------------------------------------------

class TestAllThreeInOneCall:
    def test_three_events_at_t0(self):
        faces = [(0, 0, 1, 1)]
        objs = [("car", 0.7, (0, 0, 5, 5))]
        logger, _, _ = make_logger(cooldown=5)
        r = logger.process(True, faces, objs, now=0)
        event_names = [row[0] for row in r]
        assert "Motion Detected" in event_names
        assert "Face Detected" in event_names
        assert "Object Detected" in event_names
        assert len(r) == 3
