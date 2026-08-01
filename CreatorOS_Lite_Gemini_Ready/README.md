# CreatorOS Lite (Gemini edition)

CreatorOS Lite is a desktop app for content creators built with Python and
CustomTkinter. Every studio page (video ideas, scripts, SEO, competitor
analysis, weekly planning, trends, comment replies) sends a prompt to the
Google Gemini API (`gemini-2.5-flash`) and shows the response. Projects are
saved to a local SQLite database and can be exported as .txt, .docx or .pdf.

## Setup

1. Create the virtual environment and install dependencies (already done on
   this machine — only needed again on a new computer):

   ```
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

2. Get a free Gemini API key from https://aistudio.google.com/apikey
   (sign in with Google, click "Create API key", copy it).

3. Open `settings.json` and paste the key into the empty field:

   ```json
   "gemini_api_key": "PASTE-YOUR-KEY-HERE"
   ```

## Run

- Main app: `.venv\Scripts\python main.py`
- Standalone API demo: `.venv\Scripts\python jibril_gemini_demo.py`

## Changes made this week (Jibril)

- Replaced the API key and personal paths in `settings.json` with my own.
  The key is read by `settings.py` and passed through `content_engine.py`
  to `gemini_client.py`, which configures the Google SDK.
- Fixed `requirements.txt`: `python-docx` and `reportlab` are imported by
  `export_manager.py` but were missing, so exports crashed on a fresh install.
- Rebuilt `.venv` — the bundled one pointed at another machine's Python.
- Fixed the Dashboard text that claimed the app runs "without external APIs"
  (this version is built around the Gemini API).
- **New feature — Reply Studio**: paste a viewer comment, pick a tone, and
  Gemini writes three reply options. Implemented as
  `ContentEngine.generate_comment_replies()` plus a new page, sidebar entry,
  and handler in `ui.py`. Save and export work for it like any other studio.
- **Standalone program — `jibril_gemini_demo.py`**: a command-line program
  that calls the Gemini API directly (ask anything, summarise text, generate
  video ideas), independent of the main app.
- Moved the sample database that came with the zip to
  `creatoros_muhammad_sample.db.bak` so Project History starts fresh; the app
  recreates `creatoros.db` automatically on first run.

## Known note

The `google-generativeai` package prints a deprecation warning — Google has
ended support for it in favour of the newer `google-genai` SDK. The app still
works; migrating `gemini_client.py` to the new SDK would be a good follow-up
exercise.
