"""Application configuration and constants."""
import os

# App Metadata
APP_NAME = "Nota Generator"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Training System"

# File Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
STORES_JSON = os.path.join(DATA_DIR, "stores.json")
CONFIG_DIR = os.path.expanduser("~/.nota_generator")

# UI Constants
WINDOW_WIDTH = 980
WINDOW_HEIGHT = 740
ITEM_TABLE_MIN_ROWS = 3
ITEM_TABLE_MAX_ROWS = 15

# Printer Constants
THERMAL_58MM_CHARS = 20
THERMAL_80MM_CHARS = 32
THERMAL_DEFAULT_WIDTH = 80

# Business Logic
DEFAULT_TAX_RATE = 10  # percent
TRANSACTION_NUM_FORMAT = "TRX-{date}-{seq:03d}"  # e.g., TRX-20250603-001
DATE_FORMAT = "%d %b %Y"
TIME_FORMAT = "%H:%M"

# Validation
MIN_STORE_NAME_LENGTH = 2
MAX_STORE_NAME_LENGTH = 100
MIN_ITEM_NAME_LENGTH = 1
MAX_ITEM_NAME_LENGTH = 50
MAX_ITEMS_PER_TRANSACTION = 15
MAX_TAX_RATE = 50
MAX_DISCOUNT_PERCENT = 100

# Currency
CURRENCY_CODE = "IDR"
CURRENCY_SYMBOL = "Rp"

# Store types offered in Advanced Mode
STORE_TYPES = [
    "restoran",
    "kafe",
    "toko_baju",
    "minimarket",
    "apotek",
    "toko_kelontong",
    "bakery",
    "lainnya",
]

# Payment methods
PAYMENT_METHODS = ["Cash", "Card", "E-Wallet", "QRIS", "Transfer"]
