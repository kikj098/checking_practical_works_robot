import pytest
from copy import copy
from robot_tools.domain.robot_environment_model import RobotEnvironmentModel, Walls, Cell, FilledCells, ROBOT_IS_BROKEN
from robot_tools.domain.errors import *


class TestRobotModel:
    @pytest.mark.parametrize('command_name, difference_x, difference_y', [
        ('robot_up', 0, -1),
        ('robot_down', 0, 1),
        ('robot_right', 1, 0),
        ('robot_left', -1, 0),
    ])
    def test_robot_walks(self, command_name, difference_x, difference_y):
        robot_position = Cell(0, 0)
        walls = Walls([])
        filled_cells = FilledCells([])
        robot_environment = RobotEnvironmentModel(
            robot_position, walls, filled_cells
        )
        start_position = copy(robot_environment.robot_position)
        command = getattr(robot_environment, command_name)
        result = command()
        end_position = copy(robot_environment.robot_position)
        assert end_position.x - start_position.x == difference_x
        assert end_position.y - start_position.y == difference_y
        assert result == Ok.code

    @pytest.mark.parametrize('command_name, error', [
        ('robot_up', CrashedUpError()),
        ('robot_down', CrashedDownError()),
        ('robot_right', CrashedRightError()),
        ('robot_left', CrashedLeftError()),
    ])
    def test_crashes_against_wall(self, command_name, error):
        robot_position = Cell(0, 0)
        walls = Walls([(0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 0, -1), (0, 0, -1, 0)])
        filled_cells = FilledCells([])
        robot_environment = RobotEnvironmentModel(
            robot_position, walls, filled_cells
        )
        command = getattr(robot_environment, command_name)
        result = command()
        assert result == error

    def test_robot_paints_over_clear_cell(self):
        robot_position = Cell(0, 0)
        walls = Walls([])
        filled_cells = FilledCells([])
        robot_environment = RobotEnvironmentModel(
            robot_position, walls, filled_cells
        )
        start_filled_cells = copy(robot_environment.filled_cells)
        robot_environment.robot_paint_over()
        end_filled_cells = copy(robot_environment.filled_cells)
        robot_position = copy(robot_environment.robot_position)
        assert end_filled_cells.value - start_filled_cells.value == {robot_position}

    def test_robot_paints_over_shaded_cell(self):
        robot_position = Cell(0, 0)
        walls = Walls([])
        filled_cells = FilledCells([(0, 0)])
        robot_environment = RobotEnvironmentModel(
            robot_position, walls, filled_cells
        )
        start_filled_cells = copy(robot_environment.filled_cells)
        robot_environment.robot_paint_over()
        end_filled_cells = copy(robot_environment.filled_cells)
        assert end_filled_cells.value - start_filled_cells.value == set()

    @pytest.mark.parametrize('command_name, error', [
        ('robot_up', CrashedUpError()),
        ('robot_down', CrashedDownError()),
        ('robot_right', CrashedRightError()),
        ('robot_left', CrashedLeftError()),
    ])
    def test_robot_not_work_after_crush(self, command_name, error):
        with pytest.raises(Exception) as exception:
            robot_position = Cell(0, 0)
            walls = Walls([(0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 0, -1), (0, 0, -1, 0)])
            filled_cells = FilledCells([])
            robot_environment = RobotEnvironmentModel(
                robot_position, walls, filled_cells
            )
            command = getattr(robot_environment, command_name)
            result = command()
            command()
        exception_msg = exception.value.args[0]
        assert result == error
        assert exception_msg == ROBOT_IS_BROKEN
