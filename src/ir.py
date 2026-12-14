"""Описание команд учебной виртуальной машины."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Command:
    """Одна команда УВМ в промежуточном представлении."""

    op: str
    fields: dict[str, int]


# Мнемоники и поля, которые они используют.
OPS = {
    "LOAD": ("a", "b"),
    "READ": ("a", "b", "c"),
    "WRITE": ("a", "b", "c"),
    "SHL": ("a", "b", "c", "d"),
}
