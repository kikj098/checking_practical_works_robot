from enum import Enum
from typing import Union


class Error:
    def __init__(self, message):
        self.message = message

    def __eq__(self, other):
        return isinstance(other, Error) and self.message == other.message

    def __str__(self):
        return self.message


class Ok(Enum):
    code = 0


Result = Union[Ok, Error]  # результат выполнения команды движения или работы программы


class RunError(Error):
    def __init__(self, direction):
        super().__init__(f'ОШИБКА ВЫПОЛНЕНИЯ: Робот разбился: {direction} стена!')


class CrashedUpError(RunError):
    def __init__(self):
        super().__init__('сверху')


class CrashedDownError(RunError):
    def __init__(self):
        super().__init__('снизу')


class CrashedLeftError(RunError):
    def __init__(self):
        super().__init__('слева')


class CrashedRightError(RunError):
    def __init__(self):
        super().__init__('справа')
