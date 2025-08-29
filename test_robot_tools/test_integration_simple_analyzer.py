import pytest
import importlib.resources
from robot_tools.domain.errors import Ok
from robot_tools.domain.robot_environment_model import RobotEnvironmentModel, Cell, FilledCells, Walls
from robot_tools.domain.robot_interpreter import RobotInterpreter
from robot_tools.domain.robot_simple_analyzer import analyzer


@pytest.mark.parametrize('code_path', [
    r'Квадрат_1.kum',
    r'Квадрат_2.kum'
])
def test_integration_simple_analyzer_run(code_path):
    expected_filled_cells = FilledCells(
        (x, y) for x, y in sum(
            [[(0, k), (k, 0), (6, k), (k, 6)] for k in range(1, 6)], []
        )
    )

    filled_cells = FilledCells([])
    robot_position = Cell(0, 3)
    walls = Walls(
        [(x, 0, x, -1) for x in range(7)] +
        [(x, 6, x, 7) for x in range(7)] +
        [(0, y, -1, y) for y in range(7)] +
        [(6, y, 7, y) for y in range(7)]
    )
    environment = RobotEnvironmentModel(robot_position, walls, filled_cells)

    code = importlib.resources.read_text('test_robot_tools', code_path, encoding='utf-8')
    program = analyzer(code)

    interpreter = RobotInterpreter(environment, program)
    result = interpreter.run()

    assert result == Ok.code
    assert environment.filled_cells == expected_filled_cells
