# uvm-core

Ассемблер и интерпретатор УВМ. Вариант 15.

## Общее описание

УВМ с объединённой памятью команд и данных.
Команды: LOAD, READ, WRITE, SHL.
Размер команды — 6 байт.

## Язык ассемблера

CSV с заголовком `op,a,b,c,d,e`.
Одна строка — одна команда. Пустые поля не используются.
Мнемоника нечувствительна к регистру.

## Поля команд

LOAD: op,a,b,c
READ: op,a,b,c,d
WRITE: op,a,b,c,d
SHL: op,a,b,c,d,e

## Функции и настройки

src/ir.py — Command, OPS
src/assembler.py — read_csv, parse_command, build_ir, format_ir, assemble
src/encoder.py — encode_command, encode_program
src/decoder.py — decode_command, decode_program
src/memory.py — Memory
src/interpreter.py — Interpreter (LOAD, READ, WRITE, SHL)
src/cli.py — сборка программы
src/runner.py — исполнение программы

Аргументы ассемблера (cli.py):
src — путь к CSV
dst — путь к бинарному файлу
--test — печать IR и байтов

Аргументы интерпретатора (runner.py):
bin — путь к бинарному файлу
dump — путь к CSV-дампу
--start N — начало диапазона (по умолчанию 0)
--end M — конец диапазона (по умолчанию 256)

## Команды

```cmd
python -m pytest
ruff check src tests --select E501
radon cc src tests -s -a
run.bat -m src.cli examples\spec.csv out.bin --test
run.bat -m src.runner copy.bin dump.csv --start 0 --end 20
run.bat -m examples.vec
