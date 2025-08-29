from robot_tools.domain.cells import Cell


# TODO: создать методы для создания массивов стен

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


class Walls: # TODO: Сделать фабричные методы - создать на основе list[tuple[int,int,int,int]], создать из Wall объектов
    def __init__(self, walls: list):
        """
        walls: список кортежей с координатами стен (x1, y1, x2, y2)
        """
        self.value = set(Wall(Cell(x1, y1), Cell(x2, y2)) for x1, y1, x2, y2 in walls)

    def __add__(self, other):
        self.value = self.value | other.value
        return self

    def __eq__(self, other):
        return self.value == other.value

    def __iter__(self):
        for wall in self.value:
            yield wall
