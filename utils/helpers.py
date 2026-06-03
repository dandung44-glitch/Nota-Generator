"""Utility helper functions: currency, text alignment, transaction numbering."""
from datetime import datetime
import random

from utils import config


def format_currency(amount: float, symbol: bool = True) -> str:
    """Format an amount as Rp currency with thousands separators."""
    formatted = f"{amount:,.0f}"
    if symbol:
        return f"{config.CURRENCY_SYMBOL} {formatted}"
    return formatted


def get_char_width(width_mm: int) -> int:
    """Map thermal printer width (mm) to a character column count."""
    if width_mm == 58:
        return config.THERMAL_58MM_CHARS
    if width_mm == 80:
        return config.THERMAL_80MM_CHARS
    return max(12, width_mm // 4)  # rough estimate for custom widths


def center(text: str, width: int) -> str:
    """Center text within a fixed character width."""
    text = text[:width]
    return text.center(width)


def right(text: str, width: int) -> str:
    """Right-align text within a fixed character width."""
    text = text[:width]
    return text.rjust(width)


def left(text: str, width: int) -> str:
    """Left-align (truncate) text within a fixed character width."""
    return text[:width].ljust(width)


def truncate(text: str, max_len: int) -> str:
    """Truncate text to max_len, adding an ellipsis if it overflows."""
    if len(text) <= max_len:
        return text
    if max_len <= 1:
        return text[:max_len]
    return text[: max_len - 1] + "."


def two_columns(left_text: str, right_text: str, width: int) -> str:
    """Place left_text at the start and right_text flush right within width."""
    space = width - len(right_text)
    if space < 1:
        space = 1
    return f"{left_text[:space].ljust(space)}{right_text}"


def generate_transaction_num(seq: int = None) -> str:
    """Build a transaction number like TRX-20250603-001."""
    now = datetime.now()
    if seq is None:
        seq = random.randint(1, 999)
    return config.TRANSACTION_NUM_FORMAT.format(date=now.strftime("%Y%m%d"), seq=seq)


def now_date() -> str:
    return datetime.now().strftime(config.DATE_FORMAT)


def now_time() -> str:
    return datetime.now().strftime(config.TIME_FORMAT)
