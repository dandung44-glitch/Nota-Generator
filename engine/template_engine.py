"""Nota rendering engine: turns a Transaction + Store + TemplateStyle into text."""
from models.store import Store
from models.template import TemplateStyle
from models.transaction import Transaction, TransactionItem
from utils import helpers


# Border glyph sets keyed by pattern token
_ASCII_BORDERS = {
    "double": {"tl": "\u2554", "tr": "\u2557", "bl": "\u255a", "br": "\u255d", "h": "\u2550", "v": "\u2551"},
    "round": {"tl": "\u250c", "tr": "\u2510", "bl": "\u2514", "br": "\u2518", "h": "\u2500", "v": "\u2502"},
}


class TemplateEngine:
    def __init__(self, transaction: Transaction, store: Store, style: TemplateStyle):
        self.txn = transaction
        self.store = store
        self.style = style
        self.width = helpers.get_char_width(style.width_mm)

    # ---- alignment helpers ----
    def _align(self, text: str) -> str:
        a = self.style.alignment
        if a == "center":
            return helpers.center(text, self.width)
        if a == "right":
            return helpers.right(text, self.width)
        return text[: self.width]

    def _spacer(self):
        """Return blank lines based on spacing preference."""
        if self.style.spacing == "loose":
            return ["", ""]
        if self.style.spacing == "normal":
            return [""]
        return []  # tight

    # ---- divider / border lines ----
    def _divider(self) -> str:
        p = self.style.pattern
        if p == "double":
            return _ASCII_BORDERS["double"]["h"] * self.width
        if p == "round":
            return _ASCII_BORDERS["round"]["h"] * self.width
        if p in ("- ", "= ", "* ", "~"):
            unit = p if p.endswith(" ") else p + " "
            return (unit * self.width)[: self.width].rstrip()
        if p == " ":
            return ""
        return (p * self.width)[: self.width]

    def _border_line(self, kind: str) -> str:
        """kind = 'top' or 'bottom' for ascii box borders."""
        if self.style.border_style != "ascii":
            return self._divider()
        glyphs = _ASCII_BORDERS.get(self.style.pattern, _ASCII_BORDERS["round"])
        if kind == "top":
            return glyphs["tl"] + glyphs["h"] * (self.width - 2) + glyphs["tr"]
        return glyphs["bl"] + glyphs["h"] * (self.width - 2) + glyphs["br"]

    def _box(self, text: str) -> str:
        """Wrap a line inside ascii vertical borders if applicable."""
        if self.style.border_style != "ascii":
            return text
        glyphs = _ASCII_BORDERS.get(self.style.pattern, _ASCII_BORDERS["round"])
        inner = self.width - 2
        return f"{glyphs['v']}{text[:inner].ljust(inner)}{glyphs['v']}"

    def _cols(self, lt: str, rt: str) -> str:
        w = self.width - 2 if self.style.border_style == "ascii" else self.width
        line = helpers.two_columns(lt, rt, w)
        return self._box(line) if self.style.border_style == "ascii" else line

    def _line(self, text: str) -> str:
        if self.style.border_style == "ascii":
            return self._box(self._align_inner(text))
        return self._align(text)

    def _align_inner(self, text: str) -> str:
        inner = self.width - 2
        a = self.style.alignment
        if a == "center":
            return text[:inner].center(inner)
        if a == "right":
            return text[:inner].rjust(inner)
        return text[:inner].ljust(inner)

    # ---- sections ----
    def _header(self) -> list:
        lines = []
        if self.style.border_style in ("simple", "decorative"):
            lines.append(self._divider())
        elif self.style.border_style == "ascii":
            lines.append(self._border_line("top"))

        if self.store.logo_ascii:
            for raw in self.store.logo_ascii.splitlines():
                lines.append(self._line(raw))

        lines.append(self._line(self.store.name.upper()))
        if self.store.address:
            lines.append(self._line(self.store.address))
        if self.store.phone:
            lines.append(self._line(f"Telp: {self.store.phone}"))

        if self.style.border_style in ("simple", "decorative"):
            lines.append(self._divider())
        elif self.style.border_style == "ascii":
            lines.append(self._box(""))
        return lines

    def _meta(self) -> list:
        t = self.txn
        lines = [
            self._line(f"No: {t.transaction_num}"),
            self._line(f"Tgl: {t.date}  Jam: {t.time}"),
        ]
        return lines

    def _items(self) -> list:
        lines = [self._line("DETAIL PEMBELIAN:")]
        for item in self.txn.items:
            qty_price = f"{item.quantity}x {helpers.format_currency(item.unit_price, symbol=False)}"
            total_str = helpers.format_currency(item.total, symbol=False)
            if self.style.alignment == "center":
                lines.append(self._line(f"{item.name} ({qty_price})"))
                lines.append(self._line(total_str))
            else:
                lines.append(self._line(item.name))
                lines.append(self._cols(f"  {qty_price}", total_str))
            if item.discount_percent > 0:
                disc = "-" + helpers.format_currency(item.discount_amount, symbol=False)
                lines.append(self._cols(f"  Diskon ({item.discount_percent:g}%)", disc))
        return lines

    def _thin_divider(self) -> str:
        """A divider that fits inside an ascii box, or a plain divider otherwise."""
        if self.style.border_style == "ascii":
            inner = self.width - 2
            return self._box(("-" * inner))
        return self._divider()

    def _totals(self) -> list:
        t = self.txn
        lines = [self._thin_divider()]
        lines.append(self._cols("SUBTOTAL", helpers.format_currency(t.subtotal, symbol=False)))
        if t.tax_rate > 0:
            lines.append(
                self._cols(f"PPN ({t.tax_rate:g}%)", helpers.format_currency(t.tax_amount, symbol=False))
            )
        else:
            lines.append(self._line("Tanpa PPN"))
        lines.append(self._thin_divider())
        lines.append(self._cols("TOTAL", helpers.format_currency(t.grand_total)))
        lines.append(self._cols("Jumlah Item", str(t.item_count)))
        return lines

    def _payment(self) -> list:
        return [
            self._line(""),
            self._line(f"PEMBAYARAN: {self.txn.payment_method.upper()}"),
        ]

    def _footer(self) -> list:
        lines = []
        thanks = "Terima kasih atas kunjungan Anda!"
        if self.style.width_mm == 58:
            thanks = "Terima kasih!"
        if self.style.border_style in ("simple", "decorative"):
            lines.append(self._divider())
            lines.append(self._line(thanks))
            lines.append(self._divider())
        elif self.style.border_style == "ascii":
            lines.append(self._box(""))
            lines.append(self._box(self._align_inner(thanks)))
            lines.append(self._border_line("bottom"))
        else:
            lines.append(self._line(thanks))
        return lines

    def render(self) -> str:
        out = []
        out += self._header()
        out += self._spacer()
        out += self._meta()
        out += self._spacer()
        out += self._items()
        out += self._spacer()
        out += self._totals()
        out += self._payment()
        out += self._spacer()
        out += self._footer()
        # trailing feed for paper separation
        out += ["", ""]
        return "\n".join(out)


def render_nota(transaction: Transaction, store: Store, style: TemplateStyle) -> str:
    return TemplateEngine(transaction, store, style).render()
