from robot_tools.domain.robot_environment_model import Cell, Walls, FilledCells
from robot_tools.robot_environment_painter import draw_robot_environment, sign_image, merge_images
from robot_tools.robot_kumir_environment_read import read_envirinment_fil
from robot_tools.robot_task_tester import RobotTaskTester, RobotTaskTest


task_testers = {
    'Лабиринт-1': dict(code_file='Лабиринт_1.kum', tester=RobotTaskTester(), environment_file='Лабиринт_1.fil'),
    'Лабиринт-2': dict(code_file='Лабиринт_2.kum', tester=RobotTaskTester(), environment_file='Лабиринт_2.fil'),
}

fs1, rp1, walls1, fc1 = read_envirinment_fil('Лабиринт_1.fil', True)
fs2, rp2, walls2, fc2 = read_envirinment_fil('Лабиринт_2.fil', True)


task_testers['Лабиринт-1']['tester'].add_test(RobotTaskTest(
        name='Лабиринт-1',
        start_robot_position=Cell(*rp1),
        start_walls=Walls(walls1),
        start_filled_cells=FilledCells([]),
        exp_filled_cells=FilledCells(
            [(x, y) for x in range(2, 11) for y in range(2, 5)]
        )
))

task_testers['Лабиринт-2']['tester'].add_test(RobotTaskTest(
        name='Лабиринт-2',
        start_robot_position=Cell(*rp2),
        start_walls=Walls(walls2),
        start_filled_cells=FilledCells([]),
        exp_filled_cells=FilledCells(
            [(k, 2) for k in range(1, 18)] +
            sum([[(x, y), (x+5, y), (x+10, y), (x+15, y)] for x in range(1, 3) for y in range(3, 6)], [])
        )
))


# if __name__ == '__main__':
    # for t in tests:
    #     rp, walls, fc = t['start_robot_position'], t['start_walls'], t['exp_filled_cells']
    #     draw_robot_environment(rp, walls, fc, False).show()
