
# ================= AI ENGINE =================
# Handles AI text analysis

# Import scoring systems
from scoring import communication_score, technical_score

# Main AI analyzer
class AIAnalyzer:

    # Analyze answer
    def analyze(self, answer, keywords):

        # Lowercase answer
        answer = answer.lower()

        # Store matches
        matches = []

        # Check keywords
        for word in keywords:

            # Detect keyword
            if word.lower() in answer:

                # Save keyword
                matches.append(word)

        # Technical score
        tech = technical_score(matches)

        # Communication score
        comm = communication_score(answer)

        # Final score
        total = tech + comm

        # Generate feedback
        if total >= 40:
            feedback = "Excellent answer with strong technical detail."

        elif total >= 20:
            feedback = "Good answer but additional detail is recommended."

        else:
            feedback = "Weak technical response. Add more structured terminology."

        # Return results
        return {
            "matches": matches,
            "technical": tech,
            "communication": comm,
            "total": total,
            "feedback": feedback
        }
