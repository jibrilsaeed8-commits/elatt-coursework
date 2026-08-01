# ================= ANALYTICS =================
# Summary statistics across saved interviews.

from statistics import mean


def summary(rows):
    """Build a human readable summary from interview rows.

    *rows* is a list of (id, role, score, feedback) tuples returned by
    database.get_history.
    """
    if not rows:
        return "No interview data."

    scores = [r[2] for r in rows]
    roles = {}
    for row in rows:
        roles.setdefault(row[1], []).append(row[2])

    lines = [
        f"Total interviews: {len(rows)}",
        f"Average score: {round(mean(scores), 2)}",
        f"Highest score: {max(scores)}",
        f"Lowest score:  {min(scores)}",
        "",
        "Per-role averages:",
    ]
    for role, role_scores in sorted(roles.items()):
        lines.append(f"  - {role}: {round(mean(role_scores), 2)} "
                     f"({len(role_scores)} session{'s' if len(role_scores) != 1 else ''})")
    return "\n".join(lines)
