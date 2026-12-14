"""Тесты этапа 4: команда SHL."""

from src.assembler import assemble
from src.encoder import encode_program
from src.interpreter import Interpreter
from src.memory import Memory


def test_shl_program():
    """Программа shl.csv сдвигает 3 на 2 бита."""
    prog = assemble("examples/shl.csv")
    m = Memory(256)
    it = Interpreter(m)
    it.load_program(encode_program(prog))
    it.run()
    assert m.read_word(100) == 3
    assert m.read_word(34) == 12
