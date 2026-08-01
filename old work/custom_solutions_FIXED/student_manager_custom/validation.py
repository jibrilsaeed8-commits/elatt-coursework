"""validation.py
Input validation routines for Student Manager Pro.

These functions centralise all user-input checks so the rest of the
application can be kept clean. If a value is invalid a ValueError is
raised with a human-friendly message which is caught at the call site
to re-prompt the user.
"""

def validate_name(value: str) -> str:
    """Ensure a name is non-empty and not too long.

    Names are stripped of surrounding whitespace. An empty string or a
    string longer than 50 characters is rejected.
    """
    value = (value or "").strip()
    if not value:
        raise ValueError("Name cannot be empty.")
    if len(value) > 50:
        raise ValueError("Name is too long (max 50 characters).")
    return value


def validate_mark(value: int) -> int:
    """Ensure a mark is between 0 and 100 inclusive."""
    if value < 0 or value > 100:
        raise ValueError("Mark must be between 0 and 100.")
    return value


def validate_count(value: int, minimum: int, maximum: int) -> int:
    """Ensure an integer count lies within a provided range."""
    if value < minimum or value > maximum:
        raise ValueError(f"Value must be between {minimum} and {maximum}.")
    return value