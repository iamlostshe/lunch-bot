"""Инициализация всех роутеров."""

from . import (
    menu,
    start,
    unsuppoted,
)

routers = (start.router, unsuppoted.router, menu.router)


__all__ = ("routers", )
