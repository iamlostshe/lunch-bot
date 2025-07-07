"""Приветствие, ответ на команду /start."""

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from lunch_bot.consts import START_MSG_TEXT

router = Router(name=__name__)

@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """Ответ на команду /start."""
    await message.answer(START_MSG_TEXT)

