"""Интерпретатор УВМ."""

from src.decoder import decode_command
from src.encoder import COMMAND_SIZE
from src.memory import Memory
from src.memory import WORD_MASK


class Interpreter:
    """Интерпретатор УВМ с объединённой памятью."""

    def __init__(self, memory):
        self.memory = memory
        self.pc = 0

    def load_program(self, blob, start=0):
        """Загрузить байты программы по адресу start."""
        self.memory.load_program(blob, start)
        self.pc = start

    def step(self):
        """Выполнить одну команду, вернуть False в конце."""
        blob = self.memory.data[self.pc:self.pc + COMMAND_SIZE]
        if len(blob) < COMMAND_SIZE:
            return False
        if all(b == 0 for b in blob):
            return False
        cmd = decode_command(blob)
        self.execute(cmd)
        self.pc += COMMAND_SIZE
        return True

    def run(self):
        """Выполнять команды до конца программы."""
        while self.step():
            pass

    def execute(self, cmd):
        """Выполнить одну команду."""
        op = cmd.op
        f = cmd.fields
        if op == "LOAD":
            self.memory.write_word(f["b"], f["c"])
        elif op == "READ":
            addr = self.memory.read_word(f["b"]) + f["d"]
            value = self.memory.read_word(addr)
            self.memory.write_word(f["c"], value)
        elif op == "WRITE":
            addr = self.memory.read_word(f["c"]) + f["d"]
            value = self.memory.read_word(f["b"])
            self.memory.write_word(addr, value)
        elif op == "SHL":
            addr = self.memory.read_word(f["b"]) + f["e"]
            left = self.memory.read_word(addr)
            shift = self.memory.read_word(f["c"]) & 15
            value = (left << shift) & WORD_MASK
            self.memory.write_word(f["d"], value)
        else:
            raise NotImplementedError(op)
