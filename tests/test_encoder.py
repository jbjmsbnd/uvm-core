"""Тесты кодирования команд этапа 2."""

from src.assembler import assemble
from src.encoder import encode_program


def test_spec_bytes():
    """Байты совпадают с тестами спецификации."""
    data = encode_program(assemble("examples/spec.csv"))
    expected = (
        "f5 2f 2e 00 00 00 "
        "e2 2b 2c 11 00 00 "
        "10 61 36 04 00 00 "
        "38 23 ca c6 03 00"
    )
    assert data.hex(" ") == expected


def test_command_size():
    """Каждая команда — 6 байт."""
    data = encode_program(assemble("examples/spec.csv"))
    assert len(data) == 24
