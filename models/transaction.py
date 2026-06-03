"""Transaction and TransactionItem data models."""
from dataclasses import dataclass, field
from typing import List


@dataclass
class TransactionItem:
    name: str
    quantity: int
    unit_price: float
    discount_percent: float = 0.0

    @property
    def subtotal(self) -> float:
        return self.quantity * self.unit_price

    @property
    def discount_amount(self) -> float:
        return self.subtotal * (self.discount_percent / 100.0)

    @property
    def total(self) -> float:
        return self.subtotal - self.discount_amount


@dataclass
class Transaction:
    transaction_num: str
    date: str
    time: str
    items: List[TransactionItem] = field(default_factory=list)
    payment_method: str = "Cash"
    tax_rate: float = 10.0

    @property
    def subtotal(self) -> float:
        return sum(item.total for item in self.items)

    @property
    def tax_amount(self) -> float:
        return self.subtotal * (self.tax_rate / 100.0)

    @property
    def grand_total(self) -> float:
        return self.subtotal + self.tax_amount

    @property
    def item_count(self) -> int:
        return len(self.items)
