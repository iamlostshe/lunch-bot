"""Основной модуль бота."""

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

from lunch_bot.config import config
from lunch_bot.consts import START_MSG_TEXT, UNSUPPORTED_MSG_TEXT

# Инциализируем диспетчер
dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """Ответ на команду /start."""
    await message.answer(START_MSG_TEXT)


@dp.message()
async def echo_handler(message: Message) -> None:
    """Ответ на любое не проиндексированное ранее сообщение."""
    await message.answer(UNSUPPORTED_MSG_TEXT)


async def main() -> None:
    """Основная функция для запуска бота."""
    # Инициализируем бота
    bot = Bot(
        token=config.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    # Запускаем прослушивание
    await dp.start_polling(bot)
