from gui.app import PharmacyApp

if __name__ == "__main__":
    try:
        app = PharmacyApp()
        app.run()
    except Exception as e:
        # FIX: added crash protection so app doesn't silently fail
        print("Error starting application:", e)
