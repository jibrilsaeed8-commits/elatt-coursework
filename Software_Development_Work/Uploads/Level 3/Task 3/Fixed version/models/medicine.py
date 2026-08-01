class Medicine:

    def __init__(self, med_id, name, category, price, quantity):
        self.med_id = med_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "id": self.med_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity
        }

    @staticmethod
    def from_dict(data):
        return Medicine(
            data["id"],
            data["name"],
            data.get("category", ""),  # FIX: category missing previously
            data["price"],
            data["quantity"]
        )
