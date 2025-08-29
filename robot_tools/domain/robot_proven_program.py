from enum import Enum


class Token(Enum):
    up = '↑'
    down = '↓'
    left = '←'
    right = '→'
    paint_over = '▒'


class ProvenProgram:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pointer = -1

    def __iter__(self):
        return self

    def __next__(self) -> Token:
        self.pointer += 1
        if self.pointer == len(self.tokens):
            raise StopIteration('Программа Робота завершена')
        return self.tokens[self.pointer]

    def __str__(self):
        s = ''
        for t in self.tokens:
            s += t.value
        return s
