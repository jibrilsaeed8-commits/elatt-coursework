"""GradeCalculator (LO2)
Keeps grading rules in one place.
"""
class GradeCalculator:
    def grade_from_average(self, avg: float) -> str:
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        return "E"
