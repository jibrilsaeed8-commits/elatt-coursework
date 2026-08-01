"""Grading engine – maps numeric averages to letter grades."""

class GradingEngine:
    """Holds boundary rules and converts an average into a letter."""

    BOUNDARIES = [
        (70, "A"),
        (60, "B"),
        (50, "C"),
        (40, "D"),
    ]

    def determine_grade(self, mean_score: float) -> str:
        for threshold, letter in self.BOUNDARIES:
            if mean_score >= threshold:
                return letter
        return "E"
