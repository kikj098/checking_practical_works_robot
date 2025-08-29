import pytest
from robot_tools.domain.robot_simple_analyzer import analyzer
from robot_tools.domain.robot_proven_program import Token as tk


@pytest.mark.parametrize('program_name, expected_program', [
    ('empty', []),
    ('linear_program_1', [tk.up, tk.down, tk.right, tk.left, tk.paint_over]),
    ('Спуск_1', [tk.paint_over, tk.right, tk.down] * 4 + [tk.paint_over])
])
def test_simple_analyzer(robot_programs, program_name, expected_program):
    code = robot_programs[program_name]
    program = analyzer(code)
    assert program.tokens == expected_program
