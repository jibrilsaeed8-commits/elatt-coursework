"""Input validation helpers for defensive programming."""

def check_name(raw: str) -> str:
    cleaned = (raw or "").strip()
    if not cleaned:
        raise ValueError("Name must not be empty.")
    if len(cleaned) > 50:
        raise ValueError("Name exceeds 50 characters.")
    return cleaned

def check_mark(value: int) -> int:
    if value < 0 or value > 100:
        raise ValueError("Mark must be 0-100.")
    return value

def check_range(value: int, lo: int, hi: int) -> int:
    if value < lo or value > hi:
        raise ValueError(f"Must be between {lo} and {hi}.")
    return value
