"""models.py
Custom data model for Student Manager Pro (LO3)

This module defines the `Student` dataclass used throughout the
application. Each student has a name and a list of integer marks.  The
class exposes convenience methods for computing an average, the
corresponding letter grade, as well as the highest and lowest mark.

Using a dataclass keeps the model simple and makes it easy to
instantiate and compare students in our algorithms.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Student:
    """A single learner with a name and a list of marks."""

    name: str
    marks: List[int] = field(default_factory=list)

    def average(self) -> float:
        """Return the average of all marks rounded to two decimals.

        If the student has no marks yet, return 0.0 rather than
        raising a ZeroDivisionError.
        """
        if not self.marks:
            return 0.0
        return round(sum(self.marks) / len(self.marks), 2)

    def highest(self) -> int:
        """Return the highest mark or 0 if there are no marks."""
        return max(self.marks) if self.marks else 0

    def lowest(self) -> int:
        """Return the lowest mark or 0 if there are no marks."""
        return min(self.marks) if self.marks else 0

    def grade(self) -> str:
        """Return a letter grade based on the average mark.

        A: 70+, B: 60+, C: 50+, D: 40+, E: below 40
        """
        avg = self.average()
        if avg >= 70:
            return "A"
        if avg >= 60:
            return "B"
        if avg >= 50:
            return "C"
        if avg >= 40:
            return "D"
        return "E"