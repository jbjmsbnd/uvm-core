"""CLI интерпретатора УВМ."""

import argparse
import csv
from src.interpreter import Interpreter
from src.memory import Memory

DEFAULT_START = 0
DEFAULT_END = 256


def build_parser():
    """Создать парсер аргументов."""
    parser = argparse.ArgumentParser(prog="uvm-run")
    parser.add_argument("bin", help="path to binary program")
    parser.add_argument("dump", help="path to CSV dump")
    parser.add_argument("--start", type=int, default=DEFAULT_START)
    parser.add_argument("--end", type=int, default=DEFAULT_END)
    return parser


def write_dump(memory, path, start, end):
    """Сохранить дамп памяти в CSV и вернуть строки."""
    rows = []
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["address", "value"])
        for addr in range(start, end, 2):
            value = memory.read_word(addr)
            writer.writerow([addr, value])
            rows.append((addr, value))
    return rows


def main(argv=None):
    """Точка входа."""
    args = build_parser().parse_args(argv)
    with open(args.bin, "rb") as f:
        blob = f.read()
    memory = Memory()
    interp = Interpreter(memory)
    interp.load_program(blob)
    interp.run()
    rows = write_dump(memory, args.dump, args.start, args.end)
    for addr, value in rows:
        print(f"{addr}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
