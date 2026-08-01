"""validation.py
LO3 focus: reliability + defensive programming
"""
def validate_name(name: str) -> str:
    name = (name or "").strip()
    if not name:
        raise ValueError("Name cannot be empty.")
    if len(name) > 50:
        raise ValueError("Name is too long (max 50 characters).")
    return name

def validate_mark(mark: int) -> int:
    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100.")
    return mark

def validate_count(count: int, min_val: int, max_val: int) -> int:
    if count < min_val or count > max_val:
        raise ValueError(f"Value must be between {min_val} and {max_val}.")
    return count
