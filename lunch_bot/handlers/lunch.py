"""Модуль для обработки операций с блюдами."""

from aiogram import F, Router
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from lunch_bot.utils import get_product_by_id, get_random_product

router = Router(name=__name__)


@router.callback_query(F.data.contains("lunch_id_"))
async def lunch_by_id(message: CallbackQuery) -> None:
    """Получение продукта через кнопку (по id)."""
    text = get_product_by_id(int(message.data.replace("lunch_id_", "")))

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


@router.callback_query(F.data == "random_lunch")
async def lunch_by_random(message: CallbackQuery) -> None:
    """Получение случайного продукта через кнопку."""
    text = get_random_product()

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
