"""Модуль для обработки операций с блюдами."""

from aiogram import F, Router
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from lunch_bot.utils import get_product_by_id, get_random_product

router = Router(name=__name__)

def get_markup(product_id: int) -> InlineKeyboardMarkup:
    """Создаём универсальный markup для клавиатур."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❤️ Добавить в избранное",
                    callback_data=f"add_to_favorite_{product_id}",
                ),
                InlineKeyboardButton(
                    text="Назад",
                    callback_data="menu",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🎲 Случайное блюдо",
                    callback_data="random_lunch",
                ),
            ],
        ],
    )


@router.callback_query(F.data.contains("lunch_id_"))
async def lunch_by_id(message: CallbackQuery) -> None:
    """Получение продукта через кнопку (по id)."""
    product_id = int(message.data.replace("lunch_id_", ""))

    await message.message.answer(
        get_product_by_id(product_id),
        reply_markup=get_markup(product_id),
    )
    await message.message.delete()


@router.callback_query(F.data == "random_lunch")
async def lunch_by_random(message: CallbackQuery) -> None:
    """Получение случайного продукта через кнопку."""
    text, product_id = get_random_product()

    await message.message.answer(text, reply_markup=get_markup(product_id))
    await message.message.delete()
