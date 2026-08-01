"""algorithms.py
Search and sort algorithms for Student Manager Pro.

This module contains the core algorithms used by the application.  It
implements both a simple linear search and a more efficient binary
search for looking up students by name.  For repeated searches a
dictionary index can be built.  Sorting by average uses Python's
built-in `sorted` which provides Timsort (O(n log n)).  A helper is
also provided to retrieve the top N performers.
"""

from typing import List, Dict, Tuple

try:
    from .models import Student
except ImportError:  # Running as a script (not as a package)
    from models import Student


def build_name_index(students: List[Student]) -> Dict[str, int]:
    """Build a dictionary mapping lower‑case names to positions.

    This provides O(1) average lookup but requires O(n) time and
    memory to build.  The values stored are indices into the original
    list which allows us to fetch the student efficiently.
    """
    idx: Dict[str, int] = {}
    for i, s in enumerate(students):
        idx[s.name.lower()] = i
    return idx


def linear_search_by_name(students: List[Student], target: str) -> Tuple[bool, int]:
    """Scan the list sequentially to find a student name.

    Returns a tuple (found, position).  Time complexity is O(n).
    """
    key = target.lower().strip()
    for i, s in enumerate(students):
        if s.name.lower() == key:
            return True, i
    return False, -1


def sort_students_by_name(students: List[Student]) -> List[Student]:
    """Return a new list sorted alphabetically by student name."""
    return sorted(students, key=lambda s: s.name.lower())


def binary_search_by_name(students: List[Student], target: str) -> Tuple[bool, int]:
    """Binary search for a student's name in an alphabetically sorted list.

    The input list must be sorted by name beforehand using
    ``sort_students_by_name``.  Returns a tuple (found, position).  If
    the name is not present, returns (False, insertion_point) where
    insertion_point is where the name should be inserted to maintain
    sorted order.
    Time complexity: O(log n).
    """
    key = target.lower().strip()
    low = 0
    high = len(students) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_name = students[mid].name.lower()
        if mid_name == key:
            return True, mid
        elif mid_name < key:
            low = mid + 1
        else:
            high = mid - 1
    return False, low  # insertion point if not found


def sort_students_by_average(students: List[Student], descending: bool = True) -> List[Student]:
    """Return a new list sorted by average mark.

    Python's Timsort has O(n log n) worst-case complexity and performs
    well on partially sorted data.
    """
    return sorted(students, key=lambda s: s.average(), reverse=descending)


def top_n_students(students: List[Student], n: int = 5) -> List[Student]:
    """Return the top N students by average mark in descending order."""
    ordered = sort_students_by_average(students, descending=True)
    return ordered[:n]