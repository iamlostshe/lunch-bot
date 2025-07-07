"""Инициализация всех роутеров."""

from . import (
    lunch,
    menu,
    start,
    unsuppoted,
)

routers = (start.router, unsuppoted.router, menu.router, lunch.router)


__all__ = ("routers", )
