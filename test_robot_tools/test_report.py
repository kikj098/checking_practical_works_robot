# encoding: utf-8
import pytest

from robot_tools.domain.robot_environment_model import FilledCells
from robot_tools.robot_task_tester import Report


class TestReport:
    @pytest.mark.parametrize('test_results, report_string', [
        ([{'name': 'Квадрат', 'passed': True}],
         'Тестов пройдено/выполнено: 1/1\n1) Квадрат - тест пройден'),
        ([{'name': 'Змейка-1', 'passed': True},
          {'name': 'Змейка-2', 'passed': False, 'robot_offset': (2, 0)},
          {'name': 'Змейка-3', 'passed': True},
          {'name': 'Змейка-4', 'passed': False, 'errors': 'ОШИБКА ВЫПОЛНЕНИЯ: Робот разбился: слева стена!'}],
         'Тестов пройдено/выполнено: 2/4' +
         '\n1) Змейка-1 - тест пройден' +
         '\n2) Змейка-2 - тест провален\nСмещение робота: 2, 0' +
         '\n3) Змейка-3 - тест пройден' +
         '\n4) Змейка-4 - тест провален\nОШИБКА ВЫПОЛНЕНИЯ: Робот разбился: слева стена!'),
        ([{'name': 'Всё мимо', 'passed': False, 'robot_offset': (-1, -2),
           'extra_filled_cells': FilledCells([(2, 2), (3, 3)]),
           'missing_filled_cells': FilledCells([(0, 3), (0, 2)])}],
         'Тестов пройдено/выполнено: 0/1' +
         '\n1) Всё мимо - тест провален' +
         '\nСмещение робота: -1, -2' +
         '\nЛишние закр. клетки: (2, 2), (3, 3)' +
         '\nНедостающие закр. клетки: (0, 2), (0, 3)'),
    ])
    def test_report_string_view(self, test_results, report_string):
        report = Report()
        for result in test_results:
            report.add_test_result(**result)
        assert str(report) == report_string
