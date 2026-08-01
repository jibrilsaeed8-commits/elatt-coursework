
class Medicine:
    def __init__(self, med_id, name, category, price, quantity, expiry):
        self.med_id = med_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.expiry = expiry

    def to_dict(self):
        return {
            "id": self.med_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
            "expiry": self.expiry
        }

    @staticmethod
    def from_dict(data):
        return Medicine(
            data["id"],
            data["name"],
            data["category"],
            data["price"],
            data["quantity"],
            data["expiry"]
        )
