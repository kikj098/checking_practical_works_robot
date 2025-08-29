import pytest
from robot_tools.domain.errors import Ok
from robot_tools.domain.robot_environment_model import RobotEnvironmentModel, FilledCells, Cell, Walls
from robot_tools.domain.robot_interpreter import RobotInterpreter
from robot_tools.domain.robot_proven_program import ProvenProgram
from robot_tools.domain.robot_proven_program import Token as tk


class TestRobotInterpreter:
    @pytest.mark.parametrize('start_position, filled_cells, tokens, expected_position, expected_filled', [
        (Cell(0, 0), FilledCells([]),
         [],
         Cell(0, 0), FilledCells([])),
        (Cell(10, -10),  FilledCells([(2, 4), (4, 7)]),
         [tk.up, tk.left, tk.down, tk.paint_over, tk.right, tk.right],
         Cell(11, -10),  FilledCells([(2, 4), (4, 7), (9, -10)])),
    ])
    def test_run_without_walls(self, start_position, filled_cells, tokens, expected_position, expected_filled):
        environment = RobotEnvironmentModel(
            start_position, Walls([]), filled_cells
        )
        program = ProvenProgram(tokens)
        interpreter = RobotInterpreter(environment, program)
        result = interpreter.run()
        expected_environment = RobotEnvironmentModel(
            expected_position, Walls([]), expected_filled
        )
        assert result == Ok.code
        assert environment == expected_environment
