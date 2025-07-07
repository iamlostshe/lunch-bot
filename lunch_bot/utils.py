"""Некторые утилиты для работы бота."""

import json
from pathlib import Path
from random import choice

LUNCH_BASE_FILENAME = "lunch.json"

lunch_base = Path(LUNCH_BASE_FILENAME)


def _product_to_msg(product: dict[str, str | int]) -> str:
    """Рапаковываем словарь в удобное сообщение."""
    return (
        f"ID блюда: {product['id']}\n"
        f"Время приготовления: {product['cooking_time']}\n"
        f"Сложность: {product['difficulty']}\n\n"
        f"<b>{product['title']}</b>\n\n"
        f"{product['description']}"
    )


def get_products_buttons() -> dict[str, int]:
    """Возвращяет названия блюд для кнопок."""
    with lunch_base.open(encoding="utf-8") as f:
        return [(i["title"], i["id"]) for i in json.load(f)]


def get_product_by_id(id_: int) -> str:
    """Получить все характеристики блюда по его id."""
    with lunch_base.open(encoding="utf-8") as f:
        for i in json.load(f):
            if id_ == i["id"]:
                return _product_to_msg(i)
    return {}


def get_random_product() -> str:
    """Получить случайный продукт из бд."""
    with lunch_base.open(encoding="utf-8") as f:
        return _product_to_msg(choice(json.load(f)))  # noqa: S311
