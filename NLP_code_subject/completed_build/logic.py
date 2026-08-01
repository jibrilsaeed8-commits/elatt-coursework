# ================= INTERVIEW LOGIC =================
# Orchestrates a single interview session: which question is next,
# what keywords / reference answer to pass to the AI engine, and the
# running per-question history used for analytics at the end.

from ai_engine import AIAnalyzer
from questions import QUESTIONS


class InterviewEngine:

    def __init__(self):
        self.role = ""
        self.questions = []
        self.current = 0
        self.ai = AIAnalyzer()
        self.total_score = 0
        self.history = []  # one analysis dict per answered question

    # ---------- Session ----------

    def start(self, role):
        self.role = role
        self.questions = QUESTIONS[role]
        self.current = 0
        self.total_score = 0
        self.history = []

    # ---------- Question access ----------

    def get_question(self):
        if self.current < len(self.questions):
            return self.questions[self.current]["question"]
        return "Interview Complete"

    def _current_meta(self):
        return self.questions[self.current]

    # ---------- Analysis ----------

    def analyze(self, answer):
        meta = self._current_meta()
        result = self.ai.analyze(
            answer,
            keywords=meta["keywords"],
            reference=meta.get("reference", ""),
        )
        self.total_score += result["total"]
        self.history.append(result)
        return result

    # ---------- Navigation ----------

    def next(self):
        self.current += 1

    def finished(self):
        return self.current >= len(self.questions)

    # ---------- Aggregates ----------

    def average_score(self):
        if not self.history:
            return 0
        return round(sum(r["total"] for r in self.history) / len(self.history), 2)
