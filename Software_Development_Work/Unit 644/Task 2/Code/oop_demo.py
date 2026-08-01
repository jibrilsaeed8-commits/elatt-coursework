"""Inheritance and polymorphism showcase for LO2."""

class BaseGradePolicy:
    """Abstract base – subclasses must override classify()."""
    def classify(self, avg: float) -> str:
        raise NotImplementedError("Subclass must implement classify()")

class StandardGradePolicy(BaseGradePolicy):
    """Concrete policy using A–E boundaries."""
    def classify(self, avg: float) -> str:
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        return "E"

def run_policy_demo(avg: float) -> str:
    """Polymorphism: variable typed as base, holds subclass instance."""
    policy: BaseGradePolicy = StandardGradePolicy()
    return policy.classify(avg)
