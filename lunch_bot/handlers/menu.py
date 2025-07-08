"""Модуль для отображения меню."""

import contextlib

from aiogram import F, Router
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from lunch_bot.utils import get_products_buttons, get_random_food_emoji

router = Router(name=__name__)


@router.callback_query(F.data == "menu")
async def command_start_handler(message: CallbackQuery) -> None:
    """Ответ на команду /start."""
    buttons = [
        [
            InlineKeyboardButton(
                text="❤️ Избранные блюда",
                callback_data="favorite",
            ),
        ],
    ]
    products = get_products_buttons()
    for n, i in enumerate(products[::2]):
        with contextlib.suppress(IndexError):
            buttons.append(
                [
                    InlineKeyboardButton(
                        text=f"{get_random_food_emoji()} {i[0]}",
                        callback_data=f"lunch_id_{i[1]}",
                    ),
                    InlineKeyboardButton(
                        text=f"{get_random_food_emoji()} {products[n + 1][0]}",
                        callback_data=f"lunch_id_{products[n + 1][1]}",
                    ),
                ],
            )

    buttons.append(
        [
            InlineKeyboardButton(
                text="🎲 Случайное блюдо",
                callback_data="random_lunch",
            ),
        ],
    )

    markup = InlineKeyboardMarkup(
        inline_keyboard=buttons,
    )

    await message.message.answer("Меню:", reply_markup=markup)
    await message.message.delete()
