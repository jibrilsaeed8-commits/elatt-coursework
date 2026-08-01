import json
from models.medicine import Medicine

class StorageService:

    def __init__(self, filename="data/medicines.json"):
        self.filename = filename

    def load(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                return [Medicine.from_dict(d) for d in data]
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            # FIX: handle corrupted JSON instead of crashing
            print("Error: Corrupted JSON file")
            return []
        except Exception as e:
            # FIX: catch unexpected errors
            print("Unexpected error:", e)
            return []

    def save(self, medicines):
        with open(self.filename, "w") as f:
            json.dump([m.to_dict() for m in medicines], f, indent=4)
