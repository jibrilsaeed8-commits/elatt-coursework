"""Learner record holder for LO2 OOP demonstration."""

class Learner:
    """Represents a single student with recorded assessment scores."""

    def __init__(self, full_name: str):
        self.full_name = full_name
        self.__scores = []          # private list – encapsulation

    def record_score(self, score: int) -> None:
        """Append a validated score."""
        self.__scores.append(score)

    def fetch_scores(self) -> list:
        """Return a shallow copy so the original cannot be mutated."""
        return self.__scores[:]

    def compute_mean(self) -> float:
        """Calculate and return the arithmetic mean of all scores."""
        if len(self.__scores) == 0:
            return 0.0
        total = 0
        for s in self.__scores:
            total += s
        return round(total / len(self.__scores), 2)
