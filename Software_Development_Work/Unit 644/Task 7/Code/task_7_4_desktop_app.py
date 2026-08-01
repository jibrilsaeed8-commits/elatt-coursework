"""7.4 Desktop Application – Simple Tkinter student system."""

import tkinter as tk

window = tk.Tk()
window.title("Student System")
window.geometry("300x200")

heading = tk.Label(window, text="Student Application", font=("Arial", 14, "bold"))
heading.pack(pady=15)

name_label = tk.Label(window, text="Enter Name:")
name_label.pack()

name_entry = tk.Entry(window)
name_entry.pack()

def greet():
    entered = name_entry.get()
    if entered:
        result_label.config(text=f"Welcome, {entered}!")
    else:
        result_label.config(text="Please enter a name.")

btn = tk.Button(window, text="Submit", command=greet)
btn.pack(pady=8)

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()
