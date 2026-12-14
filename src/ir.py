"""Описание команд учебной виртуальной машины."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Command:
    """Одна команда УВМ в промежуточном представлении."""

    op: str
    fields: dict[str, int]


# Мнемоники и поля, которые они используют (без поля a — кода).
OPS = {
    "LOAD": ("a", "b", "c"),
    "READ": ("a", "b", "c", "d"),
    "WRITE": ("a", "b", "c", "d"),
    "SHL": ("a", "b", "c", "d", "e"),
}
