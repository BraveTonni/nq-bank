from enum import Enum

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """База декларативных SQLAlchemy-моделей; существует только в infrastructure."""


def enum_values(enum_cls: type[Enum]) -> list[str]:
    return [member.value for member in enum_cls]
