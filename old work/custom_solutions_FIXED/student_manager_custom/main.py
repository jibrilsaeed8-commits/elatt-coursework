"""main.py
Interactive command‑line interface for Student Manager Pro.

This script drives the program by presenting a menu, reading user
input, delegating work to functions in ``manager.py`` and handling
validation and timing.  The focus is on clarity and separation of
concerns rather than clever tricks.
"""

from __future__ import annotations

from typing import List

# NOTE:
# - If you run this file directly (e.g. "python main.py" or the VS Code Run button),
#   relative imports like "from .models import Student" will fail because Python
#   doesn't treat the folder as a package.
# - The try/except below allows the file to work BOTH as a package module
#   ("python -m student_manager_custom.main") and as a standalone script.
try:
    from .models import Student
    from .manager import (
        add_student,
        find_student_linear,
        find_student_binary,
        order_by_average,
        top_performers,
        save,
        load,
    )
    from .validation import validate_count, validate_mark, validate_name
    from .algorithms import build_name_index
    from .io_utils import DATA_FILE
except ImportError:  # Running as a script (not as a package)
    from models import Student
    from manager import (
        add_student,
        find_student_linear,
        find_student_binary,
        order_by_average,
        top_performers,
        save,
        load,
    )
    from validation import validate_count, validate_mark, validate_name
    from algorithms import build_name_index
    from io_utils import DATA_FILE

from contextlib import contextmanager
import time


@contextmanager
def timed(label: str):
    """Simple timing context used to profile operations."""
    start = time.perf_counter()
    yield
    end = time.perf_counter()
    elapsed_ms = (end - start) * 1000
    print(f"  [Timing] {label}: {elapsed_ms:.2f} ms")


MENU = """
=== Student Manager Pro (Custom LO3) ===
1) Add student
2) View all students
3) Search student by name
4) Sort by average
5) Show top performers
6) Export/save
7) Exit
Choose: """


def prompt_text(prompt: str, validator) -> str:
    while True:
        raw = input(prompt)
        try:
            return validator(raw)
        except Exception as e:
            print(f"  Error: {e}")


def prompt_int(prompt: str, validator) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  Error: Enter a whole number.")
            continue
        try:
            return validator(value)
        except Exception as e:
            print(f"  Error: {e}")


def ask_yes_no(prompt: str) -> bool:
    while True:
        raw = input(prompt + " (y/n): ").strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("  Error: Please type y or n.")


def menu_loop() -> None:
    students: List[Student] = load()
    if students:
        print(f"Loaded {len(students)} students from previous save.")
    else:
        print("No saved data found. Starting fresh.")
    while True:
        choice = input(MENU).strip()
        if choice == "1":
            ui_add_student(students)
        elif choice == "2":
            ui_view_all(students)
        elif choice == "3":
            ui_search(students)
        elif choice == "4":
            ui_sort(students)
        elif choice == "5":
            ui_top(students)
        elif choice == "6":
            ui_export(students)
        elif choice == "7":
            ui_export(students)
            print("Goodbye.")
            break
        else:
            print("  Error: choose 1–7.")


def ui_add_student(students: List[Student]) -> None:
    name = prompt_text("Student name: ", validate_name)
    count = prompt_int("How many marks? (1–10): ", lambda v: validate_count(v, 1, 10))
    marks: List[int] = []
    for i in range(1, count + 1):
        m = prompt_int(f"  Mark {i} (0–100): ", validate_mark)
        marks.append(m)
    try:
        add_student(students, name, marks)
        print("  Added.")
    except Exception as e:
        print(f"  Error adding student: {e}")


def ui_view_all(students: List[Student]) -> None:
    if not students:
        print("  No students saved yet.")
        return
    print("\nName | Marks | Avg | Grade | High/Low")
    print("-" * 70)
    for s in students:
        print(f"{s.name} | {s.marks} | {s.average():.2f} | {s.grade()} | {s.highest()}/{s.lowest()}")


def ui_search(students: List[Student]) -> None:
    if not students:
        print("  No students to search.")
        return
    name = prompt_text("Search name: ", validate_name)
    # ask user which method to use
    print("Choose search method: 1) Linear 2) Binary 3) Index")
    method = input("Method (1/2/3): ").strip()
    if method == "3":
        with timed("Build name index"):
            # build index once inside timing
            idx = build_name_index(students)
        with timed("Index lookup"):
            key = name.lower().strip()
            pos = idx.get(key)
            if pos is not None:
                s = students[pos]
                print(f"  Found: {s.name} avg={s.average():.2f} grade={s.grade()} marks={s.marks}")
            else:
                print("  Not found.")
    elif method == "2":
        with timed("Binary search (sorted by name)"):
            result = find_student_binary(students, name)
        s = result
        if s:
            print(f"  Found: {s.name} avg={s.average():.2f} grade={s.grade()} marks={s.marks}")
        else:
            print("  Not found.")
    else:
        # default linear search
        with timed("Linear search"):
            result = find_student_linear(students, name)
        s = result
        if s:
            print(f"  Found: {s.name} avg={s.average():.2f} grade={s.grade()} marks={s.marks}")
        else:
            print("  Not found.")


def ui_sort(students: List[Student]) -> None:
    if not students:
        print("  No students to sort.")
        return
    desc = ask_yes_no("Sort highest to lowest?")
    with timed("Sort by average"):
        ordered = order_by_average(students, descending=desc)
    print("\nSorted results:")
    for s in ordered:
        print(f"  {s.name}: avg={s.average():.2f} grade={s.grade()}")
    if ask_yes_no("Replace current order with sorted order?"):
        students[:] = ordered
        print("  Order updated.")


def ui_top(students: List[Student]) -> None:
    if not students:
        print("  No students available.")
        return
    n = prompt_int("Top how many? (1–10): ", lambda v: validate_count(v, 1, 10))
    with timed("Top N (sort + slice)"):
        top = top_performers(students, n=n)
    print("\nTop performers:")
    for s in top:
        print(f"  {s.name}: avg={s.average():.2f} grade={s.grade()}")


def ui_export(students: List[Student]) -> None:
    with timed("Save to CSV"):
        save(students)
    print(f"  Saved to {DATA_FILE}")


if __name__ == "__main__":
    menu_loop()