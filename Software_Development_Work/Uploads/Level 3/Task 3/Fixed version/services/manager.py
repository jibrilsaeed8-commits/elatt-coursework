from services.storage import StorageService

class PharmacyManager:

    def __init__(self):
        self.storage = StorageService()
        self.medicines = self.storage.load()

    def add_medicine(self, med):
        # FIX: validation added (prevent negative values)
        if med.price < 0 or med.quantity < 0:
            raise ValueError("Price and quantity must be positive")

        self.medicines.append(med)
        self.storage.save(self.medicines)

    def delete_medicine(self, med_id):
        # FIX: corrected filtering logic (previously not removing correctly)
        self.medicines = [m for m in self.medicines if m.med_id != med_id]
        self.storage.save(self.medicines)

    def search(self, name):
        # FIX: case-insensitive search
        return [m for m in self.medicines if name.lower() in m.name.lower()]

    def low_stock(self):
        # FIX: main bug was 'quantity > 5'
        # Correct logic should return LOW stock (<5)
        return [m for m in self.medicines if m.quantity < 5]

    def all(self):
        return self.medicines
