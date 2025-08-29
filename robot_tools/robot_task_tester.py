# encoding: utf-8
from copy import copy

from robot_tools.domain.errors import Ok
from robot_tools.domain.robot_environment_model import RobotEnvironmentModel, Walls, Cell, FilledCells
from robot_tools.robot_environment_painter import get_image_for_env
from robot_tools.domain.robot_interpreter import RobotInterpreter

TEST_WITHOUT_EXP_RES_MSG = 'Тест без ожидаемого результата не может быть создан'


class Report:
    def __init__(self):
        self.test_results = []

    def __eq__(self, other):
        return True

    def __str__(self):
        tests_runned = len(self.test_results)
        tests_passed = len([x for x in self.test_results if x['passed']])
        text_report = f'Тестов пройдено/выполнено: {tests_passed}/{tests_runned}'
        for num, result in enumerate(self.test_results, start=1):
            if result['passed']:
                text_report += f'\n{num}) {result["name"]} - тест пройден'
            else:
                text_report += f'\n{num}) {result["name"]} - тест провален'
                if 'errors' in result:
                    text_report += f'\n{result["errors"]}'
                if 'robot_offset' in result:
                    x, y = result["robot_offset"]
                    text_report += f'\nСмещение робота: {x}, {y}'
                if 'extra_filled_cells' in result:
                    text_report += f'\nЛишние закр. клетки: {result["extra_filled_cells"]}'
                if 'missing_filled_cells' in result:
                    text_report += f'\nНедостающие закр. клетки: {result["missing_filled_cells"]}'
        return text_report

    def add_test_result(self, name, passed=False, errors=None, robot_offset=None,
                        extra_filled_cells=None, missing_filled_cells=None,
                        end_environment=None):
        result = {'name': name, 'passed': passed}
        if end_environment is not None:
            result['image'] = get_image_for_env(end_environment)
        # else: raise Exception('ну нахер!')
        if passed:
            self.test_results.append(result)
        else:
            if errors is not None:
                result['errors'] = errors
            if robot_offset is not None:
                result['robot_offset'] = robot_offset
            if extra_filled_cells is not None:
                result['extra_filled_cells'] = extra_filled_cells
            if missing_filled_cells is not None:
                result['missing_filled_cells'] = missing_filled_cells
            self.test_results.append(result)

    def get_images(self):
        images = [test_result['image'] for test_result in self.test_results if 'image' in test_result]
        return images


class RobotTaskTest:
    def __init__(self, name,
                 start_robot_position=None, start_walls=None, start_filled_cells=None,
                 exp_robot_position=None,exp_filled_cells=None
    ):
        if exp_robot_position is None and exp_filled_cells is None:
            raise Exception(TEST_WITHOUT_EXP_RES_MSG)

        self.name = name

        self.start_robot_position = \
            Cell(0, 0) if start_robot_position is None else start_robot_position
        self.start_walls = Walls([]) if start_walls is None else start_walls
        self.start_filled_cells = \
            FilledCells([]) if start_filled_cells is None else start_filled_cells

        self.exp_robot_position = exp_robot_position
        self.exp_filled_cells = exp_filled_cells

    def run(self, program, report: Report):
        environment = RobotEnvironmentModel(
            copy(self.start_robot_position),
            copy(self.start_walls),
            copy(self.start_filled_cells),
        )
        interpreter = RobotInterpreter(environment, program)
        result = interpreter.run()

        result_ok = result == Ok.code
        robot_position_coincided = True
        if self.exp_robot_position is not None:
            robot_position_coincided = environment.robot_position == self.exp_robot_position
        filled_cells_coincided = True
        if self.exp_filled_cells is not None:
            filled_cells_coincided = environment.filled_cells == self.exp_filled_cells

        if result_ok and robot_position_coincided and filled_cells_coincided:
            report.add_test_result(name=self.name, passed=True, end_environment=environment)
        else:
            data_for_report = dict(name=self.name, end_environment=environment)
            if not result_ok:
                data_for_report['errors'] = result
            if not robot_position_coincided:
                data_for_report['robot_offset'] = (
                        self.exp_robot_position.x - environment.robot_position.x,
                        self.exp_robot_position.y - environment.robot_position.y,
                )
            if not filled_cells_coincided:
                data_for_report['extra_filled_cells'] = environment.filled_cells - self.exp_filled_cells
                data_for_report['missing_filled_cells'] = self.exp_filled_cells - environment.filled_cells
            report.add_test_result(**data_for_report)


class RobotTaskTester:
    def __init__(self):
        self.tests = []

    def add_test(self, test: RobotTaskTest):
        self.tests.append(test)

    def test(self, program):
        report = Report()
        for test in self.tests:
            test.run(program, report)
        return report
