"""Основной модуль бота."""

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import ErrorEvent
from loguru import logger

from lunch_bot.config import config
from lunch_bot.handlers import routers
from lunch_bot.utils import check_dbs

# Инциализируем диспетчер
dp = Dispatcher()


@dp.errors()
async def catch_errors(event: ErrorEvent) -> None:
    """Простой обработчик для ошибок."""
    message = None

    logger.exception(event.exception)

    if event.update.callback_query:
        message = event.update.callback_query.message
    elif event.update.message:
        message = event.update.message

    if message:
        await message.answer(
            "К сожалению, произошла непредвиденная ошибка, вы можете обратиться за "
            "помощью к администратору бота: @iamlostshe\n\n"
            f"Информация об ошибке для отладки:\n\n{event.exception}",
        )


async def main() -> None:
    """Основная функция для запуска бота."""
    # Подключаем файл для сбора логов
    logger.add("lunch_bot.log")

    # Проверяем наличае бд
    check_dbs()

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
