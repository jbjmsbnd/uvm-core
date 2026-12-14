"""Тесты этапа 5: векторы и SHL."""

from src.interpreter import Interpreter
from src.memory import Memory

A_ADDR = 400
B_ADDR = 600
C_ADDR = 800
N = 10
PROGRAM_START = 128


def run_vec(a, b):
    """Выполнить vec.bin над парой векторов."""
    with open("vec.bin", "rb") as f:
        blob = f.read()
    m = Memory()
    for i in range(N):
        m.write_word(A_ADDR + 2 * i, a[i])
        m.write_word(B_ADDR + 2 * i, b[i])
    it = Interpreter(m)
    it.load_program(blob, PROGRAM_START)
    it.run()
    return [m.read_word(C_ADDR + 2 * i) for i in range(N)]


def test_case1():
    """Первый пример: сдвиг на 1."""
    a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    b = [1] * 10
    assert run_vec(a, b) == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]


def test_case2():
    """Второй пример: разные сдвиги, переполнение 16 бит."""
    a = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
    b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert run_vec(a, b) == [2, 8, 32, 128, 512, 2048, 8192, 32768,
                             0, 0]


def test_case3():
    """Третий пример: сдвиг на 0."""
    a = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
    b = [0] * 10
    assert run_vec(a, b) == a
