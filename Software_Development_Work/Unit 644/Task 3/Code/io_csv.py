"""CSV persistence – load and save student records."""

import csv
import os

_CSV_FILE = os.path.join(os.path.dirname(__file__), "data", "students.csv")

def read_records():
    from models import StudentRecord
    if not os.path.isfile(_CSV_FILE):
        return []
    records = []
    with open(_CSV_FILE, "r", newline="", encoding="utf-8") as fh:
        for row in csv.reader(fh):
            if not row:
                continue
            name = row[0].strip()
            marks = []
            for cell in row[1:]:
                cell = cell.strip()
                if cell == "":
                    continue
                try:
                    marks.append(int(cell))
                except ValueError:
                    pass
            records.append(StudentRecord(name=name, marks=marks))
    return records

def write_records(records) -> None:
    os.makedirs(os.path.dirname(_CSV_FILE), exist_ok=True)
    with open(_CSV_FILE, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        for rec in records:
            writer.writerow([rec.name] + rec.marks)
