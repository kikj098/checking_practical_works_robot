from math import sqrt
from copy import copy
from robot_tools.domain.errors import *


ROBOT_IS_BROKEN = 'Робот разбит и не может выполнять команды'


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


class Wall:
    """
    Стена - преграда для Робота, расположенная между клетками.
    Для задания стены требуются две соседние клетки.
    """
    def __init__(self, cell_1: Cell, cell_2: Cell):
        if cell_1.is_adjacent(cell_2):
            self.position = frozenset({cell_1, cell_2})
        else:
            raise ValueError(f'Клетки {cell_1} и {cell_2} не являются соседними')

    def __eq__(self, other):
        return self.position == other.position

    def __hash__(self):
        return hash(self.position)

    def __iter__(self):
        for cell in self.position:
            for c in cell:
                yield c


"""
walls: список кортежей с координатами стен (x1, y1, x2, y2)
"""


class Walls:
    def __init__(self, walls: list):
        self.value = set(Wall(Cell(x1, y1), Cell(x2, y2)) for x1, y1, x2, y2 in walls)

    def __eq__(self, other):
        return self.value == other.value

    def __iter__(self):
        for wall in self.value:
            yield wall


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


class RobotEnvironmentModel:
    """
    Класс моделирует обстановку исполнителя Робот и исполнение команд Робота в обстановке
    X - горизонтальная ось
    Y - вертикальная ось
    """
    def __init__(self, robot_position: Cell, walls: Walls, filled_cells: FilledCells):
        self.is_broken = False
        self.robot_position: Cell = robot_position
        self.walls: Walls = walls
        self.filled_cells: FilledCells = filled_cells

    def __eq__(self, other):
        return self.robot_position == other.robot_position \
               and self.walls == other.walls \
               and self.filled_cells == other.filled_cells

    def robot_up(self) -> Result:
        """
        Робот двигается на 1 клетку в ПОЛОЖИТЕЛЬНОМ направлении по оси Y
        Возвращает сообщение об ошибке, если Робот врезается в стену
        """
        # TODO: сделать декоратор
        if self.is_broken:
            raise Exception(ROBOT_IS_BROKEN)
        target_position = self.robot_position.above()
        if Wall(self.robot_position, target_position) in self.walls.value:
            self.is_broken = True
            return CrashedUpError()
        self.robot_position = target_position
        return Ok.code

    def robot_down(self) -> Result:
        """
        Робот двигается на 1 клетку в ОТРИЦАТЕЛЬНОМ направлении по оси Y
        Возвращает сообщение об ошибке, если Робот врезается в стену
        """
        # TODO: сделать декоратор
        if self.is_broken:
            raise Exception(ROBOT_IS_BROKEN)
        target_position = self.robot_position.below()
        if Wall(self.robot_position, target_position) in self.walls.value:
            self.is_broken = True
            return CrashedDownError()
        self.robot_position = target_position
        return Ok.code

    def robot_left(self) -> Result:
        """
        Робот двигается на 1 клетку в ОТРИЦАТЕЛЬНОМ направлении по оси X
        Возвращает сообщение об ошибке, если Робот врезается в стену
        """
        # TODO: сделать декоратор
        if self.is_broken:
            raise Exception(ROBOT_IS_BROKEN)
        target_position = self.robot_position.left()
        if Wall(self.robot_position, target_position) in self.walls.value:
            self.is_broken = True
            return CrashedLeftError()
        self.robot_position = target_position
        return Ok.code

    def robot_right(self) -> Result:
        """
        Робот двигается на 1 клетку в ПОЛОЖИТЕЛЬНОМ направлении по оси X
        Возвращает сообщение об ошибке, если Робот врезается в стену
        """
        # TODO: сделать декоратор
        if self.is_broken:
            raise Exception(ROBOT_IS_BROKEN)
        target_position = self.robot_position.right()
        if Wall(self.robot_position, target_position) in self.walls.value:
            self.is_broken = True
            return CrashedRightError()
        self.robot_position = target_position
        return Ok.code

    def robot_paint_over(self):
        """ Робот закрашивает клетку, в которой находится """
        # TODO: сделать декоратор
        if self.is_broken:
            raise Exception(ROBOT_IS_BROKEN)
        self.filled_cells.value.add(self.robot_position)

    def is_wall_up(self) -> bool:
        """ Возвращает True, если в клетке, в которой находится Робот, СВЕРХУ есть стена """
        return False

    def is_wall_down(self) -> bool:
        """ Возвращает True, если в клетке, в которой находится Робот, СНИЗУ есть стена """
        return False

    def is_wall_left(self) -> bool:
        """ Возвращает True, если в клетке, в которой находится Робот, СЛЕВА есть стена """
        return False

    def is_wall_right(self) -> bool:
        """ Возвращает True, если в клетке, в которой находится Робот, СПРАВА есть стена """
        return False

    def is_painted_over(self) -> bool:
        """ Возвращает True, если клетка, в которой находится Робот, закрашена """
        return False
