# Nota Generator

Desktop app (Python + PyQt6) that generates realistic, randomized Indonesian
receipts (*nota*) for training retail, restaurant, and store staff. Output is
optimized for 58mm / 80mm thermal printers across **20 distinct template styles**.

## Features

- **Quick Mode** — pick a pre-configured store and just enter items.
- **Advanced Mode** — define a custom store (name, type, address, logo ASCII,
  tax rate, printer width) on the fly.
- **20 styles** in 3 families: Formal (01–07), Casual (08–14), Minimal (15–20),
  with random selection, manual pick, and a lock toggle (persisted per store).
- **Live calculation** of item subtotal, per-item discount, PPN tax, and grand total.
- **Three outputs**: ESC/POS thermal print, TXT export, clipboard copy.

## Requirements

- Python 3.10+
- PyQt6 (required)
- python-escpos + pyusb (optional — only for real thermal printing)

## Install & Run

```bash
cd nota_generator
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

> The app runs without `python-escpos`. If it is missing (or no printer is
> attached), the **Cetak** button offers to save the raw ESC/POS byte stream to
> a `.bin` file instead.

## Project Layout

```
nota_generator/
├── main.py                  # entry point
├── requirements.txt
├── data/stores.json         # pre-configured stores (auto-created if missing)
├── models/                  # Store, Transaction(Item), TemplateStyle
├── engine/                  # registry (20 styles), calculator, validator,
│                            #   template_engine (renderer), printer_handler
├── ui/                      # main_window, quick/advanced forms, items table,
│                            #   transaction form, preview dialog, styles (QSS)
└── utils/                   # config, helpers, storage (atomic JSON I/O)
```

## How it works

1. Enter items in the table — subtotal updates live.
2. Click **Generate & Preview**.
3. In the preview, pick a style, hit **🔄 Acak** to randomize, or **🔒 Kunci**
   to lock the current style for that store.
4. **Cetak** / **Simpan TXT** / **Salin** to output.

## Calculation

```
Item Total      = Qty × Price × (1 − Discount%/100)
Subtotal        = Σ Item Total
PPN             = Subtotal × TaxRate%
Grand Total     = Subtotal + PPN
```

## Notes

- Character widths: 58mm → 20 chars, 80mm → 32 chars.
- `stores.json` is written atomically (temp file + rename).
- Validation: qty 1–999, price Rp1.000–Rp10.000.000, discount 0–100%,
  1–15 items per transaction, tax 0–50%.
