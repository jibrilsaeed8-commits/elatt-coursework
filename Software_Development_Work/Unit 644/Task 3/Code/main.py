"""Student Manager Pro – LO3 menu-driven application."""

from typing import List
from models import StudentRecord
from io_csv import read_records, write_records
from ui import ask_text, ask_number, confirm
from validation import check_name, check_mark, check_range
from algo import create_index, linear_find, order_by_mean, highest_performers
from timing import stopwatch

BANNER = """
=== Student Manager Pro ===
1) Add student
2) View all students
3) Search by name
4) Sort by average
5) Top performers
6) Save / Export
7) Quit
Selection: """

def action_add(records: List[StudentRecord]) -> None:
    name = ask_text("Student name: ", check_name)
    how_many = ask_number("Number of marks (1-10): ", lambda v: check_range(v, 1, 10))
    marks = []
    for i in range(1, how_many + 1):
        m = ask_number(f"  Mark {i} (0-100): ", check_mark)
        marks.append(m)
    records.append(StudentRecord(name=name, marks=marks))
    print("  Student added.")

def action_view(records: List[StudentRecord]) -> None:
    if not records:
        print("  No records yet.")
        return
    print("\nName | Marks | Average | Grade")
    print("-" * 55)
    for r in records:
        print(f"{r.name} | {r.marks} | {r.mean_mark():.2f} | {r.letter_grade()}")

def action_search(records: List[StudentRecord]) -> None:
    if not records:
        print("  Nothing to search.")
        return
    target = ask_text("Name to find: ", check_name)
    use_idx = confirm("Use indexed lookup for speed?")
    if use_idx:
        with stopwatch("Build index"):
            idx = create_index(records)
        with stopwatch("Index lookup"):
            key = target.lower()
            if key in idx:
                r = records[idx[key]]
                print(f"  Found: {r.name}  avg={r.mean_mark():.2f}  grade={r.letter_grade()}  marks={r.marks}")
            else:
                print("  Not found.")
    else:
        with stopwatch("Linear search"):
            found, pos = linear_find(records, target)
        if found:
            r = records[pos]
            print(f"  Found: {r.name}  avg={r.mean_mark():.2f}  grade={r.letter_grade()}  marks={r.marks}")
        else:
            print("  Not found.")

def action_sort(records: List[StudentRecord]) -> None:
    if not records:
        print("  No records to sort.")
        return
    desc = confirm("Highest first?")
    with stopwatch("Sort by average"):
        ordered = order_by_mean(records, descending=desc)
    print("\nSorted list:")
    for r in ordered:
        print(f"  {r.name}: avg={r.mean_mark():.2f}  grade={r.letter_grade()}")
    if confirm("Apply this order permanently?"):
        records[:] = ordered
        print("  Order saved.")

def action_top(records: List[StudentRecord]) -> None:
    if not records:
        print("  No records available.")
        return
    n = ask_number("Show top how many? (1-10): ", lambda v: check_range(v, 1, 10))
    with stopwatch("Top N calculation"):
        top = highest_performers(records, count=n)
    print("\nTop performers:")
    for r in top:
        print(f"  {r.name}: avg={r.mean_mark():.2f}  grade={r.letter_grade()}")

def action_save(records: List[StudentRecord]) -> None:
    with stopwatch("Save to CSV"):
        write_records(records)
    print("  Saved to data/students.csv")

def main():
    records = read_records()
    if records:
        print(f"Loaded {len(records)} existing records.")
    else:
        print("No saved data found – starting fresh.")

    while True:
        choice = input(BANNER).strip()
        if choice == "1":
            action_add(records)
        elif choice == "2":
            action_view(records)
        elif choice == "3":
            action_search(records)
        elif choice == "4":
            action_sort(records)
        elif choice == "5":
            action_top(records)
        elif choice == "6":
            action_save(records)
        elif choice == "7":
            action_save(records)
            print("Goodbye.")
            break
        else:
            print("  Please choose 1-7.")

if __name__ == "__main__":
    main()
