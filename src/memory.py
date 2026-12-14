"""Модель памяти УВМ: плоский массив байт, 16-битные слова."""

MEMORY_SIZE = 65536
WORD_BYTES = 2
WORD_MASK = 0xFFFF


class Memory:
    """Память УВМ: байты, доступ к словам little-endian."""

    def __init__(self, size=MEMORY_SIZE):
        self.data = bytearray(size)

    def load_program(self, blob, start=0):
        """Загрузить байты программы по адресу start."""
        end = start + len(blob)
        if end > len(self.data):
            raise ValueError("program does not fit")
        self.data[start:end] = blob

    def read_byte(self, addr):
        """Прочитать байт по адресу."""
        return self.data[addr]

    def write_byte(self, addr, value):
        """Записать байт по адресу."""
        self.data[addr] = value & 0xFF

    def read_word(self, addr):
        """Прочитать 16-битное слово little-endian."""
        lo = self.data[addr]
        hi = self.data[addr + 1]
        return lo | (hi << 8)

    def write_word(self, addr, value):
        """Записать 16-битное слово little-endian."""
        value &= WORD_MASK
        self.data[addr] = value & 0xFF
        self.data[addr + 1] = (value >> 8) & 0xFF

    def dump(self, start, end):
        """Вернуть байты дампа в диапазоне [start, end)."""
        return self.data[start:end]
