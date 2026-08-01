from __future__ import annotations
import json
from pathlib import Path
from models import Medicine

class PharmacyManager:
    def __init__(self, file_path: str = "data/medicines.json") -> None:
        self.file_path = Path(file_path)
        self.medicines: list[Medicine] = []
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        self.load()

    def add_medicine(self, medicine: Medicine) -> None:
        if self.find_by_id(medicine.medicine_id):
            raise ValueError(f"Medicine ID '{medicine.medicine_id}' already exists.")
        self.medicines.append(medicine)
        self.save()

    def update_medicine(self, medicine_id: str, updated: Medicine) -> None:
        for index, medicine in enumerate(self.medicines):
            if medicine.medicine_id == medicine_id:
                if updated.medicine_id != medicine_id and self.find_by_id(updated.medicine_id):
                    raise ValueError(f"Medicine ID '{updated.medicine_id}' already exists.")
                self.medicines[index] = updated
                self.save()
                return
        raise ValueError("Medicine not found.")

    def delete_medicine(self, medicine_id: str) -> None:
        original_count = len(self.medicines)
        self.medicines = [m for m in self.medicines if m.medicine_id != medicine_id]
        if len(self.medicines) == original_count:
            raise ValueError("Medicine not found.")
        self.save()

    def find_by_id(self, medicine_id: str) -> Medicine | None:
        for medicine in self.medicines:
            if medicine.medicine_id == medicine_id:
                return medicine
        return None

    def search(self, keyword: str) -> list[Medicine]:
        keyword = keyword.strip().lower()
        if not keyword:
            return list(self.medicines)
        return [
            medicine
            for medicine in self.medicines
            if keyword in medicine.medicine_id.lower()
            or keyword in medicine.name.lower()
            or keyword in medicine.category.lower()
            or keyword in medicine.expiry_date.lower()
        ]

    def get_low_stock(self, threshold: int = 10) -> list[Medicine]:
        return [medicine for medicine in self.medicines if medicine.quantity <= threshold]

    def save(self) -> None:
        data = [medicine.to_dict() for medicine in self.medicines]
        self.file_path.write_text(json.dumps(data, indent=4), encoding="utf-8")

    def load(self) -> None:
        if not self.file_path.exists():
            self._load_sample_data()
            return
        try:
            raw = json.loads(self.file_path.read_text(encoding="utf-8"))
            self.medicines = [Medicine.from_dict(item) for item in raw]
        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            self._load_sample_data()
            self.save()

    def _load_sample_data(self) -> None:
        self.medicines = [
            Medicine("MED001", "Paracetamol", "Pain Relief", 2.99, 50, "2027-11-30"),
            Medicine("MED002", "Amoxicillin", "Antibiotic", 7.50, 12, "2026-09-15"),
            Medicine("MED003", "Cetirizine", "Allergy", 4.25, 8, "2026-12-01"),
            Medicine("MED004", "Ibuprofen", "Pain Relief", 3.49, 25, "2027-04-20"),
        ]
        self.save()
