import customtkinter as ctk
from tkinter import messagebox
from settings import SettingsManager
from ui import CreatorOSUI

try:
    ctk.set_appearance_mode(SettingsManager().data.get('theme', 'dark'))
    ctk.set_default_color_theme('dark-blue')
except Exception:
    pass

try:
    root = ctk.CTk()
    root.title('CreatorOS Lite')
    root.geometry('1280x820')
    root.minsize(1100, 720)
    CreatorOSUI(root)
    root.mainloop()
except ModuleNotFoundError as exc:
    messagebox.showerror(
        'Missing Dependency',
        'customtkinter is required. Install it with `pip install customtkinter` and restart the app.'
    )
    raise exc
