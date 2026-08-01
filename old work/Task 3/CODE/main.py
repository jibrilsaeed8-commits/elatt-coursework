
from typing import List
from models import Student
from io_csv import load_students, save_students
from ui import prompt_text, prompt_int, ask_yes_no
from validation import validate_name, validate_mark, validate_count
from algo import build_name_index, linear_search_by_name, sort_students_by_average, top_n_students
from timing import timed

MENU = """\n=== Student Manager Pro (LO3) ===
1) Add student
2) View all students
3) Search student by name
4) Sort by average
5) Show top performers
6) Export/save
7) Exit
Choose: """

def add_student(students: List[Student]) -> None:
    name = prompt_text("Student name: ", validate_name)
    mark_count = prompt_int("How many marks? (1–10): ", lambda v: validate_count(v, 1, 10))
    marks = []
    for i in range(1, mark_count + 1):
        m = prompt_int(f"  Mark {i} (0–100): ", validate_mark)
        marks.append(m)
    students.append(Student(name=name, marks=marks))
    print("  Added.")

def view_all(students: List[Student]) -> None:
    if not students:
        print("  No students saved yet.")
        return
    print("\nName | Marks | Avg | Grade")
    print("-" * 60)
    for s in students:
        print(f"{s.name} | {s.marks} | {s.average():.2f} | {s.grade()}")

def search_by_name(students: List[Student]) -> None:
    if not students:
        print("  No students to search.")
        return
    name = prompt_text("Search name: ", validate_name)

    # For one-off search, linear is fine; for repeated searches, build an index.
    use_index = ask_yes_no("Use index for faster repeated lookups?")
    if use_index:
        with timed("Build name index"):
            idx = build_name_index(students)
        with timed("Index lookup"):
            key = name.lower()
            if key in idx:
                s = students[idx[key]]
                print(f"  Found: {s.name} avg={s.average():.2f} grade={s.grade()} marks={s.marks}")
            else:
                print("  Not found.")
    else:
        with timed("Linear search"):
            found, pos = linear_search_by_name(students, name)
        if found:
            s = students[pos]
            print(f"  Found: {s.name} avg={s.average():.2f} grade={s.grade()} marks={s.marks}")
        else:
            print("  Not found.")

def sort_by_average(students: List[Student]) -> None:
    if not students:
        print("  No students to sort.")
        return
    desc = ask_yes_no("Sort highest to lowest?")
    with timed("Sort by average"):
        ordered = sort_students_by_average(students, descending=desc)
    print("\nSorted results:")
    for s in ordered:
        print(f"  {s.name}: avg={s.average():.2f} grade={s.grade()}")
    if ask_yes_no("Replace current order with sorted order?"):
        students[:] = ordered
        print("  Order updated.")

def show_top(students: List[Student]) -> None:
    if not students:
        print("  No students available.")
        return
    n = prompt_int("Top how many? (1–10): ", lambda v: validate_count(v, 1, 10))
    with timed("Top N (sort + slice)"):
        top = top_n_students(students, n=n)
    print("\nTop performers:")
    for s in top:
        print(f"  {s.name}: avg={s.average():.2f} grade={s.grade()}")

def export_save(students: List[Student]) -> None:
    with timed("Save to CSV"):
        save_students(students)
    print("  Saved to data/students.csv")

def main():
    students = load_students()
    if students:
        print(f"Loaded {len(students)} students from previous save.")
    else:
        print("No saved data found. Starting fresh.")

    while True:
        choice = input(MENU).strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all(students)
        elif choice == "3":
            search_by_name(students)
        elif choice == "4":
            sort_by_average(students)
        elif choice == "5":
            show_top(students)
        elif choice == "6":
            export_save(students)
        elif choice == "7":
            export_save(students)
            print("Goodbye.")
            break
        else:
            print("  Error: choose 1–7.")

if __name__ == "__main__":
    main()
