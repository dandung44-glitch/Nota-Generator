"""Editable items table widget with live subtotal calculation."""
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox,
)

from engine.validator import Validator
from models.transaction import TransactionItem
from utils import helpers

HEADERS = ["Nama Item", "Qty", "Harga Satuan", "Diskon %", "Subtotal"]


class ItemsTableWidget(QWidget):
    items_changed = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        self.table = QTableWidget(0, len(HEADERS))
        self.table.setHorizontalHeaderLabels(HEADERS)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in range(1, len(HEADERS)):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setMinimumHeight(220)
        self.table.itemChanged.connect(self._on_item_changed)
        layout.addWidget(self.table)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        self.btn_add = QPushButton("+ Tambah Item")
        self.btn_add.clicked.connect(lambda: self.add_row())
        self.btn_remove = QPushButton("Hapus Terpilih")
        self.btn_remove.clicked.connect(self.remove_selected)
        self.btn_clear = QPushButton("Kosongkan")
        self.btn_clear.setObjectName("Danger")
        self.btn_clear.clicked.connect(self.clear_all)
        btn_row.addWidget(self.btn_add)
        btn_row.addWidget(self.btn_remove)
        btn_row.addWidget(self.btn_clear)
        btn_row.addStretch(1)
        layout.addLayout(btn_row)

    def add_row(self, name="", qty=1, price=10000, discount=0):
        self.table.blockSignals(True)
        r = self.table.rowCount()
        self.table.insertRow(r)
        self.table.setItem(r, 0, QTableWidgetItem(str(name)))
        self.table.setItem(r, 1, QTableWidgetItem(str(qty)))
        self.table.setItem(r, 2, QTableWidgetItem(str(int(price))))
        self.table.setItem(r, 3, QTableWidgetItem(str(discount)))
        subtotal_item = QTableWidgetItem("")
        subtotal_item.setFlags(Qt.ItemFlag.ItemIsEnabled)  # read-only
        subtotal_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.table.setItem(r, 4, subtotal_item)
        self.table.blockSignals(False)
        self._recalc_row(r)
        self.items_changed.emit()

    def remove_selected(self):
        rows = sorted({i.row() for i in self.table.selectedItems()}, reverse=True)
        for r in rows:
            self.table.removeRow(r)
        self.items_changed.emit()

    def clear_all(self):
        if self.table.rowCount() == 0:
            return
        confirm = QMessageBox.question(
            self, "Kosongkan", "Hapus semua item?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if confirm == QMessageBox.StandardButton.Yes:
            self.table.setRowCount(0)
            self.items_changed.emit()

    def _on_item_changed(self, item):
        if item.column() in (1, 2, 3):
            self._recalc_row(item.row())
        self.items_changed.emit()

    def _read_num(self, row, col, cast, default):
        widget = self.table.item(row, col)
        if widget is None:
            return default
        try:
            return cast(str(widget.text()).replace(",", "").strip())
        except (ValueError, TypeError):
            return default

    def _recalc_row(self, row):
        qty = self._read_num(row, 1, int, 0)
        price = self._read_num(row, 2, float, 0)
        disc = self._read_num(row, 3, float, 0)
        total = qty * price * (1 - disc / 100.0)
        cell = self.table.item(row, 4)
        if cell:
            self.table.blockSignals(True)
            cell.setText(helpers.format_currency(total))
            self.table.blockSignals(False)

    def get_items(self):
        """Return (items, error_message). error_message empty on success."""
        items = []
        for r in range(self.table.rowCount()):
            name_item = self.table.item(r, 0)
            name = name_item.text().strip() if name_item else ""
            qty = self._read_num(r, 1, int, 0)
            price = self._read_num(r, 2, float, 0)
            disc = self._read_num(r, 3, float, 0)
            if not name and qty == 0 and price == 0:
                continue  # skip blank row
            ok, msg = Validator.validate_item(name, qty, price, disc)
            if not ok:
                return [], f"Baris {r + 1}: {msg}"
            items.append(TransactionItem(name, qty, price, disc))
        return items, ""
