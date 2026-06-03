"""Input validation rules for items and transactions."""
from typing import List, Tuple

from models.transaction import TransactionItem


class Validator:
    # Item validation
    MIN_QUANTITY = 1
    MAX_QUANTITY = 999
    MIN_PRICE = 1000
    MAX_PRICE = 10_000_000
    MIN_DISCOUNT = 0
    MAX_DISCOUNT = 100

    # Transaction validation
    MIN_ITEMS = 1
    MAX_ITEMS = 15
    MIN_TAX_RATE = 0
    MAX_TAX_RATE = 50

    @staticmethod
    def validate_item(name: str, qty: int, price: float, discount: float) -> Tuple[bool, str]:
        if not name or len(name) > 50:
            return False, "Nama item harus 1-50 karakter."
        if not (Validator.MIN_QUANTITY <= qty <= Validator.MAX_QUANTITY):
            return False, f"Qty harus {Validator.MIN_QUANTITY}-{Validator.MAX_QUANTITY}."
        if not (Validator.MIN_PRICE <= price <= Validator.MAX_PRICE):
            return (
                False,
                f"Harga harus Rp {Validator.MIN_PRICE:,}-Rp {Validator.MAX_PRICE:,}.",
            )
        if not (Validator.MIN_DISCOUNT <= discount <= Validator.MAX_DISCOUNT):
            return False, "Diskon harus 0-100%."
        return True, ""

    @staticmethod
    def validate_transaction(items: List[TransactionItem]) -> Tuple[bool, str]:
        if len(items) < Validator.MIN_ITEMS or len(items) > Validator.MAX_ITEMS:
            return False, f"Transaksi harus berisi {Validator.MIN_ITEMS}-{Validator.MAX_ITEMS} item."
        return True, ""

    @staticmethod
    def validate_tax_rate(rate: float) -> Tuple[bool, str]:
        if not (Validator.MIN_TAX_RATE <= rate <= Validator.MAX_TAX_RATE):
            return False, f"Pajak harus {Validator.MIN_TAX_RATE}-{Validator.MAX_TAX_RATE}%."
        return True, ""
