# ================= AI ENGINE =================
# Pulls together the NLP pipeline and the scoring system to produce
# a structured analysis of a candidate's answer.

from nlp_utils import (
    filler_count,
    keyword_hits,
    readability,
    semantic_similarity,
    sentiment,
    tokenize,
)
from scoring import (
    clarity_score,
    delivery_score,
    semantic_score,
    technical_score,
    total_score,
)


class AIAnalyzer:
    """Runs the NLP pipeline on a candidate's answer.

    The output is a flat dictionary so the UI layer can render it without
    knowing anything about NLP internals.
    """

    def analyze(self, answer, keywords, reference=""):
        tokens = tokenize(answer)
        word_count = len(tokens)

        # --- NLP signals ---
        hits = keyword_hits(answer, keywords)
        similarity = semantic_similarity(answer, reference) if reference else 0.0
        flesch = readability(answer)
        fillers = filler_count(answer)
        senti = sentiment(answer)

        # --- Score components ---
        parts = {
            "technical": technical_score(hits, len(keywords)),
            "semantic": semantic_score(similarity),
            "clarity": clarity_score(flesch),
            "delivery": delivery_score(word_count, fillers),
        }
        total = total_score(parts)

        feedback = self._feedback(parts, fillers, similarity)

        return {
            "matches": hits,
            "missing": [k for k in keywords if k not in hits],
            "word_count": word_count,
            "fillers": fillers,
            "similarity": round(similarity, 3),
            "flesch": flesch,
            "sentiment": senti,
            "technical": parts["technical"],
            "semantic": parts["semantic"],
            "clarity": parts["clarity"],
            "delivery": parts["delivery"],
            "total": total,
            "feedback": feedback,
        }

    @staticmethod
    def _feedback(parts, fillers, similarity):
        """Build a short natural-language summary from the score parts."""
        lines = []
        if parts["technical"] >= 30:
            lines.append("Strong technical vocabulary.")
        elif parts["technical"] >= 15:
            lines.append("Some technical terms used, but more would help.")
        else:
            lines.append("Few key technical terms detected.")

        if similarity >= 0.5:
            lines.append("Answer closely matches the reference explanation.")
        elif similarity >= 0.25:
            lines.append("Answer partially overlaps the reference.")
        else:
            lines.append("Answer drifts from the expected explanation.")

        if parts["clarity"] >= 15:
            lines.append("Clear and easy to read.")
        elif parts["clarity"] <= 5:
            lines.append("Sentences are dense - try shorter phrasing.")

        if fillers >= 3:
            lines.append(f"Reduce filler words ({fillers} detected).")

        return " ".join(lines)
