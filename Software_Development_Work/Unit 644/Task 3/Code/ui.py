"""Console user-interface helpers."""

from typing import Callable

def ask_text(prompt: str, validator: Callable[[str], str]) -> str:
    while True:
        raw = input(prompt)
        try:
            return validator(raw)
        except ValueError as err:
            print(f"  Invalid: {err}")

def ask_number(prompt: str, validator: Callable[[int], int]) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        try:
            return validator(val)
        except ValueError as err:
            print(f"  Invalid: {err}")

def confirm(prompt: str) -> bool:
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Type y or n.")
