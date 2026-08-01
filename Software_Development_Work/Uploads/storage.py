
import json
import os
from models.medicine import Medicine

class StorageService:
    def __init__(self, filename="data/medicines.json"):
        self.filename = filename
        self._ensure_directory()

    def _ensure_directory(self):
        directory = os.path.dirname(self.filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def load(self):
        try:
            with open(self.filename,"r") as f:
                data = json.load(f)
                return [Medicine.from_dict(d) for d in data]
        except:
            return []

    def save(self, medicines):
        self._ensure_directory()
        with open(self.filename,"w") as f:
            json.dump([m.to_dict() for m in medicines], f, indent=4)
