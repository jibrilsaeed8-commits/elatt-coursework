"""grade_calculator.py

This module contains logic for determining a letter grade from an
average mark.  Separating these rules into their own class makes it
easier to adjust grade boundaries in one place without touching
other parts of the program.  The grading boundaries follow a simple
descending scale from A to E.
"""


class GradeCalculator:
    """Convert a numeric average into a letter grade."""

    def grade_from_average(self, average: float) -> str:
        """Return a letter grade based on the provided average.

        - 70 and above maps to A
        - 60–69 maps to B
        - 50–59 maps to C
        - 40–49 maps to D
        - below 40 maps to E
        """
        if average >= 70:
            return "A"
        if average >= 60:
            return "B"
        if average >= 50:
            return "C"
        if average >= 40:
            return "D"
        return "E"