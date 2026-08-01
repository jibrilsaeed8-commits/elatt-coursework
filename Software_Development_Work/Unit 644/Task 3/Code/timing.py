"""Simple stopwatch context manager for performance evidence."""

import time
from contextlib import contextmanager

@contextmanager
def stopwatch(description: str):
    t0 = time.perf_counter()
    yield
    elapsed = (time.perf_counter() - t0) * 1000
    print(f"  [Timer] {description}: {elapsed:.2f} ms")
