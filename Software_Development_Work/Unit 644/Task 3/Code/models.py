"""Data model for student records."""

class StudentRecord:
    """Holds a student name and list of assessment marks."""

    def __init__(self, name: str, marks: list = None):
        self.name = name
        self.marks = marks if marks is not None else []

    def mean_mark(self) -> float:
        if not self.marks:
            return 0.0
        return round(sum(self.marks) / len(self.marks), 2)

    def letter_grade(self) -> str:
        m = self.mean_mark()
        if m >= 70:
            return "A"
        if m >= 60:
            return "B"
        if m >= 50:
            return "C"
        if m >= 40:
            return "D"
        return "E"
