"""Quick Mode form: pick a pre-configured store + transaction form."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QFrame,
)

from models.store import Store
from ui.transaction_form import TransactionForm
from utils import storage


class QuickModeForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.stores = [Store(d) for d in storage.load_stores()]
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)

        store_card = QFrame()
        store_card.setObjectName("Card")
        sc = QVBoxLayout(store_card)
        sc.setContentsMargins(18, 16, 18, 16)
        sc.setSpacing(8)
        header = QLabel("PILIH TOKO")
        header.setObjectName("SectionHeader")
        sc.addWidget(header)

        self.store_combo = QComboBox()
        for s in self.stores:
            self.store_combo.addItem(f"{s.name}  ·  {s.type}", s)
        self.store_combo.currentIndexChanged.connect(self._on_store_changed)
        sc.addWidget(self.store_combo)

        self.store_detail = QLabel("")
        self.store_detail.setObjectName("Subtitle")
        self.store_detail.setWordWrap(True)
        sc.addWidget(self.store_detail)
        layout.addWidget(store_card)

        self.transaction_form = TransactionForm()
        layout.addWidget(self.transaction_form, 1)

        if self.stores:
            self._on_store_changed(0)

    def _on_store_changed(self, _idx):
        store = self.current_store()
        if not store:
            return
        bits = [store.address]
        if store.phone:
            bits.append(f"Telp: {store.phone}")
        bits.append(f"Lebar {store.default_width_mm}mm · PPN {store.default_tax_rate:g}%")
        self.store_detail.setText("   ".join(b for b in bits if b))
        self.transaction_form.set_tax_rate(store.default_tax_rate)

    def current_store(self) -> Store:
        return self.store_combo.currentData()

    def get_items(self):
        return self.transaction_form.get_items()

    def get_payment_method(self):
        return self.transaction_form.get_payment_method()

    def get_tax_rate(self):
        store = self.current_store()
        return store.default_tax_rate if store else 10
