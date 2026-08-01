"""main.py

Entry point for a simple student grade processor.  The program
demonstrates object‑oriented design: it uses a Student class to
encapsulate marks for each learner, a GradeCalculator class to
determine letter grades from averages, and an InputHelper to collect
and validate user input.  After gathering data on a cohort of
students, it prints a summary table including each student's
average, grade, highest and lowest mark.
"""

from typing import List

from student import Student
from grade_calculator import GradeCalculator
from input_helper import InputHelper


def run() -> None:
    print("=== Student Grade Processor (Custom OOP) ===")
    helper = InputHelper()
    calculator = GradeCalculator()

    cohort = helper.get_non_empty_text("Cohort/class name: ")
    student_count = helper.get_int_in_range("How many students? (1–50): ", 1, 50)

    students: List[Student] = []

    # gather student details
    for i in range(1, student_count + 1):
        print(f"\n--- Student {i} ---")
        name = helper.get_non_empty_text("Student name: ")
        st = Student(name)

        subject_count = helper.get_int_in_range("Number of subjects? (1–10): ", 1, 10)
        for s in range(1, subject_count + 1):
            mark = helper.get_int_in_range(f"  Mark {s} (0–100): ", 0, 100)
            st.add_mark(mark)

        students.append(st)

    # print summary
    print("\n=== Summary ===")
    print(f"Cohort: {cohort}")
    print("-" * 60)
    for st in students:
        avg = st.average()
        grade = calculator.grade_from_average(avg)
        print(
            f"{st.name}: avg={avg:.2f} grade={grade} "
            f"highest={st.highest()} lowest={st.lowest()} marks={st.get_marks()}"
        )


if __name__ == "__main__":
    run()