"""Некторые утилиты для работы бота."""

import json
from pathlib import Path
from random import choice

LUNCH_BASE_FILENAME = "lunch.json"
USERS_BASE_FILENAME = "users.json"

lunch_base = Path(LUNCH_BASE_FILENAME)
users_base = Path(USERS_BASE_FILENAME)


def _product_to_msg(product: dict[str, str | int], full: bool | None = True) -> str:  # noqa: FBT001, FBT002
    """Рапаковываем словарь в удобное сообщение."""
    if full:
        return (
            f"ID блюда: {product['id']}\n"
            f"Время приготовления: {product['cooking_time']}\n"
            f"Сложность: {product['difficulty']}\n\n"
            f"<b>{product['title']}</b>\n\n"
            f"{product['description']}"
        )

    return f"<b>{product['title']}</b>"


def check_dbs() -> None:
    """Проверяет наличае бд и создаёт их по необходимости."""
    for db in (lunch_base, users_base):
        if not db.exists():
            with open(db, "w") as f:
                json.dump({}, f)


def get_products_buttons() -> dict[str, int]:
    """Возвращяет названия блюд для кнопок."""
    with lunch_base.open(encoding="utf-8") as f:
        return [(i["title"], i["id"]) for i in json.load(f)]


def get_product_by_id(id_: int, full: bool | None = True) -> str:  # noqa: FBT001, FBT002
    """Получить все характеристики блюда по его id."""
    with lunch_base.open(encoding="utf-8") as f:
        for i in json.load(f):
            if id_ == i["id"]:
                return _product_to_msg(i, full=full)
    return {}


def get_random_product() -> str:
    """Получить случайный продукт из бд."""
    with lunch_base.open(encoding="utf-8") as f:
        product = choice(json.load(f))  # noqa: S311
        return _product_to_msg(product), product["id"]


def add_favorite(id_: int, user_id: int) -> None:
    """Добавляет рецептик в избранное."""
    user_id = str(user_id)

    with users_base.open("r+", encoding="utf-8") as f:
        data = json.load(f)

        if not data.get(user_id):
            data[user_id] = {"favorite": []}

        data[user_id]["favorite"].append(id_)

        f.seek(0)
        f.truncate()
        json.dump(data, f, ensure_ascii=True, indent=4)


def get_favorite(user_id: int) -> str:
    """Получаем список избрранного конкретно взятого пользователя."""
    user_id = str(user_id)

    with users_base.open(encoding="utf-8") as f:
        data = json.load(f)

    if not data.get(user_id):
        return "Кажется, Ваш список избранного, пока, пуст("

    return "\n\n".join(
        [
            f"{n + 1}. {get_product_by_id(i, full=False)}"
            for n, i in enumerate(data[user_id]["favorite"])
        ],
    )


def get_random_food_emoji() -> str:
    """Получить случайное эмодзи еды."""
    return choice(  # noqa: S311
        "🥣🍲🍜🍥🍱🍣🍙🥟🍤🍚🥗🥒🥬🍅🥕🧄🧅🥔🌽🍞"
        "🥖🥯🥨🍳🍔🍟🍕🌮🌯🥙🍘🍚🍧🍨🍦🍰🍪🍩🍫🍬🍭",
    )
