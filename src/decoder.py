"""Декодирование машинных байт в команды УВМ."""

from src.encoder import COMMAND_SIZE, FIELD_BITS, OP_CODES
from src.ir import Command

CODE_TO_OP = {code: op for op, code in OP_CODES.items()}

OP_BITS = 5


def decode_command(blob):
    """Декодировать 6 байт в Command."""
    if len(blob) != COMMAND_SIZE:
        raise ValueError("bad command size")
    value = int.from_bytes(blob, "little")
    code = value & ((1 << OP_BITS) - 1)
    if code not in CODE_TO_OP:
        raise ValueError(f"unknown op code: {code}")
    op = CODE_TO_OP[code]
    fields = {"a": code}
    shift = OP_BITS
    for name, width in FIELD_BITS[op]:
        mask = (1 << width) - 1
        fields[name] = (value >> shift) & mask
        shift += width
    return Command(op=op, fields=fields)


def decode_program(blob):
    """Декодировать поток байт в список команд."""
    if len(blob) % COMMAND_SIZE != 0:
        raise ValueError("program size is not multiple of command size")
    commands = []
    for i in range(0, len(blob), COMMAND_SIZE):
        commands.append(decode_command(blob[i:i + COMMAND_SIZE]))
    return commands
