"""Основной модуль бота."""

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from loguru import logger

from lunch_bot.config import config
from lunch_bot.handlers import routers

# Инциализируем диспетчер
dp = Dispatcher()

async def main() -> None:
    """Основная функция для запуска бота."""
    # Инициализируем бота
    bot = Bot(
        token=config.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    # Подключаем хендлеры
    for r in routers:
        logger.debug("Include router: {} ...", r.name)
        dp.include_router(r)

    # Запускаем прослушивание
    await dp.start_polling(bot)
