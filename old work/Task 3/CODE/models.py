"""models.py
LO3 focus: data structures + clean design

Student is a simple class used throughout the program.
"""
from dataclasses import dataclass, field
from typing import List

@dataclass
class Student:
    name: str
    marks: List[int] = field(default_factory=list)

    def average(self) -> float:
        if not self.marks:
            return 0.0
        return round(sum(self.marks) / len(self.marks), 2)

    def grade(self) -> str:
        avg = self.average()
        if avg >= 70: return "A"
        if avg >= 60: return "B"
        if avg >= 50: return "C"
        if avg >= 40: return "D"
        return "E"
