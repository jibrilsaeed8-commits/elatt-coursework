import json
from pathlib import Path

DEFAULT = {
    'theme': 'dark',
    'autosave_enabled': True,
    'autosave_interval_seconds': 300,
    'default_export_folder': str(Path.cwd()),
    'creator_name': 'Creator',
    'notification_duration_ms': 3500,
    'gemini_api_key': '',
}

CONFIG_FILE = Path(__file__).parent / 'settings.json'


class SettingsManager:
    def __init__(self):
        self.path = CONFIG_FILE
        self.data = DEFAULT.copy()
        self.load()

    def load(self):
        try:
            if self.path.exists():
                with open(self.path, 'r', encoding='utf-8') as file:
                    stored = json.load(file)
                    self.data.update(stored)
        except (json.JSONDecodeError, OSError):
            self.save()

    def save(self):
        try:
            with open(self.path, 'w', encoding='utf-8') as file:
                json.dump(self.data, file, indent=4)
        except OSError:
            pass

    def get(self, key, default=None):
        return self.data.get(key, default)

    def update(self, key, value):
        self.data[key] = value
        self.save()
