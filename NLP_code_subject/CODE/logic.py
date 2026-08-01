
# ================= INTERVIEW LOGIC =================
# Controls workflow and AI processing

# Import question data
from questions import QUESTIONS

# Import AI engine
from ai_engine import AIAnalyzer

# Main interview engine
class InterviewEngine:

    # Constructor
    def __init__(self):

        # Current role
        self.role = ""

        # Questions list
        self.questions = []

        # Current question
        self.current = 0

        # AI system
        self.ai = AIAnalyzer()

        # Total score
        self.total_score = 0

    # Start interview
    def start(self, role):

        # Load role
        self.role = role

        # Load questions
        self.questions = QUESTIONS[role]

        # Reset question index
        self.current = 0

        # Reset score
        self.total_score = 0

    # Get current question
    def get_question(self):

        # Return question text
        if self.current < len(self.questions):
            return self.questions[self.current]["question"]

        return "Interview Complete"

    # Analyze answer
    def analyze(self, answer):

        # Current keywords
        keywords = self.questions[self.current]["keywords"]

        # Run AI analysis
        result = self.ai.analyze(answer, keywords)

        # Add score
        self.total_score += result["total"]

        return result

    # Move forward
    def next(self):

        self.current += 1

    # Completion check
    def finished(self):

        return self.current >= len(self.questions)
