"""Модуль для обработки операций с избранным."""

from aiogram import F, Router
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from lunch_bot.utils import add_favorite, get_favorite

router = Router(name=__name__)


@router.callback_query(F.data.contains("add_to_favorite_"))
async def add_to_favorite(message: CallbackQuery) -> None:
    """Добавление продукта в избранное по кнопке."""
    add_favorite(
        int(message.data.replace("add_to_favorite_", "")), message.message.from_user.id,
    )
    await message.message.answer("Блюдо успешно добавленно в избранное!")


@router.callback_query(F.data == "favorite")
async def get_my_favorite(message: CallbackQuery) -> None:
    """Получение избранного по кнопке."""
    text = get_favorite(message.message.from_user.id)

    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Назад",
                    callback_data="menu",
                ),
            ],
        ],
    )

    await message.message.answer(text, reply_markup=markup)
    await message.message.delete()
