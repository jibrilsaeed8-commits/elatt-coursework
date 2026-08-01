"""algo.py
LO3 focus: algorithms + performance notes

This file contains algorithms used by the menu actions:
- linear search (O(n))
- sort by average using key (O(n log n))
- build index dict for faster repeated lookups (O(n) build, then O(1) average lookup)
"""
from typing import List, Dict, Tuple
from models import Student

def build_name_index(students: List[Student]) -> Dict[str, int]:
    # O(n) build time, O(n) memory
    idx: Dict[str, int] = {}
    for i, s in enumerate(students):
        idx[s.name.lower()] = i
    return idx

def linear_search_by_name(students: List[Student], name: str) -> Tuple[bool, int]:
    # O(n) search time
    target = name.lower().strip()
    for i, s in enumerate(students):
        if s.name.lower() == target:
            return True, i
    return False, -1

def sort_students_by_average(students: List[Student], descending: bool = True) -> List[Student]:
    # Python's Timsort: O(n log n) average/worst-case (very good for partially-sorted data)
    return sorted(students, key=lambda s: s.average(), reverse=descending)

def top_n_students(students: List[Student], n: int = 5) -> List[Student]:
    ordered = sort_students_by_average(students, descending=True)
    return ordered[:n]
