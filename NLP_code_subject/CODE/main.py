
# ================= MAIN APPLICATION =================
# FINAL AI INTERVIEW PLATFORM

# Import Tkinter
import tkinter as tk

# Import main user interface
from ui import InterviewUI

# Create main window
root = tk.Tk()

# Configure main window
root.title("Enterprise AI Interview Platform")
root.geometry("1400x800")
root.configure(bg="#1e1e2f")

# Load interface
InterviewUI(root)

# Start application
root.mainloop()
