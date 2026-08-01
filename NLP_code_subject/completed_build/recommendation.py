# ================= RECOMMENDATION ENGINE =================
# Suggests what the candidate should focus on next.  Recommendations
# are driven by the per-component scores from ai_engine.analyze so
# they line up with the NLP metrics the user sees on screen.


def generate(result):
    """Return a short learning recommendation.

    *result* is the dict produced by AIAnalyzer.analyze. We look at the
    weakest component first - that's usually the most useful advice.
    """
    parts = {
        "technical terminology": result["technical"] / 40,
        "depth vs. the reference answer": result["semantic"] / 30,
        "clarity and readability": result["clarity"] / 20,
        "delivery (length and filler words)": result["delivery"] / 10,
    }
    weakest = min(parts, key=parts.get)

    if result["total"] >= 75:
        headline = "Excellent answer."
    elif result["total"] >= 50:
        headline = "Solid answer."
    else:
        headline = "Needs work."

    advice = {
        "technical terminology":
            "Use more domain specific keywords - the analyser flagged "
            f"missing terms: {', '.join(result['missing'][:4]) or 'none'}.",
        "depth vs. the reference answer":
            "Expand on the core idea; your answer is brief compared to "
            "the model explanation.",
        "clarity and readability":
            "Try shorter sentences and simpler wording.",
        "delivery (length and filler words)":
            "Tighten phrasing - fewer hedge words like 'basically' and "
            "'kind of'.",
    }

    return f"{headline} Focus on {weakest}: {advice[weakest]}"
