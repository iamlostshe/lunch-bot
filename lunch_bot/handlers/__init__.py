"""Инициализация всех роутеров."""

from . import (
    favorite,
    lunch,
    menu,
    start,
    unsuppoted,
)

routers = (start.router, unsuppoted.router, menu.router, lunch.router, favorite.router)


__all__ = ("routers", )
