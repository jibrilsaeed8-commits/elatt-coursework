"""manager.py
High‑level operations for Student Manager Pro.

This module exposes functions used by the command‑line interface in
``main.py``.  Each function accepts and modifies a list of ``Student``
objects.  Separating these behaviours makes it easier to test the
application and reuse logic in other contexts (e.g. a GUI).
"""

from typing import List

# See main.py for why we support both relative and non-relative imports.
try:
    from .models import Student
    from .validation import validate_name, validate_mark, validate_count
    from .algorithms import (
        build_name_index,
        linear_search_by_name,
        sort_students_by_average,
        top_n_students,
        binary_search_by_name,
        sort_students_by_name,
    )
    from .io_utils import save_students, load_students
except ImportError:  # Running as a script (not as a package)
    from models import Student
    from validation import validate_name, validate_mark, validate_count
    from algorithms import (
        build_name_index,
        linear_search_by_name,
        sort_students_by_average,
        top_n_students,
        binary_search_by_name,
        sort_students_by_name,
    )
    from io_utils import save_students, load_students


def add_student(students: List[Student], name: str, marks: List[int]) -> None:
    """Add a new student to the list after validating inputs."""
    name = validate_name(name)
    if not marks:
        raise ValueError("Student must have at least one mark.")
    validated_marks: List[int] = []
    for m in marks:
        validated_marks.append(validate_mark(m))
    students.append(Student(name=name, marks=validated_marks))


def get_all_students(students: List[Student]) -> List[Student]:
    """Return the current list of students (readonly)."""
    return list(students)


def find_student_linear(students: List[Student], name: str) -> Student | None:
    """Find a student by name using linear search."""
    found, pos = linear_search_by_name(students, name)
    return students[pos] if found else None


def find_student_binary(students: List[Student], name: str) -> Student | None:
    """Find a student by name using binary search.

    The input list is sorted internally for searching; the caller is
    responsible for preserving order if needed.  For repeated
    searches, use ``build_name_index`` for O(1) lookups instead.
    """
    sorted_by_name = sort_students_by_name(students)
    found, pos = binary_search_by_name(sorted_by_name, name)
    return sorted_by_name[pos] if found else None


def find_student_indexed(students: List[Student], name: str) -> Student | None:
    """Find a student by name using a prebuilt dictionary index."""
    idx = build_name_index(students)
    key = name.lower().strip()
    pos = idx.get(key)
    return students[pos] if pos is not None else None


def order_by_average(students: List[Student], descending: bool = True) -> List[Student]:
    """Return a new list sorted by average mark."""
    return sort_students_by_average(students, descending=descending)


def top_performers(students: List[Student], n: int = 5) -> List[Student]:
    """Return the top N students by average."""
    return top_n_students(students, n=n)


def save(students: List[Student]) -> None:
    """Persist the current students to disk."""
    save_students(students)


def load() -> List[Student]:
    """Load saved students from disk."""
    return load_students()