
"""VisionGuard AI — Real-time security monitoring application.

Entry point for the desktop application. Initializes Tkinter root window
and starts the UI event loop.
"""

import tkinter as tk
import sys

from ui import VisionGuardUI

# Application constants
APP_TITLE = "VisionGuard AI"
APP_WIDTH = 1400
APP_HEIGHT = 800
BG_COLOR = "#1e1e2f"


def main():
    """Initialize and run the application."""
    try:
        root = tk.Tk()
        root.title(APP_TITLE)
        root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        root.configure(bg=BG_COLOR)

        # Initialize UI
        VisionGuardUI(root)

        # Start event loop
        root.mainloop()
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
