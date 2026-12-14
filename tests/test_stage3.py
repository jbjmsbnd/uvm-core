"""Тесты этапа 3: память, декодер, интерпретатор."""

import tempfile
import os
from src.assembler import assemble
from src.decoder import decode_program
from src.encoder import encode_program
from src.interpreter import Interpreter
from src.ir import Command
from src.memory import Memory


def test_memory_word_roundtrip():
    """Слово читается так же, как записано."""
    m = Memory(64)
    m.write_word(10, 0x1234)
    assert m.read_word(10) == 0x1234


def test_decode_roundtrip():
    """Кодирование и декодирование взаимно обратны."""
    commands = assemble("examples/spec.csv")
    decoded = decode_program(encode_program(commands))
    assert decoded == commands


def test_load_command():
    """LOAD пишет константу в регистр."""
    m = Memory(256)
    it = Interpreter(m)
    prog = [Command("LOAD", {"a": 21, "b": 100, "c": 738})]
    it.load_program(encode_program(prog))
    it.run()
    assert m.read_word(100) == 738


def test_copy_program():
    """Программа copy.csv копирует 3 слова."""
    prog = assemble("examples/copy.csv")
    m = Memory(256)
    it = Interpreter(m)
    it.load_program(encode_program(prog))
    it.run()
    assert m.read_word(100) == 11
    assert m.read_word(200) == 11
    assert m.read_word(202) == 22
    assert m.read_word(204) == 33
