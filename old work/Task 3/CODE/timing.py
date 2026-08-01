"""timing.py
LO3 focus: basic profiling / performance measurement

This is simple timing, suitable for classroom evidence.
"""
import time
from contextlib import contextmanager

@contextmanager
def timed(label: str):
    start = time.perf_counter()
    yield
    end = time.perf_counter()
    elapsed_ms = (end - start) * 1000
    print(f"  [Timing] {label}: {elapsed_ms:.2f} ms")
