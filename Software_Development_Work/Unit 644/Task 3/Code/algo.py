"""Algorithms module – search, sort, index operations.

Complexity notes
  linear_find        O(n)
  create_index       O(n) build, O(1) lookup
  order_by_mean      O(n log n)
  highest_performers O(n log n) then slice
"""

from typing import List, Dict, Tuple

def create_index(records) -> Dict[str, int]:
    mapping: Dict[str, int] = {}
    for pos, rec in enumerate(records):
        mapping[rec.name.lower()] = pos
    return mapping

def linear_find(records, target: str) -> Tuple[bool, int]:
    key = target.lower().strip()
    for pos, rec in enumerate(records):
        if rec.name.lower() == key:
            return True, pos
    return False, -1

def order_by_mean(records, descending: bool = True):
    return sorted(records, key=lambda r: r.mean_mark(), reverse=descending)

def highest_performers(records, count: int = 5):
    ranked = order_by_mean(records, descending=True)
    return ranked[:count]
