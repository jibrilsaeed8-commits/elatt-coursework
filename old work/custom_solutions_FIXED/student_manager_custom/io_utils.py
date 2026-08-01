"""io_utils.py
File input/output for Student Manager Pro.

This module persists and retrieves students from a CSV file. The
location of the file is determined relative to this module. Each row
contains the student's name followed by an arbitrary number of marks.
Values are separated by commas. If the file does not exist, loading
returns an empty list.
"""

import csv
import os
from typing import List

try:
    from .models import Student
except ImportError:  # Running as a script (not as a package)
    from models import Student


DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "students.csv")


def load_students() -> List[Student]:
    """Read saved students from a CSV file.

    Returns a list of Student objects. Invalid rows are skipped; an
    empty list indicates no saved records. Non-integer mark values are
    ignored rather than aborting.
    """
    if not os.path.exists(DATA_FILE):
        return []
    students: List[Student] = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            name = row[0].strip()
            marks: List[int] = []
            for m in row[1:]:
                m = m.strip()
                if not m:
                    continue
                try:
                    marks.append(int(m))
                except ValueError:
                    # quietly ignore invalid stored values
                    continue
            students.append(Student(name=name, marks=marks))
    return students


def save_students(students: List[Student]) -> None:
    """Write students out to a CSV file.

    The directory will be created if it does not already exist. Each
    student is written on its own row.
    """
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for s in students:
            writer.writerow([s.name] + s.marks)