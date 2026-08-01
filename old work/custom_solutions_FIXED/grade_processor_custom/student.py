"""student.py

This module defines a Student class used for collecting marks and
computing basic statistics.  A student has a name and a private
collection of marks.  New marks can be added one at a time via
``add_mark``.  Consumers can retrieve a copy of all marks using
``get_marks`` so that the internal list remains protected.  The
class also provides convenience methods for computing the average,
highest and lowest marks.  Returning a round number for the average
makes it easier to display to users.

These methods are deliberately simple to make the code easy to read
and modify for teaching purposes.
"""

from typing import List


class Student:
    """Represents a learner with a name and a set of integer marks."""

    def __init__(self, name: str) -> None:
        # public attribute for the student's name
        self.name = name
        # internal list to store marks; prefix underscore hints that it
        # should not be accessed directly outside of the class
        self._marks: List[int] = []

    def add_mark(self, mark: int) -> None:
        """Add a validated mark to the student's record."""
        self._marks.append(mark)

    def get_marks(self) -> List[int]:
        """Return a copy of the marks.  Returning a new list protects
        the internal state from accidental modification by callers.
        """
        return list(self._marks)

    def average(self) -> float:
        """Calculate and return the average of all marks, rounded to two
        decimal places.  If there are no marks yet, return 0.0.
        """
        if not self._marks:
            return 0.0
        return round(sum(self._marks) / len(self._marks), 2)

    def highest(self) -> int:
        """Return the highest mark or 0 if there are no marks."""
        if not self._marks:
            return 0
        return max(self._marks)

    def lowest(self) -> int:
        """Return the lowest mark or 0 if there are no marks."""
        if not self._marks:
            return 0
        return min(self._marks)