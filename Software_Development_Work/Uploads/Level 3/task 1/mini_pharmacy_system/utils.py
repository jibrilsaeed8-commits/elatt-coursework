from __future__ import annotations
from datetime import datetime

def clean_text(value: str) -> str:
    return value.strip()

def validate_medicine_data(
    medicine_id: str,
    name: str,
    category: str,
    price: str,
    quantity: str,
    expiry_date: str,
) -> tuple[bool, str]:
    medicine_id = clean_text(medicine_id)
    name = clean_text(name)
    category = clean_text(category)
    expiry_date = clean_text(expiry_date)

    if not all([medicine_id, name, category, price.strip(), quantity.strip(), expiry_date]):
        return False, "All fields are required."

    try:
        price_value = float(price)
        if price_value < 0:
            return False, "Price must be 0 or higher."
    except ValueError:
        return False, "Price must be a valid number."

    try:
        quantity_value = int(quantity)
        if quantity_value < 0:
            return False, "Quantity must be 0 or higher."
    except ValueError:
        return False, "Quantity must be a whole number."

    try:
        datetime.strptime(expiry_date, "%Y-%m-%d")
    except ValueError:
        return False, "Expiry date must use YYYY-MM-DD format."

    return True, "Valid data."
