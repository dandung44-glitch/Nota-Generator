"""Storage layer: atomic load/save of stores.json."""
import json
import os
import tempfile

from utils import config


DEFAULT_STORES = {
    "stores": [
        {
            "id": "store_001",
            "name": "Warung Makan Senen",
            "type": "restoran",
            "address": "Jl. Senen Raya No. 45, Jakarta Pusat 10140",
            "phone": "(021) 123-4567",
            "logo_ascii": "",
            "default_width_mm": 80,
            "default_tax_rate": 10,
            "style_seed": None,
            "style_lock": False,
            "last_style_id": None,
        },
        {
            "id": "store_002",
            "name": "Toko Baju Makmur",
            "type": "toko_baju",
            "address": "Jl. Jemari No. 12, Surabaya 60241",
            "phone": "(031) 456-7890",
            "logo_ascii": "",
            "default_width_mm": 80,
            "default_tax_rate": 10,
            "style_seed": None,
            "style_lock": False,
            "last_style_id": None,
        },
        {
            "id": "store_003",
            "name": "Kopi Senja",
            "type": "kafe",
            "address": "Jl. Diponegoro No. 8, Bandung 40115",
            "phone": "(022) 765-4321",
            "logo_ascii": "",
            "default_width_mm": 58,
            "default_tax_rate": 10,
            "style_seed": None,
            "style_lock": False,
            "last_style_id": None,
        },
        {
            "id": "store_004",
            "name": "Mini Mart 24",
            "type": "minimarket",
            "address": "Jl. Sudirman No. 100, Jakarta Selatan 12190",
            "phone": "",
            "logo_ascii": "",
            "default_width_mm": 80,
            "default_tax_rate": 11,
            "style_seed": None,
            "style_lock": False,
            "last_style_id": None,
        },
    ]
}


def _ensure_data_dir():
    os.makedirs(config.DATA_DIR, exist_ok=True)


def load_stores() -> list:
    """Load store dicts from stores.json, creating defaults if absent."""
    _ensure_data_dir()
    if not os.path.exists(config.STORES_JSON):
        save_stores(DEFAULT_STORES["stores"])
        return list(DEFAULT_STORES["stores"])
    try:
        with open(config.STORES_JSON, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data.get("stores", [])
    except (json.JSONDecodeError, OSError):
        # Corrupt file -> fall back to defaults without overwriting blindly
        return list(DEFAULT_STORES["stores"])


def save_stores(stores: list) -> None:
    """Atomically write the store list to stores.json."""
    _ensure_data_dir()
    payload = {"stores": stores}
    fd, tmp_path = tempfile.mkstemp(dir=config.DATA_DIR, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
        os.replace(tmp_path, config.STORES_JSON)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def upsert_store(store_dict: dict) -> None:
    """Insert or update a single store by id, then persist."""
    stores = load_stores()
    for idx, existing in enumerate(stores):
        if existing.get("id") == store_dict.get("id"):
            stores[idx] = store_dict
            break
    else:
        stores.append(store_dict)
    save_stores(stores)
