
import json
from models.medicine import Medicine

class StorageService:

    def __init__(self, filename="data/medicines.json"):
        self.filename = filename

    def load(self):
        try:
            with open(self.filename,"r") as f:
                data = json.load(f)
                return [Medicine.from_dict(d) for d in data]
        except:
            # BUG 3: silently ignoring all errors
            return []

    def save(self, medicines):
        with open(self.filename,"w") as f:
            json.dump([m.to_dict() for m in medicines], f)
