"""Кодирование команд УВМ в машинные байты."""

from src.ir import Command

# Коды операций (поле a).
OP_CODES = {
    "LOAD": 21,
    "READ": 2,
    "WRITE": 16,
    "SHL": 24,
}

# Ширины полей в битах после общего поля a (5 бит).
FIELD_BITS = {
    "LOAD": (("b", 7), ("c", 12)),
    "READ": (("b", 7), ("c", 7), ("d", 16)),
    "WRITE": (("b", 7), ("c", 7), ("d", 16)),
    "SHL": (("b", 7), ("c", 7), ("d", 7), ("e", 16)),
}

COMMAND_SIZE = 6


def encode_command(cmd):
    """Упаковать одну команду в 6 байт (little-endian)."""
    value = OP_CODES[cmd.op]
    shift = 5
    for name, width in FIELD_BITS[cmd.op]:
        if name not in cmd.fields:
            raise ValueError(f"missing field {name} for {cmd.op}")
        value |= cmd.fields[name] << shift
        shift += width
    return value.to_bytes(COMMAND_SIZE, "little")


def encode_program(commands):
    """Упаковать список команд в байты."""
    out = bytearray()
    for cmd in commands:
        out.extend(encode_command(cmd))
    return bytes(out)
