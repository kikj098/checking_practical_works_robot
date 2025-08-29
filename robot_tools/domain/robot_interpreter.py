from robot_tools.domain.robot_environment_model import RobotEnvironmentModel
from robot_tools.domain.robot_proven_program import ProvenProgram
from robot_tools.domain.errors import *
from robot_tools.domain.robot_proven_program import Token as tk


class RobotInterpreter:
    """
    Вход: последовательность токенов, обстановка Робота
    Выход: обстановка Робота, ошибки времени выполнения
    """
    def __init__(self, environment: RobotEnvironmentModel, program: ProvenProgram):
        self.environment = environment
        self.program = program

    def run(self) -> Result:
        result = Ok.code
        for token in self.program:
            if token == tk.up:
                result = self.environment.robot_up()
            elif token == tk.down:
                result = self.environment.robot_down()
            elif token == tk.left:
                result = self.environment.robot_left()
            elif token == tk.right:
                result = self.environment.robot_right()
            elif token == tk.paint_over:
                self.environment.robot_paint_over()
            else:
                raise ValueError(f'Неизвестный токен {token}')
            if result != Ok.code:
                break
        return result
