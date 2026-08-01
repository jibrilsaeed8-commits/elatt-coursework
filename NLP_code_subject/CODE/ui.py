
# ================= FINAL USER INTERFACE =================
# Enterprise AI Interview Platform UI

# Import Tkinter
import tkinter as tk

# Popup messages
from tkinter import messagebox

# Import logic system
from logic import InterviewEngine

# Import database
from database import setup, save_interview, get_history

# Import recommendations
from recommendation import generate

# Import analytics
from analytics import summary

# Setup database
setup()

# Colors
BG = "#1e1e2f"
SIDE = "#2d2d44"
BTN = "#4CAF50"
RIGHT = "#25253a"

# Main UI class
class InterviewUI:

    # Constructor
    def __init__(self, root):

        # Save window
        self.root = root

        # Create engine
        self.engine = InterviewEngine()

        # Configure background
        root.configure(bg=BG)

        # ================= LEFT SIDEBAR =================

        left = tk.Frame(root, bg=SIDE, width=230)
        left.pack(side="left", fill="y")

        tk.Label(
            left,
            text="Interview Roles",
            bg=SIDE,
            fg="white",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=20)

        # Interview roles
        roles = [
            "Software Developer",
            "Cyber Security",
            "Data Analyst"
        ]

        # Create role buttons
        for role in roles:

            tk.Button(
                left,
                text=role,
                bg=BTN,
                fg="white",
                width=22,
                command=lambda r=role: self.start_interview(r)
            ).pack(pady=10)

        # History button
        tk.Button(
            left,
            text="View History",
            bg="#3498db",
            fg="white",
            width=22,
            command=self.show_history
        ).pack(pady=30)

        # ================= CENTER AREA =================

        center = tk.Frame(root, bg=BG)
        center.pack(side="left", expand=True, fill="both")

        tk.Label(
            center,
            text="Enterprise AI Interview Platform",
            bg=BG,
            fg="white",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=20)

        # Question display
        self.question = tk.Label(
            center,
            text="Select an interview role to begin.",
            bg=BG,
            fg="white",
            font=("Segoe UI", 15),
            wraplength=600
        )

        self.question.pack(pady=25)

        # Progress label
        self.progress = tk.Label(
            center,
            text="Question 0/0",
            bg=BG,
            fg="lightgray"
        )

        self.progress.pack()

        # Answer area
        self.answer_box = tk.Text(
            center,
            height=10,
            width=75,
            font=("Segoe UI", 11)
        )

        self.answer_box.pack(pady=25)

        # Next button
        tk.Button(
            center,
            text="Analyze Answer",
            bg=BTN,
            fg="white",
            width=25,
            font=("Segoe UI", 11, "bold"),
            command=self.process_answer
        ).pack()

        # ================= RIGHT AI PANEL =================

        right = tk.Frame(root, bg=RIGHT, width=280)
        right.pack(side="right", fill="y")

        tk.Label(
            right,
            text="AI Analysis",
            bg=RIGHT,
            fg="white",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=20)

        # Technical score
        self.tech = tk.Label(
            right,
            text="Technical Score: 0",
            bg=RIGHT,
            fg="lightgreen"
        )

        self.tech.pack(pady=10)

        # Communication score
        self.comm = tk.Label(
            right,
            text="Communication Score: 0",
            bg=RIGHT,
            fg="lightblue"
        )

        self.comm.pack(pady=10)

        # Total score
        self.total = tk.Label(
            right,
            text="Total Score: 0",
            bg=RIGHT,
            fg="orange"
        )

        self.total.pack(pady=10)

        # Keyword matches
        self.matches = tk.Label(
            right,
            text="Keywords: None",
            bg=RIGHT,
            fg="white",
            wraplength=240
        )

        self.matches.pack(pady=15)

        # Feedback
        self.feedback = tk.Label(
            right,
            text="AI feedback will appear here.",
            bg=RIGHT,
            fg="white",
            wraplength=240,
            justify="left"
        )

        self.feedback.pack(pady=20)

        # Recommendation label
        self.recommend = tk.Label(
            right,
            text="Recommendations will appear here.",
            bg=RIGHT,
            fg="yellow",
            wraplength=240,
            justify="left"
        )

        self.recommend.pack(pady=20)

    # Start interview
    def start_interview(self, role):

        # Start engine
        self.engine.start(role)

        # Load first question
        self.load_question()

    # Load question
    def load_question(self):

        # Update question
        self.question.config(
            text=self.engine.get_question()
        )

        # Progress update
        self.progress.config(
            text=f"Question {self.engine.current + 1}/{len(self.engine.questions)}"
        )

        # Clear answer box
        self.answer_box.delete("1.0", tk.END)

    # Process answer
    def process_answer(self):

        # Read answer
        answer = self.answer_box.get("1.0", tk.END).strip()

        # Validate answer
        if not answer:

            messagebox.showerror(
                "Error",
                "Please enter an answer."
            )

            return

        # Run AI analysis
        result = self.engine.analyze(answer)

        # Update AI panel
        self.tech.config(
            text=f"Technical Score: {result['technical']}"
        )

        self.comm.config(
            text=f"Communication Score: {result['communication']}"
        )

        self.total.config(
            text=f"Total Score: {result['total']}"
        )

        self.matches.config(
            text=f"Keywords: {', '.join(result['matches'])}"
        )

        self.feedback.config(
            text=result["feedback"]
        )

        # AI recommendations
        self.recommend.config(
            text=generate(result["total"])
        )

        # Move forward
        self.engine.next()

        # Check completion
        if self.engine.finished():

            # Save interview
            save_interview(
                self.engine.role,
                self.engine.total_score,
                result["feedback"]
            )

            # Completion popup
            messagebox.showinfo(
                "Completed",
                f"Interview Complete! Final Score: {self.engine.total_score}"
            )

            self.question.config(
                text="Interview Session Completed."
            )

            self.progress.config(
                text="Completed"
            )

        else:

            # Load next question
            self.load_question()

    # Show interview history
    def show_history(self):

        # Create history window
        win = tk.Toplevel(self.root)

        win.title("Interview History")
        win.geometry("700x500")

        # History text area
        txt = tk.Text(win, font=("Consolas", 10))
        txt.pack(expand=True, fill="both")

        # Load history
        data = get_history()

        # Store scores
        scores = []

        # Display interviews
        for row in data:

            scores.append(row[2])

            txt.insert(
                tk.END,
                f"ID: {row[0]} | Role: {row[1]} | Score: {row[2]}\nFeedback: {row[3]}\n\n"
            )

        # Analytics summary
        txt.insert(
            tk.END,
            "\n=== ANALYTICS ===\n"
        )

        txt.insert(
            tk.END,
            summary(scores)
        )
