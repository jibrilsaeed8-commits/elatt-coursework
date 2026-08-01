"""rule_demo.py

This file illustrates a simple example of inheritance and
polymorphism.  The base class ``ScoreRule`` defines an interface
``label``.  ``LetterScoreRule`` inherits from it and provides a
concrete implementation that maps averages to letter grades.  The
``demo_rule`` function creates a ``ScoreRule`` reference pointing
to a ``LetterScoreRule`` instance and calls ``label``, which
demonstrates that the subclass method is invoked via the base class
interface (polymorphism).
"""


class ScoreRule:
    """Abstract base class for grading rules."""

    def label(self, avg: float) -> str:
        raise NotImplementedError


class LetterScoreRule(ScoreRule):
    """Concrete rule that converts numeric averages to letters."""

    def label(self, avg: float) -> str:
        if avg >= 70:
            return "A"
        if avg >= 60:
            return "B"
        if avg >= 50:
            return "C"
        if avg >= 40:
            return "D"
        return "E"


def demo_rule(avg: float) -> str:
    """Demonstrate polymorphic behaviour by calling label on a
    base‑class reference pointing to a LetterScoreRule instance.
    """
    rule: ScoreRule = LetterScoreRule()
    return rule.label(avg)