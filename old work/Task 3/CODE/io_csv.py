"""io_csv.py
LO3 focus: application lifecycle + deployment (data persistence)

Reads/writes student records to CSV:
name, mark1, mark2, ...
"""
import csv
import os
from typing import List
from models import Student

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "students.csv")

def load_students() -> List[Student]:
    if not os.path.exists(DATA_PATH):
        return []
    students: List[Student] = []
    with open(DATA_PATH, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            name = row[0].strip()
            marks = []
            for m in row[1:]:
                m = m.strip()
                if m == "":
                    continue
                try:
                    marks.append(int(m))
                except ValueError:
                    # skip invalid stored values rather than crashing
                    continue
            students.append(Student(name=name, marks=marks))
    return students

def save_students(students: List[Student]) -> None:
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for s in students:
            writer.writerow([s.name] + s.marks)
