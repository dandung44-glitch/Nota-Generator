"""Store data model with style lock/randomization behaviour."""
from engine.template_registry import TemplateRegistry
from models.template import TemplateStyle


class Store:
    def __init__(self, store_dict: dict):
        self.id = store_dict.get("id", "")
        self.name = store_dict.get("name", "")
        self.type = store_dict.get("type", "lainnya")
        self.address = store_dict.get("address", "")
        self.phone = store_dict.get("phone", "")
        self.logo_ascii = store_dict.get("logo_ascii", "")
        self.default_width_mm = store_dict.get("default_width_mm", 80)
        self.default_tax_rate = store_dict.get("default_tax_rate", 10)
        self.style_seed = store_dict.get("style_seed", None)
        self.style_lock = store_dict.get("style_lock", False)
        self.last_style_id = store_dict.get("last_style_id", None)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "address": self.address,
            "phone": self.phone,
            "logo_ascii": self.logo_ascii,
            "default_width_mm": self.default_width_mm,
            "default_tax_rate": self.default_tax_rate,
            "style_seed": self.style_seed,
            "style_lock": self.style_lock,
            "last_style_id": self.last_style_id,
        }

    def get_active_style(self) -> TemplateStyle:
        """Return the locked style, or generate a new random one."""
        if self.style_lock and self.last_style_id:
            style = TemplateRegistry.get_style(self.last_style_id)
            if style:
                return style
        style = TemplateRegistry.random_style(self.default_width_mm, seed=self.style_seed)
        self.last_style_id = style.style_id
        return style

    def set_style_lock(self, style_id: int, lock: bool):
        self.last_style_id = style_id
        self.style_lock = lock
