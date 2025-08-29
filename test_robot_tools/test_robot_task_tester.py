# encoding: utf-8
import pytest
from robot_tools.domain.robot_environment_model import Cell, Walls, FilledCells
from robot_tools.robot_task_tester import RobotTaskTester, RobotTaskTest, TEST_WITHOUT_EXP_RES_MSG
from robot_tools.domain.robot_proven_program import Token as tk


parametrs_for_test_run_tests = [
    pytest.param(
        [],
        [RobotTaskTest(
            name='Бездействие (реальность)',
            exp_robot_position=Cell(0, 0),
            exp_filled_cells=FilledCells([])
        )],
        'Тестов пройдено/выполнено: 1/1\n1) Бездействие (реальность) - тест пройден',
        id='+ Без действий нет изменений'
    ),
    pytest.param(
        [],
        [RobotTaskTest(
            name='Бездействие (ожидания)',
            exp_robot_position=Cell(1, 1),
            exp_filled_cells=FilledCells([]),
        )],
        'Тестов пройдено/выполнено: 0/1\n' +
        '1) Бездействие (ожидания) - тест провален' +
        '\nСмещение робота: 1, 1',
        id='- Без действий нет изменений'
    ),
    pytest.param(
        [tk.down, tk.right, tk.down, tk.right],
        [RobotTaskTest(
            name='Бездействие (ожидания)',
            start_robot_position=Cell(0, 0),
            start_walls=Walls([(1, 1, 1, 2)]),
            exp_filled_cells=FilledCells([]),
        )],
        'Тестов пройдено/выполнено: 0/1\n' +
        '1) Бездействие (ожидания) - тест провален' +
        '\nОШИБКА ВЫПОЛНЕНИЯ: Робот разбился: снизу стена!',
        id='- Движение в стену разбивает Робота'
    ),
    pytest.param(
        [tk.down, tk.right],
        [
            RobotTaskTest(
                name='Около центра',
                start_robot_position=Cell(0, 0),
                exp_robot_position=Cell(1, 1)
            ),
            RobotTaskTest(
                name='Положительные координаты',
                start_robot_position=Cell(10, 10),
                exp_robot_position=Cell(11, 11)
            ),
            RobotTaskTest(
                name='Отрицательные координаты',
                start_robot_position=Cell(-10, -10),
                exp_robot_position=Cell(-9, -9)
            )
        ],
        'Тестов пройдено/выполнено: 3/3' +
        '\n1) Около центра - тест пройден' +
        '\n2) Положительные координаты - тест пройден' +
        '\n3) Отрицательные координаты - тест пройден',
        id='+ Движение меняет позицию робота'
    ),
    pytest.param(
        [tk.down, tk.right, tk.paint_over],
        [
            RobotTaskTest(
                name='Около центра',
                start_robot_position=Cell(0, 0),
                exp_robot_position=Cell(2, 2),
                exp_filled_cells=FilledCells([(10, 10), (-9, 0)])
            ),
            RobotTaskTest(
                name='Положительные координаты',
                start_robot_position=Cell(10, 10),
                exp_robot_position=Cell(21, 10),
                exp_filled_cells=FilledCells([(10, 10), (-9, 0)])
            ),
            RobotTaskTest(
                name='Отрицательные координаты',
                start_robot_position=Cell(-10, -10),
                exp_robot_position=Cell(9, 9),
                exp_filled_cells=FilledCells([(10, 10), (-9, 0)])
            )
        ],
        'Тестов пройдено/выполнено: 0/3' +
        '\n1) Около центра - тест провален' +
        '\nСмещение робота: 1, 1' +
        '\nЛишние закр. клетки: (1, 1)' +
        '\nНедостающие закр. клетки: (-9, 0), (10, 10)'
        '\n2) Положительные координаты - тест провален' +
        '\nСмещение робота: 10, -1' +
        '\nЛишние закр. клетки: (11, 11)' +
        '\nНедостающие закр. клетки: (-9, 0), (10, 10)'
        '\n3) Отрицательные координаты - тест провален' +
        '\nСмещение робота: 18, 18' +
        '\nЛишние закр. клетки: (-9, -9)' +
        '\nНедостающие закр. клетки: (-9, 0), (10, 10)',
        id='+ Движение меняет позицию робота'
    )
]


class TestRobotTaskTester:
    def test_create_test_without_expected_result(self):
        with pytest.raises(Exception) as exception:
            RobotTaskTest('Пустой тест')
        exception_msg = exception.value.args[0]
        assert exception_msg == TEST_WITHOUT_EXP_RES_MSG

    def test_add_test_to_tester(self):
        tester = RobotTaskTester()
        test = RobotTaskTest(
            name='Простой тест',
            exp_robot_position=Cell(0, 0),
            exp_filled_cells=FilledCells([]),
        )
        tester.add_test(test)
        assert len(tester.tests) == 1

    @pytest.mark.parametrize('program, tests, expected_report', parametrs_for_test_run_tests)
    def test_run_tests(self, program, tests, expected_report):
        tester = RobotTaskTester()
        for test in tests:
            tester.add_test(test)
        report = tester.test(program)
        assert str(report) == str(expected_report)
