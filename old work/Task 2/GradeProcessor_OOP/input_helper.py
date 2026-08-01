"""InputHelper (LO2)
Validation + error handling inside methods.
"""
class InputHelper:
    def get_int_in_range(self, prompt: str, min_val: int, max_val: int) -> int:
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

    def get_non_empty_text(self, prompt: str) -> str:
        while True:
            text = input(prompt).strip()
            if text:
                return text
            print("  Error: This cannot be empty.")
