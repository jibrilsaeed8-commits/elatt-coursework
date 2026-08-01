"""
Jibril's Gemini API demo
------------------------
A small standalone program that talks to the Google Gemini API directly,
without the CreatorOS Lite interface. Run it from the project folder:

    .venv\\Scripts\\python jibril_gemini_demo.py

It reads the API key from the same settings.json the main app uses.
"""

import json
from pathlib import Path

import google.generativeai as genai

SETTINGS_FILE = Path(__file__).parent / 'settings.json'
MODEL_NAME = 'gemini-2.5-flash'


def load_api_key():
    """Read the Gemini API key from settings.json."""
    try:
        with open(SETTINGS_FILE, 'r', encoding='utf-8') as file:
            return json.load(file).get('gemini_api_key', '')
    except (OSError, json.JSONDecodeError):
        return ''


def ask_gemini(model, prompt):
    """Send one prompt to Gemini and return the text reply."""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as exc:
        return f'Gemini Error: {exc}'


def main():
    api_key = load_api_key()
    if not api_key:
        print('No API key found. Paste your key into settings.json under "gemini_api_key" first.')
        return

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)

    print(f'Connected to {MODEL_NAME}.')
    print('Pick an option:')
    print('  1 - Ask Gemini anything')
    print('  2 - Summarise a piece of text')
    print('  3 - Get 5 video ideas for a topic')
    print('  q - Quit')

    while True:
        choice = input('\n> ').strip().lower()
        if choice == 'q':
            print('Bye!')
            break
        elif choice == '1':
            question = input('Your question: ').strip()
            print('\n' + ask_gemini(model, question))
        elif choice == '2':
            text = input('Paste the text to summarise: ').strip()
            print('\n' + ask_gemini(model, f'Summarise this in 3 bullet points: {text}'))
        elif choice == '3':
            topic = input('Topic: ').strip()
            print('\n' + ask_gemini(model, f'Give me 5 short video ideas about "{topic}" with a title and one-line description each.'))
        else:
            print('Type 1, 2, 3 or q.')


if __name__ == '__main__':
    main()
