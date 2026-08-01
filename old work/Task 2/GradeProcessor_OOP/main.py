"""Unit 620 – LO2 Practical (OOP)
Converts LO1 grade processor into classes/objects.
"""
from student import Student
from grade_calculator import GradeCalculator
from input_helper import InputHelper
from oop_demo import demo_rule

def run():
    print("=== Student Grade Processor (LO2 - OOP) ===")
    helper = InputHelper()
    calculator = GradeCalculator()

    cohort = helper.get_non_empty_text("Cohort/class name: ")
    student_count = helper.get_int_in_range("How many students? (1–50): ", 1, 50)

    students: list[Student] = []

    for i in range(1, student_count + 1):
        print(f"\n--- Student {i} ---")
        name = helper.get_non_empty_text("Student name: ")
        st = Student(name)

        subject_count = helper.get_int_in_range("Number of subjects? (1–10): ", 1, 10)
        for s in range(1, subject_count + 1):
            mark = helper.get_int_in_range(f"  Mark {s} (0–100): ", 0, 100)
            st.add_mark(mark)

        students.append(st)

    print("\n=== Summary ===")
    print(f"Cohort: {cohort}")
    print("-" * 45)
    for st in students:
        avg = st.average()
        grade = calculator.grade_from_average(avg)
        print(f"{st.name}: avg={avg} grade={grade} marks={st.get_marks()}")

        
        #print("\n GradeRule on 62.5 ->", demo_rule(62.5))

if __name__ == "__main__":
    run()
