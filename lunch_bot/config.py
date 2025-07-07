"""Глобальные настройки бота."""

from pydantic_settings import BaseSettings


class Config(BaseSettings):
    """Глобальные настройки бота."""

    bot_token: str


config: Config = Config(_env_file=".env")
