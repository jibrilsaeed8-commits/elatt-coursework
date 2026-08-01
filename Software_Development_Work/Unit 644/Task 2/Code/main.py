"""Unit 620 – LO2 Practical: Student Grade Processor (OOP version).
Collects student names and marks, then prints a summary with grades.
"""
from student import Learner
from grade_calculator import GradingEngine
from input_helper import ConsoleInput
from oop_demo import run_policy_demo

def execute():
    print("=== Student Grade Processor (OOP) ===")
    console = ConsoleInput()
    engine = GradingEngine()

    group_label = console.read_string("Enter cohort or class name: ")
    num_learners = console.read_integer("Number of students (1-50): ", 1, 50)

    roster = []

    for idx in range(1, num_learners + 1):
        print(f"\n--- Student {idx} ---")
        learner_name = console.read_string("Full name: ")
        learner = Learner(learner_name)

        num_subjects = console.read_integer("How many subjects? (1-10): ", 1, 10)
        for sub in range(1, num_subjects + 1):
            score = console.read_integer(f"  Score {sub} (0-100): ", 0, 100)
            learner.record_score(score)

        roster.append(learner)

    print("\n=== Results Summary ===")
    print(f"Cohort: {group_label}")
    print("-" * 50)
    for learner in roster:
        mean = learner.compute_mean()
        letter = engine.determine_grade(mean)
        print(f"{learner.full_name}: mean={mean}  grade={letter}  scores={learner.fetch_scores()}")

if __name__ == "__main__":
    execute()
