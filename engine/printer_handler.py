"""Thermal printer (ESC/POS) output handler.

The python-escpos dependency is optional. If it is not installed, the handler
falls back to writing the raw ESC/POS byte stream to a file so the workflow can
still be exercised during training without real hardware.
"""
import os

ESC = b"\x1b"
GS = b"\x1d"
INIT = ESC + b"@"               # initialize printer
CUT = GS + b"V\x00"             # full cut
FEED = b"\n" * 4


class PrinterError(Exception):
    pass


def build_escpos_payload(nota_text: str) -> bytes:
    """Wrap nota text with minimal ESC/POS init + feed + cut commands."""
    body = nota_text.encode("utf-8", errors="replace")
    return INIT + body + FEED + CUT


def list_usb_printers() -> list:
    """Best-effort enumeration of USB printers via python-escpos/pyusb."""
    try:
        import usb.core  # type: ignore

        devices = usb.core.find(find_all=True)
        return [f"USB {hex(d.idVendor)}:{hex(d.idProduct)}" for d in devices]
    except Exception:
        return []


def print_via_escpos(nota_text: str, vendor_id=None, product_id=None) -> bool:
    """Send nota to a USB thermal printer using python-escpos.

    Raises PrinterError if the library or device is unavailable.
    """
    try:
        from escpos.printer import Usb  # type: ignore
    except ImportError as exc:
        raise PrinterError(
            "python-escpos belum terpasang. Jalankan: pip install python-escpos"
        ) from exc

    if vendor_id is None or product_id is None:
        raise PrinterError("Vendor ID dan Product ID printer harus ditentukan.")

    try:
        printer = Usb(vendor_id, product_id)
        printer._raw(build_escpos_payload(nota_text))
        printer.cut()
        return True
    except Exception as exc:  # device errors, permissions, etc.
        raise PrinterError(f"Gagal mencetak: {exc}") from exc


def save_escpos_to_file(nota_text: str, path: str) -> str:
    """Fallback: write the raw ESC/POS byte stream to a .bin file."""
    payload = build_escpos_payload(nota_text)
    with open(path, "wb") as fh:
        fh.write(payload)
    return os.path.abspath(path)
