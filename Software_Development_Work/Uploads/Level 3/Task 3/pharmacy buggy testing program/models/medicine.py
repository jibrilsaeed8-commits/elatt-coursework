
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

    # BUG 2: from_dict missing category (causes issues when loading)
    @staticmethod
    def from_dict(data):
        return Medicine(
            data["id"],
            data["name"],
            "",
            data["price"],
            data["quantity"]
        )
