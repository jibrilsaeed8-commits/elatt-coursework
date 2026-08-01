
# ================= RECOMMENDATION ENGINE =================
# Generates AI learning suggestions

# Generate recommendations
def generate(score):

    # High score
    if score >= 40:
        return "Excellent performance. Continue advanced interview practice."

    # Medium score
    elif score >= 20:
        return "Good technical understanding. Improve communication detail."

    # Low score
    return "Focus on technical terminology and structured explanations."
