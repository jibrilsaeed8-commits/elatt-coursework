"""Student class (LO2)
- Encapsulation: _marks is internal; update via methods
"""
from typing import List

class Student:
    def __init__(self, name: str):
        self.name = name
        self._marks: List[int] = []

    def add_mark(self, mark: int) -> None:
        self._marks.append(mark)

    def get_marks(self) -> List[int]:
        return list(self._marks)

    def average(self) -> float:
        if not self._marks:
            return 0.0
        return round(sum(self._marks) / len(self._marks), 2)
