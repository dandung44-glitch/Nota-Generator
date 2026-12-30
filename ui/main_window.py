"""Main application window with Quick/Advanced mode tabs."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTabWidget, QMessageBox, QScrollArea, QFrame,
)

from engine.validator import Validator
from models.transaction import Transaction
from ui.advanced_mode_form import AdvancedModeForm
from ui.preview_dialog import PreviewDialog
from ui.quick_mode_form import QuickModeForm
from utils import config, helpers


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{config.APP_NAME} v{config.APP_VERSION}")
        self.resize(config.WINDOW_WIDTH, config.WINDOW_HEIGHT)
        self._build()

    def _build(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(28, 24, 28, 24)
        root.setSpacing(16)

        # header
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title_box.setSpacing(2)
        title = QLabel(config.APP_NAME)
        title.setObjectName("Title")
        subtitle = QLabel("Generator nota otomatis untuk pelatihan ritel & restoran")
        subtitle.setObjectName("Subtitle")
        title_box.addWidget(title)
        title_box.addWidget(subtitle)
        header.addLayout(title_box)
        header.addStretch(1)
        pill = QLabel("20 Gaya Template")
        pill.setObjectName("Pill")
        header.addWidget(pill, 0, Qt.AlignmentFlag.AlignTop)
        root.addLayout(header)

        # tabs (mode selector)
        self.tabs = QTabWidget()
        self.quick_form = QuickModeForm()
        self.advanced_form = AdvancedModeForm()
        self.tabs.addTab(self._wrap_scroll(self.quick_form), "Quick Mode")
        self.tabs.addTab(self._wrap_scroll(self.advanced_form), "Advanced Mode")
        root.addWidget(self.tabs, 1)

        # action bar
        actions = QHBoxLayout()
        actions.addStretch(1)
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.clicked.connect(self._reset)
        self.btn_generate = QPushButton("Generate & Preview")
        self.btn_generate.setObjectName("Primary")
        self.btn_generate.clicked.connect(self._generate)
        actions.addWidget(self.btn_reset)
        actions.addWidget(self.btn_generate)
        root.addLayout(actions)

    def _wrap_scroll(self, widget):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        inner = QWidget()
        lay = QVBoxLayout(inner)
        lay.setContentsMargins(2, 8, 2, 8)
        lay.addWidget(widget)
        scroll.setWidget(inner)
        return scroll

    def _active_form(self):
        return self.quick_form if self.tabs.currentIndex() == 0 else self.advanced_form

    def _generate(self):
        form = self._active_form()
        items, err = form.get_items()
        if err:
            QMessageBox.warning(self, "Input Tidak Valid", err)
            return
        ok, msg = Validator.validate_transaction(items)
        if not ok:
            QMessageBox.warning(self, "Input Tidak Valid", msg)
            return

        # warn on any free (100% discount) item
        free = [i.name for i in items if i.discount_percent >= 100]
        if free:
            QMessageBox.information(
                self, "Perhatian",
                "Item berikut gratis (diskon 100%): " + ", ".join(free),
            )

        store = form.current_store()
        txn = Transaction(
            transaction_num=helpers.generate_transaction_num(),
            date=helpers.now_date(),
            time=helpers.now_time(),
            items=items,
            payment_method=form.get_payment_method(),
            tax_rate=form.get_tax_rate(),
        )
        persist = self.tabs.currentIndex() == 0  # quick-mode stores are real
        dialog = PreviewDialog(txn, store, persist_store=persist, parent=self)
        dialog.exec()

    def _reset(self):
        resp = QMessageBox.question(
            self, "Reset", "Kosongkan item pada form aktif?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if resp == QMessageBox.StandardButton.Yes:
            self._active_form().transaction_form.items_table.table.setRowCount(0)
