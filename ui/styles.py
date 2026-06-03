"""Centralized PyQt6 stylesheet (QSS) and palette constants."""

# Palette - warm neutral with a single indigo accent
COL_BG = "#f4f2ee"
COL_SURFACE = "#ffffff"
COL_BORDER = "#dcd7cf"
COL_TEXT = "#2b2926"
COL_MUTED = "#8a847a"
COL_ACCENT = "#4f46a8"
COL_ACCENT_HOVER = "#403894"
COL_DANGER = "#b3422f"
COL_PAPER = "#fbfaf7"

MONO_FONT = "Menlo, Consolas, 'DejaVu Sans Mono', monospace"

APP_QSS = f"""
QMainWindow, QDialog {{
    background: {COL_BG};
}}
QWidget {{
    color: {COL_TEXT};
    font-family: -apple-system, 'Segoe UI', Roboto, sans-serif;
    font-size: 14px;
}}
QLabel#Title {{
    font-size: 22px;
    font-weight: 700;
}}
QLabel#Subtitle {{
    color: {COL_MUTED};
    font-size: 13px;
}}
QLabel#SectionHeader {{
    font-size: 13px;
    font-weight: 700;
    color: {COL_MUTED};
    letter-spacing: 1px;
}}
QFrame#Card {{
    background: {COL_SURFACE};
    border: 1px solid {COL_BORDER};
    border-radius: 12px;
}}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QTextEdit, QPlainTextEdit {{
    background: {COL_SURFACE};
    border: 1px solid {COL_BORDER};
    border-radius: 8px;
    padding: 7px 9px;
    selection-background-color: {COL_ACCENT};
    selection-color: white;
}}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QTextEdit:focus {{
    border: 1px solid {COL_ACCENT};
}}
QComboBox::drop-down {{ border: none; width: 22px; }}
QPushButton {{
    background: {COL_SURFACE};
    border: 1px solid {COL_BORDER};
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
}}
QPushButton:hover {{ border-color: {COL_ACCENT}; }}
QPushButton#Primary {{
    background: {COL_ACCENT};
    color: white;
    border: none;
}}
QPushButton#Primary:hover {{ background: {COL_ACCENT_HOVER}; }}
QPushButton#Danger {{
    color: {COL_DANGER};
    border-color: {COL_DANGER};
}}
QPushButton#Danger:hover {{ background: #f7e9e6; }}
QTableWidget {{
    background: {COL_SURFACE};
    border: 1px solid {COL_BORDER};
    border-radius: 8px;
    gridline-color: {COL_BORDER};
}}
QHeaderView::section {{
    background: {COL_BG};
    border: none;
    border-bottom: 1px solid {COL_BORDER};
    padding: 8px;
    font-weight: 700;
    color: {COL_MUTED};
}}
QTableWidget::item {{ padding: 4px; }}
QRadioButton {{ spacing: 8px; padding: 4px; }}
QPlainTextEdit#Paper {{
    background: {COL_PAPER};
    font-family: {MONO_FONT};
    font-size: 13px;
    line-height: 1.4;
    border: 1px solid {COL_BORDER};
    border-radius: 4px;
    padding: 18px;
}}
QLabel#Pill {{
    background: #ece9ff;
    color: {COL_ACCENT};
    border-radius: 10px;
    padding: 4px 12px;
    font-weight: 600;
    font-size: 12px;
}}
QTabBar::tab {{
    background: transparent;
    padding: 9px 20px;
    border: none;
    color: {COL_MUTED};
    font-weight: 600;
}}
QTabBar::tab:selected {{
    color: {COL_ACCENT};
    border-bottom: 2px solid {COL_ACCENT};
}}
QToolButton {{ border: none; padding: 6px; }}
"""
