from robot_tools.domain.robot_environment_model import Cell, Walls, FilledCells
from robot_tools.robot_environment_painter import draw_robot_environment, sign_image, merge_images
from robot_tools.robot_task_tester import RobotTaskTester, RobotTaskTest


task_testers = {
    'Квадрат': dict(code_file='Квадрат_1.kum', tester=RobotTaskTester(), environment_file='Квадрат.fil'),
    'Спуск': dict(code_file='Спуск_1.kum', tester=RobotTaskTester(), environment_file='Лесенка_1.fil'),
    'Подъём': dict(code_file='Подъём_1.kum', tester=RobotTaskTester(), environment_file='Лесенка_2.fil'),
}

task_testers['Квадрат']['tester'].add_test(RobotTaskTest(
    name='Квадрат',
    start_robot_position=Cell(0, 3),
    start_walls=Walls(
        [(x, 0, x, -1) for x in range(7)] +
        [(x, 6, x, 7) for x in range(7)] +
        [(0, y, -1, y) for y in range(7)] +
        [(6, y, 7, y) for y in range(7)]
    ),
    start_filled_cells=FilledCells([]),
    exp_filled_cells=FilledCells(
        sum([[(0, k), (k, 0), (6, k), (k, 6)] for k in range(1, 6)], [])
    )
))

task_testers['Спуск']['tester'].add_test(RobotTaskTest(
    name='Спуск',
    start_robot_position=Cell(1, 1),
    start_walls=Walls(
        [(x, 0, x, -1) for x in range(7)] +
        [(x, 6, x, 7) for x in range(7)] +
        [(0, y, -1, y) for y in range(7)] +
        [(6, y, 7, y) for y in range(7)] +
        [(k, k, k, k+1) for k in range(1, 6)] +
        [(k, k, k-1, k) for k in range(2, 6)]
    ),
    start_filled_cells=FilledCells([]),
    exp_filled_cells=FilledCells(
        [(k, k) for k in range(1, 6)]
    )
))

task_testers['Подъём']['tester'].add_test(RobotTaskTest(
    name='Подъём',
    start_robot_position=Cell(1, 5),
    start_walls=Walls(
        [(x, 0, x, -1) for x in range(10)] +
        [(x, 6, x, 7) for x in range(10)] +
        [(0, y, -1, y) for y in range(7)] +
        [(9, y, 10, y) for y in range(7)] +
        sum([[(1 + 2 * k, 5 - k, 1 + 2 * k, 6 - k), (2 + 2 * k, 5 - k, 2 + 2 * k, 6 - k)] for k in range(4)], []) +
        [(2 + 2 * k, 5 - k, 3 + 2 * k, 5 - k) for k in range(3)]
    ),
    start_filled_cells=FilledCells([]),
    exp_filled_cells=FilledCells(
        sum([[(1+2*k, 5-k), (2+2*k, 5-k)] for k in range(4)], [])
    )
))


if __name__ == '__main__':
    images = []
    for key in task_testers:
        rp = task_testers[key]['tester'].tests[0].start_robot_position
        walls = task_testers[key]['tester'].tests[0].start_walls
        fc = task_testers[key]['tester'].tests[0].exp_filled_cells
        image = draw_robot_environment(rp, walls, fc, False)
        images.append(sign_image(image, key))
    merge_images(images).show()
