
from services.storage import StorageService

class PharmacyManager:

    def __init__(self):
        self.storage = StorageService()
        self.medicines = self.storage.load()

    def add_medicine(self, med):
        # BUG 4: no validation for negative quantity or invalid price
        self.medicines.append(med)
        self.storage.save(self.medicines)

    def delete_medicine(self, med_id):
        # BUG 5: incorrect comparison may fail sometimes
        self.medicines = [m for m in self.medicines if m.med_id == med_id]
        self.storage.save(self.medicines)

    def search(self, name):
        # BUG 6: search is case sensitive and incomplete
        return [m for m in self.medicines if name in m.name]

    def low_stock(self):
        # BUG 7: wrong logic (should be <5 but uses >5)
        return [m for m in self.medicines if m.quantity > 5]

    def all(self):
        return self.medicines
