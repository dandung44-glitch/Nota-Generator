"""Advanced Mode form: custom store config + transaction form."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QLabel, QLineEdit, QComboBox,
    QPlainTextEdit, QSpinBox, QRadioButton, QButtonGroup, QFrame,
)

from models.store import Store
from ui.transaction_form import TransactionForm
from utils import config


class AdvancedModeForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)

        store_card = QFrame()
        store_card.setObjectName("Card")
        sc = QVBoxLayout(store_card)
        sc.setContentsMargins(18, 16, 18, 16)
        sc.setSpacing(10)
        header = QLabel("KONFIGURASI TOKO")
        header.setObjectName("SectionHeader")
        sc.addWidget(header)

        form = QFormLayout()
        form.setSpacing(10)
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Nama toko")
        self.type_combo = QComboBox()
        self.type_combo.addItems(config.STORE_TYPES)
        self.address_edit = QPlainTextEdit()
        self.address_edit.setPlaceholderText("Alamat lengkap")
        self.address_edit.setFixedHeight(56)
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("(opsional)")
        self.logo_edit = QPlainTextEdit()
        self.logo_edit.setPlaceholderText("Logo ASCII (opsional)")
        self.logo_edit.setFixedHeight(56)
        self.logo_edit.setStyleSheet("font-family: monospace;")

        self.tax_spin = QSpinBox()
        self.tax_spin.setRange(0, config.MAX_TAX_RATE)
        self.tax_spin.setValue(config.DEFAULT_TAX_RATE)
        self.tax_spin.setSuffix(" %")
        self.tax_spin.valueChanged.connect(
            lambda v: self.transaction_form.set_tax_rate(v)
        )

        # printer width radios
        width_row = QHBoxLayout()
        self.rb_58 = QRadioButton("58 mm")
        self.rb_80 = QRadioButton("80 mm")
        self.rb_80.setChecked(True)
        self.width_group = QButtonGroup(self)
        self.width_group.addButton(self.rb_58, 58)
        self.width_group.addButton(self.rb_80, 80)
        width_row.addWidget(self.rb_58)
        width_row.addWidget(self.rb_80)
        width_row.addStretch(1)
        width_container = QWidget()
        width_container.setLayout(width_row)

        form.addRow("Nama Toko", self.name_edit)
        form.addRow("Jenis Toko", self.type_combo)
        form.addRow("Alamat", self.address_edit)
        form.addRow("Telepon", self.phone_edit)
        form.addRow("Logo ASCII", self.logo_edit)
        form.addRow("Pajak (PPN)", self.tax_spin)
        form.addRow("Lebar Printer", width_container)
        sc.addLayout(form)
        layout.addWidget(store_card)

        self.transaction_form = TransactionForm()
        self.transaction_form.set_tax_rate(self.tax_spin.value())
        layout.addWidget(self.transaction_form, 1)

    def current_store(self) -> Store:
        return Store({
            "id": "custom",
            "name": self.name_edit.text().strip() or "Toko Tanpa Nama",
            "type": self.type_combo.currentText(),
            "address": self.address_edit.toPlainText().strip(),
            "phone": self.phone_edit.text().strip(),
            "logo_ascii": self.logo_edit.toPlainText().rstrip(),
            "default_width_mm": self.width_group.checkedId(),
            "default_tax_rate": self.tax_spin.value(),
        })

    def get_items(self):
        return self.transaction_form.get_items()

    def get_payment_method(self):
        return self.transaction_form.get_payment_method()

    def get_tax_rate(self):
        return self.tax_spin.value()
