
from services.storage import StorageService

class PharmacyManager:

    def __init__(self):
        self.storage = StorageService()
        self.medicines = self.storage.load()

    def add_medicine(self, med):
        self.medicines.append(med)
        self.storage.save(self.medicines)

    def delete_medicine(self, med_id):
        self.medicines = [m for m in self.medicines if m.med_id != med_id]
        self.storage.save(self.medicines)

    def search(self, name):
        return [m for m in self.medicines if name.lower() in m.name.lower()]

    def low_stock(self):
        return [m for m in self.medicines if m.quantity < 5]

    def all(self):
        return self.medicines
