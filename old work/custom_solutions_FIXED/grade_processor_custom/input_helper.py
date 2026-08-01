"""input_helper.py

This utility module centralises user input prompts and validation.
Each method loops until the user provides a valid entry.  Having
validation logic in one place simplifies error handling in the
rest of the program and encourages reuse.
"""


class InputHelper:
    """Collect and validate user input for the grade processor."""

    def get_non_empty_text(self, prompt: str) -> str:
        """Prompt until the user enters non-empty text."""
        while True:
            text = input(prompt).strip()
            if text:
                return text
            print("  Error: This cannot be empty.")

    def get_int_in_range(self, prompt: str, min_val: int, max_val: int) -> int:
        """Prompt until the user enters an integer within the inclusive
        [min_val, max_val] range.
        """
        while True:
            raw = input(prompt).strip()
            try:
                value = int(raw)
            except ValueError:
                print("  Error: Enter a whole number.")
                continue
            if value < min_val or value > max_val:
                print(f"  Error: Enter a value between {min_val} and {max_val}.")
                continue
            return value