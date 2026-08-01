"""ui.py
LO3 focus: standard I/O + robust user interaction
"""
from typing import Callable
from validation import validate_count, validate_mark, validate_name

def prompt_text(prompt: str, validator: Callable[[str], str]) -> str:
    while True:
        raw = input(prompt)
        try:
            return validator(raw)
        except ValueError as e:
            print(f"  Error: {e}")

def prompt_int(prompt: str, validator: Callable[[int], int]) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  Error: Enter a whole number.")
            continue
        try:
            return validator(value)
        except ValueError as e:
            print(f"  Error: {e}")

def ask_yes_no(prompt: str) -> bool:
    while True:
        raw = input(prompt + " (y/n): ").strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("  Error: Please type y or n.")
