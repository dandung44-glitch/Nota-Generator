"""Shared transaction form: items table + payment + live totals summary."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, QComboBox, QFrame,
)

from engine.calculator import Calculator
from ui.items_table_widget import ItemsTableWidget
from utils import config


class TransactionForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._tax_rate = config.DEFAULT_TAX_RATE
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)

        items_header = QLabel("ITEM TRANSAKSI")
        items_header.setObjectName("SectionHeader")
        layout.addWidget(items_header)

        self.items_table = ItemsTableWidget()
        self.items_table.items_changed.connect(self._recalc)
        layout.addWidget(self.items_table)

        # payment + totals row
        bottom = QHBoxLayout()
        bottom.setSpacing(16)

        pay_box = QVBoxLayout()
        pay_box.setSpacing(6)
        pay_label = QLabel("Metode Pembayaran")
        pay_label.setObjectName("Subtitle")
        self.payment_combo = QComboBox()
        self.payment_combo.addItems(config.PAYMENT_METHODS)
        pay_box.addWidget(pay_label)
        pay_box.addWidget(self.payment_combo)
        pay_box.addStretch(1)
        bottom.addLayout(pay_box, 1)

        # totals card
        totals_card = QFrame()
        totals_card.setObjectName("Card")
        grid = QGridLayout(totals_card)
        grid.setContentsMargins(18, 14, 18, 14)
        grid.setVerticalSpacing(6)
        self.lbl_subtotal = QLabel("Rp 0")
        self.lbl_tax = QLabel("Rp 0")
        self.lbl_total = QLabel("Rp 0")
        self.lbl_total.setStyleSheet("font-size:20px;font-weight:800;")
        self.tax_caption = QLabel(f"PPN ({self._tax_rate:g}%)")

        for row, (cap, val) in enumerate([
            (QLabel("Subtotal"), self.lbl_subtotal),
            (self.tax_caption, self.lbl_tax),
        ]):
            cap.setObjectName("Subtitle")
            val.setAlignment(Qt.AlignmentFlag.AlignRight)
            grid.addWidget(cap, row, 0)
            grid.addWidget(val, row, 1)
        total_cap = QLabel("TOTAL")
        total_cap.setStyleSheet("font-weight:800;")
        self.lbl_total.setAlignment(Qt.AlignmentFlag.AlignRight)
        grid.addWidget(total_cap, 2, 0)
        grid.addWidget(self.lbl_total, 2, 1)
        bottom.addWidget(totals_card, 1)

        layout.addLayout(bottom)

        # seed a few rows for convenience
        self.items_table.add_row("Nasi Goreng", 2, 50000, 10)
        self.items_table.add_row("Es Teh", 2, 5000, 0)

    def set_tax_rate(self, rate: float):
        self._tax_rate = rate
        self.tax_caption.setText(f"PPN ({rate:g}%)" if rate > 0 else "Tanpa PPN")
        self._recalc()

    def _recalc(self):
        items, err = self.items_table.get_items()
        if err:
            return
        result = Calculator.calculate_transaction(items, self._tax_rate)
        self.lbl_subtotal.setText(Calculator.format_currency(result["subtotal"]))
        self.lbl_tax.setText(Calculator.format_currency(result["tax"]))
        self.lbl_total.setText(Calculator.format_currency(result["grand_total"]))

    def get_items(self):
        return self.items_table.get_items()

    def get_payment_method(self):
        return self.payment_combo.currentText()
