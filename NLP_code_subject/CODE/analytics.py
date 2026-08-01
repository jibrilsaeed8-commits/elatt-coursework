
# ================= ANALYTICS =================
# Creates interview statistics

# Generate summary statistics
def summary(scores):

    # No data check
    if not scores:
        return "No interview data."

    # Average score
    avg = sum(scores) / len(scores)

    # Return formatted analytics
    return f"Average Interview Score: {round(avg,2)}"
