"""Preview dialog: rendered nota + regenerate/lock + output actions."""
import os
from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QFileDialog, QMessageBox, QComboBox, QFrame,
)

from engine import printer_handler
from engine.template_engine import render_nota
from engine.template_registry import TemplateRegistry
from models.store import Store
from models.transaction import Transaction
from utils import storage


class PreviewDialog(QDialog):
    def __init__(self, transaction: Transaction, store: Store, persist_store: bool, parent=None):
        super().__init__(parent)
        self.txn = transaction
        self.store = store
        self.persist_store = persist_store  # quick-mode stores can be saved
        self.style = store.get_active_style()
        self.setWindowTitle("Preview Nota")
        self.resize(520, 720)
        self._build()
        self._rerender()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Preview Nota")
        title.setObjectName("Title")
        layout.addWidget(title)

        # style controls row
        ctrl = QHBoxLayout()
        ctrl.setSpacing(8)
        ctrl.addWidget(QLabel("Gaya:"))
        self.style_combo = QComboBox()
        for s in TemplateRegistry.all_styles():
            self.style_combo.addItem(f"{s.style_id:02d} · {s.name}", s.style_id)
        self.style_combo.setCurrentIndex(self.style.style_id - 1)
        self.style_combo.currentIndexChanged.connect(self._on_style_picked)
        ctrl.addWidget(self.style_combo, 1)

        self.btn_regen = QPushButton("🔄 Acak")
        self.btn_regen.clicked.connect(self._regenerate)
        self.btn_lock = QPushButton("🔓 Kunci")
        self.btn_lock.setCheckable(True)
        self.btn_lock.toggled.connect(self._toggle_lock)
        ctrl.addWidget(self.btn_regen)
        ctrl.addWidget(self.btn_lock)
        layout.addLayout(ctrl)

        # paper preview
        self.paper = QPlainTextEdit()
        self.paper.setObjectName("Paper")
        self.paper.setReadOnly(True)
        layout.addWidget(self.paper, 1)

        # style info pill
        self.info = QLabel("")
        self.info.setObjectName("Subtitle")
        layout.addWidget(self.info)

        # output actions
        actions = QHBoxLayout()
        actions.setSpacing(8)
        self.btn_print = QPushButton("Cetak")
        self.btn_print.clicked.connect(self._print)
        self.btn_txt = QPushButton("Simpan TXT")
        self.btn_txt.clicked.connect(self._save_txt)
        self.btn_copy = QPushButton("Salin")
        self.btn_copy.clicked.connect(self._copy)
        self.btn_close = QPushButton("Tutup")
        self.btn_close.clicked.connect(self.accept)
        actions.addWidget(self.btn_print)
        actions.addWidget(self.btn_txt)
        actions.addWidget(self.btn_copy)
        actions.addStretch(1)
        actions.addWidget(self.btn_close)
        layout.addLayout(actions)

    # ---- style management ----
    def _on_style_picked(self):
        sid = self.style_combo.currentData()
        self.style = TemplateRegistry.get_style(sid)
        self._rerender()

    def _regenerate(self):
        self.btn_lock.setChecked(False)
        self.style = TemplateRegistry.random_style(self.store.default_width_mm)
        self.style_combo.blockSignals(True)
        self.style_combo.setCurrentIndex(self.style.style_id - 1)
        self.style_combo.blockSignals(False)
        self._rerender()

    def _toggle_lock(self, locked):
        self.btn_lock.setText("🔒 Terkunci" if locked else "🔓 Kunci")
        self.store.set_style_lock(self.style.style_id, locked)
        if self.persist_store and self.store.id and self.store.id != "custom":
            storage.upsert_store(self.store.to_dict())
        self._update_info()

    def _update_info(self):
        lock = "🔒 Terkunci" if self.store.style_lock else "🔄 Acak"
        self.info.setText(f"{self.style.describe()}   |   {lock}")

    def _rerender(self):
        self.nota_text = render_nota(self.txn, self.store, self.style)
        self.paper.setPlainText(self.nota_text)
        self._update_info()

    # ---- outputs ----
    def _copy(self):
        QGuiApplication.clipboard().setText(self.nota_text)
        self._toast("Nota disalin ke clipboard!")

    def _save_txt(self):
        ts = datetime.now().strftime("%Y%m%d%H%M")
        default_name = f"nota_{self.txn.transaction_num}_{ts}.txt"
        path, _ = QFileDialog.getSaveFileName(self, "Simpan Nota", default_name, "Text (*.txt)")
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(self.nota_text)
            self._toast(f"Disimpan: {os.path.basename(path)}")
        except OSError as exc:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan: {exc}")

    def _print(self):
        try:
            printer_handler.print_via_escpos(self.nota_text)
            self._toast("Terkirim ke printer.")
        except printer_handler.PrinterError as exc:
            # offer fallback: save ESC/POS bytes to file
            resp = QMessageBox.question(
                self, "Printer Tidak Tersedia",
                f"{exc}\n\nSimpan data ESC/POS ke file sebagai gantinya?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if resp == QMessageBox.StandardButton.Yes:
                path, _ = QFileDialog.getSaveFileName(
                    self, "Simpan ESC/POS", f"nota_{self.txn.transaction_num}.bin",
                    "Binary (*.bin)",
                )
                if path:
                    printer_handler.save_escpos_to_file(self.nota_text, path)
                    self._toast("Data ESC/POS disimpan.")

    def _toast(self, message):
        box = QMessageBox(self)
        box.setWindowTitle("Info")
        box.setText(message)
        box.setStandardButtons(QMessageBox.StandardButton.Ok)
        box.exec()
