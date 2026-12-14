"""Запуск тестовой задачи: SHL над двумя векторами длины 10."""

from src.interpreter import Interpreter
from src.memory import Memory

A_ADDR = 400
B_ADDR = 600
C_ADDR = 800
N = 10

CASES = [
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
     [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
    ([1, 2, 4, 8, 16, 32, 64, 128, 256, 512],
     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    ([5, 10, 15, 20, 25, 30, 35, 40, 45, 50],
     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
]


def run_case(a, b, blob):
    """Выполнить программу над парой векторов."""
    m = Memory()
    for i in range(N):
        m.write_word(A_ADDR + 2 * i, a[i])
        m.write_word(B_ADDR + 2 * i, b[i])
    it = Interpreter(m)
    it.load_program(blob, 128)
    it.run()
    return [m.read_word(C_ADDR + 2 * i) for i in range(N)]


def main():
    """Прогнать три примера и вывести результаты."""
    with open("vec.bin", "rb") as f:
        blob = f.read()
    for idx, (a, b) in enumerate(CASES, 1):
        c = run_case(a, b, blob)
        print(f"case {idx}: C = {c}")


if __name__ == "__main__":
    main()
