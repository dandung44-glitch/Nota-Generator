"""Registry of all 20 template styles plus selection helpers."""
import random
from typing import List, Optional

from models.template import TemplateStyle


class TemplateRegistry:
    # style_id: (name, category, layout, border, alignment, spacing, width, pattern)
    STYLES = {
        # ---- FORMAL (01-07) ----
        1: TemplateStyle(1, "Corporate Simple", "formal", "compact", "simple", "left", "tight", 80, "="),
        2: TemplateStyle(2, "Corporate Centered", "formal", "normal", "simple", "center", "normal", 80, "="),
        3: TemplateStyle(3, "Professional ASCII", "formal", "normal", "ascii", "left", "normal", 80, "double"),
        4: TemplateStyle(4, "Elegant Centered ASCII", "formal", "spacious", "ascii", "center", "loose", 80, "double"),
        5: TemplateStyle(5, "Minimal Professional", "formal", "normal", "simple", "center", "normal", 80, "-"),
        6: TemplateStyle(6, "Double Border Professional", "formal", "normal", "decorative", "left", "normal", 80, "="),
        7: TemplateStyle(7, "Tab Format Professional", "formal", "normal", "simple", "left", "normal", 80, "|"),
        # ---- CASUAL (08-14) ----
        8: TemplateStyle(8, "Casual Friendly", "casual", "normal", "none", "left", "normal", 80, "-"),
        9: TemplateStyle(9, "Casual Centered Fun", "casual", "spacious", "decorative", "center", "loose", 80, "*"),
        10: TemplateStyle(10, "Compact Casual", "casual", "compact", "simple", "left", "tight", 80, "-"),
        11: TemplateStyle(11, "ASCII Casual", "casual", "normal", "ascii", "left", "normal", 80, "round"),
        12: TemplateStyle(12, "Right-Aligned Casual", "casual", "normal", "ascii", "right", "normal", 80, "double"),
        13: TemplateStyle(13, "Wave Border Casual", "casual", "spacious", "decorative", "center", "loose", 80, "~"),
        14: TemplateStyle(14, "Simple Dashes Casual", "casual", "compact", "decorative", "center", "tight", 80, "- "),
        # ---- MINIMAL (15-20) ----
        15: TemplateStyle(15, "Ultra Compact", "minimal", "compact", "simple", "left", "tight", 58, "="),
        16: TemplateStyle(16, "Minimal Modern", "minimal", "normal", "none", "center", "loose", 80, " "),
        17: TemplateStyle(17, "Minimal Left Dotted", "minimal", "compact", "simple", "left", "normal", 80, "."),
        18: TemplateStyle(18, "Minimal Centered Clean", "minimal", "spacious", "none", "center", "loose", 80, " "),
        19: TemplateStyle(19, "ASCII Box Minimal", "minimal", "compact", "ascii", "left", "tight", 80, "round"),
        20: TemplateStyle(20, "Decorative Minimal", "minimal", "compact", "decorative", "center", "tight", 58, "= "),
    }

    @classmethod
    def get_style(cls, style_id: int) -> Optional[TemplateStyle]:
        return cls.STYLES.get(style_id)

    @classmethod
    def all_styles(cls) -> List[TemplateStyle]:
        return list(cls.STYLES.values())

    @classmethod
    def random_style(cls, preferred_width: int = 80, seed=None) -> TemplateStyle:
        rng = random.Random(seed) if seed is not None else random
        candidates = [s for s in cls.STYLES.values() if s.width_mm == preferred_width]
        if not candidates:
            candidates = list(cls.STYLES.values())
        return rng.choice(candidates)

    @classmethod
    def random_style_by_category(cls, category: str) -> TemplateStyle:
        candidates = [s for s in cls.STYLES.values() if s.category == category]
        if not candidates:
            candidates = list(cls.STYLES.values())
        return random.choice(candidates)

    @classmethod
    def list_styles(cls, category: str = None, width: int = None) -> List[TemplateStyle]:
        styles = list(cls.STYLES.values())
        if category:
            styles = [s for s in styles if s.category == category]
        if width:
            styles = [s for s in styles if s.width_mm == width]
        return styles
