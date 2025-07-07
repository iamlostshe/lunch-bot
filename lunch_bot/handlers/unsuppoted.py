"""Ответ на любое не проиндексированное ранее сообщение."""

from aiogram import Router
from aiogram.types import Message

from lunch_bot.consts import UNSUPPORTED_MSG_TEXT

router = Router(name=__name__)

@router.message()
async def echo_handler(message: Message) -> None:
    """Ответ на любое не проиндексированное ранее сообщение."""
    await message.answer(UNSUPPORTED_MSG_TEXT)
