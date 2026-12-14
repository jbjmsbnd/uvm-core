"""Ассемблер: CSV -> промежуточное представление."""

import csv
from src.ir import Command, OPS

HEADER = ("op", "a", "b", "c", "d", "e")


def read_csv(path):
    """Прочитать CSV-файл и вернуть список строк."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != HEADER:
            raise ValueError("bad CSV header")
        return list(reader)


def parse_command(row):
    """Преобразовать строку CSV в Command."""
    op = row["op"].strip().upper()
    if op not in OPS:
        raise ValueError(f"unknown op: {op}")
    fields = {}
    for name in OPS[op]:
        value = row.get(name, "").strip()
        if value == "":
            raise ValueError(f"missing field {name} for {op}")
        fields[name] = int(value)
    return Command(op=op, fields=fields)


def build_ir(rows):
    """Собрать промежуточное представление из строк CSV."""
    return [parse_command(row) for row in rows]


def format_ir(commands):
    """Вернуть текст IR в виде полей и значений."""
    lines = []
    for cmd in commands:
        parts = [f"op={cmd.op}"]
        for name, value in cmd.fields.items():
            parts.append(f"{name}={value}")
        lines.append(", ".join(parts))
    return "\n".join(lines)


def assemble(path):
    """Прочитать CSV и вернуть IR."""
    return build_ir(read_csv(path))
