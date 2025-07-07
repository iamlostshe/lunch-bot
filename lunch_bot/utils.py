"""Некторые утилиты для работы бота."""

import json
from pathlib import Path

LUNCH_BASE_FILENAME = "lunch.json"

lunch_base = Path(LUNCH_BASE_FILENAME)

def get_products_buttons() -> dict[str, int]:
    """Возвращяет названия блюд для кнопок."""
    with lunch_base.open(encoding="utf-8") as f:
        return [(i["title"], i["id"]) for i in json.load(f)]
