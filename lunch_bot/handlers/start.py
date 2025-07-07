"""Приветствие, ответ на команду /start."""


from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

from lunch_bot.consts import START_MSG_TEXT

router = Router(name=__name__)


@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """Ответ на команду /start."""
    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Меню",
                    callback_data="menu",
                ),
            ],
        ],
    )

    await message.answer(START_MSG_TEXT, reply_markup=markup)
