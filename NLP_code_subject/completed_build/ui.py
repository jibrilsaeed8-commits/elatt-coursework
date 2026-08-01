# ================= USER INTERFACE =================
# Tkinter front end for the AI Interview Platform. The UI surfaces the
# NLP metrics computed by ai_engine.AIAnalyzer so the candidate can see
# which signals drove their score.

import tkinter as tk
from tkinter import messagebox

from analytics import summary
from database import get_history, save_interview, setup
from logic import InterviewEngine
from recommendation import generate

setup()

BG = "#1e1e2f"
SIDE = "#2d2d44"
RIGHT = "#25253a"
BTN = "#4CAF50"
ACCENT = "#3498db"


class InterviewUI:

    def __init__(self, root):
        self.root = root
        self.engine = InterviewEngine()
        root.configure(bg=BG)

        self._build_sidebar(root)
        self._build_center(root)
        self._build_ai_panel(root)

    # ---------- Layout ----------

    def _build_sidebar(self, root):
        left = tk.Frame(root, bg=SIDE, width=230)
        left.pack(side="left", fill="y")

        tk.Label(left, text="Interview Roles", bg=SIDE, fg="white",
                 font=("Segoe UI", 16, "bold")).pack(pady=20)

        for role in ("Software Developer", "Cyber Security", "Data Analyst"):
            tk.Button(left, text=role, bg=BTN, fg="white", width=22,
                      command=lambda r=role: self.start_interview(r)).pack(pady=10)

        tk.Button(left, text="View History", bg=ACCENT, fg="white", width=22,
                  command=self.show_history).pack(pady=30)

    def _build_center(self, root):
        center = tk.Frame(root, bg=BG)
        center.pack(side="left", expand=True, fill="both")

        tk.Label(center, text="NLP Interview Platform", bg=BG, fg="white",
                 font=("Segoe UI", 22, "bold")).pack(pady=20)

        self.question = tk.Label(center,
                                 text="Select an interview role to begin.",
                                 bg=BG, fg="white",
                                 font=("Segoe UI", 15), wraplength=600)
        self.question.pack(pady=25)

        self.progress = tk.Label(center, text="Question 0/0",
                                 bg=BG, fg="lightgray")
        self.progress.pack()

        self.answer_box = tk.Text(center, height=10, width=75,
                                  font=("Segoe UI", 11))
        self.answer_box.pack(pady=25)

        tk.Button(center, text="Analyze Answer", bg=BTN, fg="white",
                  width=25, font=("Segoe UI", 11, "bold"),
                  command=self.process_answer).pack()

    def _build_ai_panel(self, root):
        right = tk.Frame(root, bg=RIGHT, width=320)
        right.pack(side="right", fill="y")

        tk.Label(right, text="NLP Analysis", bg=RIGHT, fg="white",
                 font=("Segoe UI", 16, "bold")).pack(pady=20)

        # Numeric scores
        self.tech = self._metric(right, "Technical (keywords)", "lightgreen")
        self.semantic = self._metric(right, "Semantic similarity", "#9bd1ff")
        self.clarity = self._metric(right, "Clarity (Flesch)", "#ffe28a")
        self.delivery = self._metric(right, "Delivery", "#ffb38a")
        self.total = self._metric(right, "Total", "orange")

        # NLP detail
        self.similarity = tk.Label(right, text="Cosine similarity: -",
                                   bg=RIGHT, fg="white")
        self.similarity.pack(pady=2)
        self.flesch_label = tk.Label(right, text="Flesch reading ease: -",
                                     bg=RIGHT, fg="white")
        self.flesch_label.pack(pady=2)
        self.sentiment_label = tk.Label(right, text="Sentiment polarity: -",
                                        bg=RIGHT, fg="white")
        self.sentiment_label.pack(pady=2)

        self.matches = tk.Label(right, text="Keywords matched: -",
                                bg=RIGHT, fg="white", wraplength=280,
                                justify="left")
        self.matches.pack(pady=10)
        self.missing = tk.Label(right, text="Missing keywords: -",
                                bg=RIGHT, fg="#ff9b9b", wraplength=280,
                                justify="left")
        self.missing.pack(pady=2)

        self.feedback = tk.Label(right,
                                 text="NLP feedback will appear here.",
                                 bg=RIGHT, fg="white", wraplength=280,
                                 justify="left")
        self.feedback.pack(pady=15)

        self.recommend = tk.Label(right,
                                  text="Recommendations will appear here.",
                                  bg=RIGHT, fg="yellow", wraplength=280,
                                  justify="left")
        self.recommend.pack(pady=15)

    def _metric(self, parent, label, colour):
        var = tk.Label(parent, text=f"{label}: 0", bg=RIGHT, fg=colour,
                       font=("Segoe UI", 11, "bold"))
        var.pack(pady=4)
        var.label_prefix = label
        return var

    # ---------- Flow ----------

    def start_interview(self, role):
        self.engine.start(role)
        self._reset_panel()
        self.load_question()

    def load_question(self):
        self.question.config(text=self.engine.get_question())
        self.progress.config(
            text=f"Question {self.engine.current + 1}/{len(self.engine.questions)}"
        )
        self.answer_box.delete("1.0", tk.END)

    def process_answer(self):
        answer = self.answer_box.get("1.0", tk.END).strip()
        if not answer:
            messagebox.showerror("Error", "Please enter an answer.")
            return

        result = self.engine.analyze(answer)
        self._render(result)
        self.engine.next()

        if self.engine.finished():
            self._finish_session(result)
        else:
            self.load_question()

    def _render(self, r):
        self._set(self.tech, r["technical"], "/40")
        self._set(self.semantic, r["semantic"], "/30")
        self._set(self.clarity, r["clarity"], "/20")
        self._set(self.delivery, r["delivery"], "/10")
        self._set(self.total, r["total"], "/100")

        self.similarity.config(text=f"Cosine similarity: {r['similarity']}")
        self.flesch_label.config(text=f"Flesch reading ease: {r['flesch']}")
        self.sentiment_label.config(
            text=f"Sentiment polarity: {round(r['sentiment']['polarity'], 2)}"
        )
        self.matches.config(
            text=f"Keywords matched: {', '.join(r['matches']) or 'none'}"
        )
        self.missing.config(
            text=f"Missing keywords: {', '.join(r['missing']) or 'none'}"
        )
        self.feedback.config(text=r["feedback"])
        self.recommend.config(text=generate(r))

    def _set(self, widget, value, suffix=""):
        widget.config(text=f"{widget.label_prefix}: {value}{suffix}")

    def _finish_session(self, last_result):
        history = self.engine.history
        avg_sim = sum(r["similarity"] for r in history) / max(len(history), 1)
        avg_flesch = sum(r["flesch"] for r in history) / max(len(history), 1)
        save_interview(
            self.engine.role,
            self.engine.total_score,
            last_result["feedback"],
            avg_sim=avg_sim,
            avg_flesch=avg_flesch,
        )
        messagebox.showinfo(
            "Completed",
            f"Interview Complete!\nFinal score: {self.engine.total_score}\n"
            f"Average per question: {self.engine.average_score()}"
        )
        self.question.config(text="Interview Session Completed.")
        self.progress.config(text="Completed")

    def _reset_panel(self):
        for widget in (self.tech, self.semantic, self.clarity,
                       self.delivery, self.total):
            self._set(widget, 0)
        self.similarity.config(text="Cosine similarity: -")
        self.flesch_label.config(text="Flesch reading ease: -")
        self.sentiment_label.config(text="Sentiment polarity: -")
        self.matches.config(text="Keywords matched: -")
        self.missing.config(text="Missing keywords: -")
        self.feedback.config(text="NLP feedback will appear here.")
        self.recommend.config(text="Recommendations will appear here.")

    # ---------- History ----------

    def show_history(self):
        win = tk.Toplevel(self.root)
        win.title("Interview History")
        win.geometry("760x520")
        win.configure(bg=BG)

        txt = tk.Text(win, font=("Consolas", 10), bg="#11111c", fg="white")
        txt.pack(expand=True, fill="both")

        rows = get_history()
        for row in rows:
            txt.insert(
                tk.END,
                f"ID {row[0]} | {row[1]} | Score: {row[2]}\n"
                f"  Feedback: {row[3]}\n\n",
            )

        txt.insert(tk.END, "\n=== ANALYTICS ===\n")
        txt.insert(tk.END, summary(rows))
        txt.config(state="disabled")
