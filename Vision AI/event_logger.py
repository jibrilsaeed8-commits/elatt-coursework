"""
event_logger.py — cooldown-based event logger that sits between detectors
and database.py.  Callers drive the flush cycle; this module only decides
*which* events survive the cooldown window.
"""
import json
import time
from datetime import datetime


class EventLogger:
    """
    Applies per-event-key cooldowns and accumulates rows ready for DB writes.

    Parameters
    ----------
    cooldown_seconds : float | None
        Seconds between repeated emissions of the same event key.
        Reads ``config.COOLDOWN_SECONDS`` when None.
    clock : callable -> float
        Returns the current time as a float (seconds since epoch).
        Defaults to ``time.time``.  Tests inject a fake clock here.
    save_batch : callable(iterable) | None
        Persists an iterable of ``(event, time_str, details)`` tuples.
        Defaults to ``database.save_logs_batch``.  Resolved lazily so
        importing this module does not import ``database`` (test-friendly).
    """

    def __init__(self, cooldown_seconds=None, clock=time.time, save_batch=None):
        if cooldown_seconds is None:
            import config  # noqa: PLC0415 — lazy import intentional
            cooldown_seconds = config.COOLDOWN_SECONDS
        self._cooldown = cooldown_seconds
        self._clock = clock

        if save_batch is None:
            import database  # noqa: PLC0415 — lazy import intentional
            save_batch = database.save_logs_batch
        self._save_batch = save_batch

        # key -> last-emitted timestamp
        self._last_logged: dict[str, float] = {}

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _is_ready(self, key: str, now: float) -> bool:
        """Return True if the event key has passed its cooldown."""
        return now - self._last_logged.get(key, float("-inf")) >= self._cooldown

    def _stamp(self, key: str, now: float) -> None:
        """Record that key was just emitted."""
        self._last_logged[key] = now

    @staticmethod
    def _time_str(ts: float) -> str:
        return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def process(
        self,
        motion_bool: bool,
        faces,
        objects,
        now: float | None = None,
    ) -> list[tuple]:
        """
        Evaluate detections against cooldown rules and return surviving rows.

        Returns
        -------
        list of (event_str, time_str, details_or_None)
            Only events that cleared their cooldown.  Does NOT write to DB;
            call :meth:`flush` when ready to persist.
        """
        if now is None:
            now = self._clock()

        ts = self._time_str(now)
        rows: list[tuple] = []

        # ---- Motion ----
        if motion_bool and self._is_ready("motion", now):
            self._stamp("motion", now)
            rows.append(("Motion Detected", ts, None))

        # ---- Faces ----
        if faces and self._is_ready("face", now):
            self._stamp("face", now)
            details = json.dumps({"count": len(faces)})
            rows.append(("Face Detected", ts, details))

        # ---- Objects ----
        # objects=None means YOLO did not run this frame — skip entirely.
        if objects is not None:
            # Group all detections of the same class together so a frame with
            # multiple people (or multiple cups, etc.) emits ONE log entry
            # containing ALL instances — not just the highest-confidence one.
            by_label: dict[str, list[tuple[float, tuple]]] = {}
            for item in objects:
                label, confidence, bbox = item
                by_label.setdefault(label, []).append((confidence, bbox))

            for label, instances in by_label.items():
                key = f"object:{label}"
                if self._is_ready(key, now):
                    self._stamp(key, now)
                    # Sort instances by confidence DESC so the strongest match
                    # comes first in the JSON payload.
                    instances.sort(key=lambda x: x[0], reverse=True)
                    details = json.dumps(
                        {
                            "label": label,
                            "count": len(instances),
                            "instances": [
                                {"confidence": conf, "bbox": list(bbox)}
                                for conf, bbox in instances
                            ],
                        }
                    )
                    rows.append(("Object Detected", ts, details))

        return rows

    def flush(self, events: list[tuple]) -> None:
        """
        Persist *events* via ``save_batch``.  A no-op when *events* is empty,
        so callers never need to guard against an empty list themselves.
        """
        if events:
            self._save_batch(events)
