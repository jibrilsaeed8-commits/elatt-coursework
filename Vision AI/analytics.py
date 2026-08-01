
"""Analytics: compute cumulative event statistics from the event log."""

from database import get_logs

# Event type constants (must match event names in event_logger.py)
EVENT_MOTION = "Motion Detected"
EVENT_FACE = "Face Detected"
EVENT_OBJECT = "Object Detected"


def stats() -> dict:
    """Compute cumulative event statistics from the database.
    
    Returns
    -------
    dict
        Dictionary with keys 'motion' and 'faces' containing cumulative
        counts of each event type across all logged events.
    """
    logs = get_logs()

    motion = 0
    faces = 0

    for row in logs:
        event_type = row[1]  # Column index 1 is the event type
        
        if event_type == EVENT_MOTION:
            motion += 1
        elif event_type == EVENT_FACE:
            faces += 1

    return {
        "motion": motion,
        "faces": faces
    }
