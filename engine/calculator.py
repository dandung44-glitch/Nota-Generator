"""Calculation engine for items and transactions."""
from typing import List

from models.transaction import TransactionItem
from utils import helpers


class Calculator:
    @staticmethod
    def calculate_item(quantity: int, unit_price: float, discount_percent: float) -> dict:
        subtotal = quantity * unit_price
        discount = subtotal * (discount_percent / 100.0)
        total = subtotal - discount
        return {"subtotal": subtotal, "discount": discount, "total": total}

    @staticmethod
    def calculate_transaction(items: List[TransactionItem], tax_rate: float) -> dict:
        subtotal = sum(item.total for item in items)
        tax = subtotal * (tax_rate / 100.0)
        grand_total = subtotal + tax
        return {
            "subtotal": subtotal,
            "tax": tax,
            "grand_total": grand_total,
            "item_count": len(items),
            "tax_rate": tax_rate,
        }

    @staticmethod
    def format_currency(amount: float) -> str:
        return helpers.format_currency(amount)
