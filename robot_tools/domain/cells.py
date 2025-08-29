from copy import copy
from math import sqrt


class Cell:
    """ Координаты клетки в обстановке Робота """
    def __init__(self, x: int, y: int):
        if not (isinstance(x, int) and isinstance(x, int)):
            raise ValueError(f'Координаты клетки должны быть целыми числами')
        self.x = x
        self.y = y
        self.pointer = 'x'

    def is_adjacent(self, other):
        """ Возвращает True, если две клетки имеют общую сторону """
        return sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2) == 1

    def above(self):
        return Cell(self.x, self.y - 1)

    def below(self):
        return Cell(self.x, self.y + 1)

    def right(self):
        return Cell(self.x + 1, self.y)

    def left(self):
        return Cell(self.x - 1, self.y)

    def __repr__(self):
        return f'Cell({self.x}, {self.y})'

    def __str__(self):
        return f'(x: {self.x}; y: {self.y})'

    def __copy__(self):
        return Cell(self.x, self.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        if self.x == other.x:
            return self.y < other.y
        else:
            return self.x < other.x

    def __hash__(self):
        return hash((self.x, self.y))

    # def __next__(self):
    #     if self.pointer == 'end':
    #         raise StopIteration('Координаты клетки извлечены')
    #     if self.pointer == 'x':
    #         self.pointer = 'y'
    #         return self.x
    #     if self.pointer == 'y':
    #         self.pointer = 'end'
    #         return self.y

    def __iter__(self):
        for c in self.x, self.y:
            yield c


class FilledCells:
    def __init__(self, filled_cells):
        if isinstance(filled_cells, set) and all(isinstance(x, Cell) for x in filled_cells):
            self.value = filled_cells
        else:
            self.value = set(Cell(x, y) for x, y in filled_cells)

    def __eq__(self, other):
        return self.value == other.value

    def __copy__(self):
        new_object = FilledCells([])
        new_object.value = copy(self.value)
        return new_object

    def __sub__(self, other):
        return FilledCells(self.value - other.value)

    def __str__(self):
        result = ''
        is_first = True
        for cell in sorted(self.value):
            if not is_first:
                result += ', '
            is_first = False
            result += f'({cell.x}, {cell.y})'
        return result

    def __iter__(self):
        for fc in self.value:
            yield fc
