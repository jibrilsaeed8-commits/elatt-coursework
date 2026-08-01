
from gui.app import PharmacyApp

# BUG 1: Program starts but no error handling if GUI fails
if __name__ == "__main__":
    app = PharmacyApp()
    app.run()
