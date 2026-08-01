
# ================= SCORING SYSTEM =================
# Advanced scoring calculations

# Calculate communication score
def communication_score(answer):

    # Count words
    words = len(answer.split())

    # Score based on answer length
    if words >= 20:
        return 20

    elif words >= 10:
        return 10

    return 5

# Calculate technical score
def technical_score(matches):

    # Each keyword gives 10 points
    return len(matches) * 10
