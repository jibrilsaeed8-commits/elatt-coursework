"""Tiny inheritance + polymorphism demo ."""
class GradeRule:
    def label(self, avg: float) -> str:
        raise NotImplementedError

class LetterGradeRule(GradeRule):
    def label(self, avg: float) -> str:
        if avg >= 70: return "A"
        if avg >= 60: return "B"
        if avg >= 50: return "C"
        if avg >= 40: return "D"
        return "E"

def demo_rule(avg: float) -> str:
    rule: GradeRule = LetterGradeRule()
    return rule.label(avg)
