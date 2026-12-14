"""CLI ассемблера."""

import argparse
from src.assembler import assemble, format_ir
from src.encoder import encode_program


def build_parser():
    """Создать парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(prog="uvm-asm")
    parser.add_argument("src", help="path to CSV program")
    parser.add_argument("dst", help="path to binary output")
    parser.add_argument("--test", action="store_true",
                        help="print intermediate and byte representation")
    return parser


def main(argv=None):
    """Точка входа CLI."""
    args = build_parser().parse_args(argv)
    commands = assemble(args.src)
    data = encode_program(commands)
    with open(args.dst, "wb") as f:
        f.write(data)
    if args.test:
        print(format_ir(commands))
        print(data.hex(" "))
    print(f"size: {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
