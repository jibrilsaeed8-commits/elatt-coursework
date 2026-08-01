# ================= MAIN APPLICATION =================
# Entry point for the NLP Interview Platform.

import tkinter as tk

from ui import InterviewUI


def main():
    root = tk.Tk()
    root.title("NLP Interview Platform")
    root.geometry("1400x800")
    root.configure(bg="#1e1e2f")
    InterviewUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
