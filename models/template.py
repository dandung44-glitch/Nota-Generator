"""TemplateStyle data model."""
from dataclasses import dataclass


@dataclass
class TemplateStyle:
    style_id: int          # 1-20
    name: str              # human readable label
    category: str          # "formal" / "casual" / "minimal"
    layout_type: str       # "compact" / "normal" / "spacious"
    border_style: str      # "none" / "simple" / "ascii" / "decorative"
    alignment: str         # "left" / "center" / "right"
    spacing: str           # "tight" / "normal" / "loose"
    width_mm: int          # 58 / 80
    pattern: str = "="     # primary divider character / motif

    def describe(self) -> str:
        return (
            f"Style ID: {self.style_id:02d} | {self.name} | "
            f"Category: {self.category.title()} | Layout: {self.layout_type.title()} | "
            f"{self.width_mm}mm"
        )
