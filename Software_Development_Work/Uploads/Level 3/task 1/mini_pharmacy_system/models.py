from __future__ import annotations
from dataclasses import dataclass, asdict

@dataclass(slots=True)
class Medicine:
    medicine_id: str
    name: str
    category: str
    price: float
    quantity: int
    expiry_date: str

    def update_stock(self, quantity: int) -> None:
        self.quantity = quantity

    def is_low_stock(self, threshold: int = 10) -> bool:
        return self.quantity <= threshold

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Medicine":
        return cls(
            medicine_id=str(data["medicine_id"]).strip(),
            name=str(data["name"]).strip(),
            category=str(data["category"]).strip(),
            price=float(data["price"]),
            quantity=int(data["quantity"]),
            expiry_date=str(data["expiry_date"]).strip(),
        )
