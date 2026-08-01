"""Console input utilities with built-in validation."""

class ConsoleInput:
    """Provides reusable prompts that enforce type and range rules."""

    @staticmethod
    def read_integer(message: str, low: int, high: int) -> int:
        while True:
            user_text = input(message).strip()
            if not user_text.lstrip("-").isdigit():
                print("  Please type a whole number.")
                continue
            number = int(user_text)
            if number < low or number > high:
                print(f"  Value must be between {low} and {high}.")
                continue
            return number

    @staticmethod
    def read_string(message: str) -> str:
        while True:
            user_text = input(message).strip()
            if user_text:
                return user_text
            print("  Input must not be blank.")
