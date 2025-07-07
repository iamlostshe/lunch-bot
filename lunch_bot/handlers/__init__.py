"""Инициализация всех роутеров."""

from . import (
    start,
    unsuppoted,
)

routers = (start.router, unsuppoted.router)


__all__ = ("routers", )
