import os
from pprint import pprint
from datetime import datetime

from robot_pw_2023.pw_control_tools_draft import read_workplace_names, read_practical_work_parameters, \
    search_solution_dirs
from robot_tools.robot_environment_painter import draw_robot_environment, merge_images, sign_image
from robot_tools.robot_kumir_environment_read import read_envirinment_fil
from robot_tools.domain.robot_simple_analyzer import analyzer
from robot_tools.robot_task_tester import RobotTaskTester, RobotTaskTest


litera = 'В'
pw_number = 1
csv_filename_workplaces = f'workplaces.csv'
csv_filename_pw = f'pw_pascal_{pw_number}.csv'
report_filename = f'report-9{litera}-{pw_number}.htm'


# Прочитать парметры поиска
workplaces_names = read_workplace_names(csv_filename_workplaces)
variants = read_practical_work_parameters(csv_filename_pw)

solution_dirs = search_solution_dirs(
    litera,
    variants,
    workplaces_names
)

for name, path in solution_dirs:
    pprint(name)
    pprint(os.listdir(path))


# Протестировать решения
# tests_report = {}
#
# for name, path in sorted(solution_dirs, key=lambda x: x[0]):
#     if name not in tests_report:
#         tests_report[name] = {}
#     listdir = [filename.lower() for filename in os.listdir(path)]
#
#     for task_name in task_testers:
#         if task_testers[task_name]['code_file'].lower() in listdir:
#             if task_name not in tests_report[name]:
#                 tests_report[name][task_name] = {}
#             filepath = os.path.join(path, task_testers[task_name]['code_file'])
#             with open(filepath, 'r', encoding='utf-8') as file:
#                 try:
#                     program = analyzer(file.read())
#                     report = task_testers[task_name]['tester'].test(program)
#                     tests_report[name][task_name]['report'] = report
#                 except Exception as e:
#                     tests_report[name][task_name]['report'] = None
#                     print(name, e)
#             tests_report[name][task_name]['code_filepath'] = filepath
#             listdir.remove(task_testers[task_name]['code_file'].lower())
#
#         if task_testers[task_name]['environment_file'].lower() in listdir:
#             if task_name not in tests_report[name]:
#                 tests_report[name][task_name] = {}
#             filepath = os.path.join(path, task_testers[task_name]['environment_file'])
#             try:
#                 fs, rp, walls, fc = read_envirinment_fil(filepath)
#                 tests_report[name][task_name]['env_field_size'] = fs
#                 tests_report[name][task_name]['env_robot_pos'] = rp
#                 tests_report[name][task_name]['env_walls'] = walls
#                 tests_report[name][task_name]['env_filled_cells'] = fc
#                 tests_report[name][task_name]['environment_filepath'] = filepath
#             except Exception as e:
#                 print(name, e)
#             listdir.remove(task_testers[task_name]['environment_file'].lower())
#
#     if len(listdir) > 0:
#         tests_report[name]['other_files'] = listdir
#
#
# # pprint(tests_report)
#
#
# # Вывести найденные файлы
# # prev = ''
# report_file = open(report_filename, 'w', encoding='utf-8')
# img_dir = f'images\\9{litera}-{pw_number}-{datetime.today().strftime("%y-%m-%d-%H-%M-%S")}'
# os.mkdir(img_dir)
#
# # Голова
# report_file.write(f'''<!DOCTYPE html>
# <head>
#     <meta charset="utf-8">
#     <title>{img_dir}</title>
#     <style>
#         body {{
#             font-size: 16pt;
#         }}
#         h2 {{
#             margin-left: 40px;
#         }}
#         img {{
#             width: 400px;
#         }}
#         .container {{
#             display: flex;
#         }}
#         .student-box {{
#             border: 4px solid black;
#         }}
#         .file-name {{}}
#         .child {{
#            flex-basis: 30%;
#            padding: 10px;
#            margin: 10px;
#         }}
#     </style>
# </head>
# <body>
# ''')
#
#
# for std_num, std_name in enumerate(tests_report, start=1):
#     report_file.write(f'<h2>{std_num}. {std_name}</h2>\n')
#     report_file.write('<section class="student-box container">\n')
#
#     for task_name in tests_report[std_name]:
#         report_file.write(f'<section class="child">\n')
#         report_file.write(f'<h3>{task_name}</h3>\n')
#
#         if 'code_filepath' in tests_report[std_name][task_name]:
#             code_file_name = os.path.basename(tests_report[std_name][task_name]["code_filepath"])
#             report_file.write(f'<p class="file-name">{code_file_name}</p>\n')
#             report = tests_report[std_name][task_name]['report']
#             html_report = str(report).replace("\n", "<br/>")
#             report_file.write(f'<p>{html_report}</p>\n')
#
#             img_filename = f'{std_name}-{code_file_name}.png'
#             img_path = os.path.join(img_dir, img_filename)
#             images = []
#             if report is not None:
#                 for num, image in enumerate(report.get_images(), start=1):
#                     images.append(sign_image(image, f'Тест {num}'))
#                 merge_images(images).save(img_path)
#                 report_file.write(f'<img src="{img_path}"/>\n')
#
#         if 'environment_filepath' in tests_report[std_name][task_name]:
#             env_file_name = os.path.basename(tests_report[std_name][task_name]["environment_filepath"])
#             report_file.write(f'<p class="file-name">{env_file_name}</p>\n')
#             rp = tests_report[std_name][task_name]['env_robot_pos']
#             walls = tests_report[std_name][task_name]['env_walls']
#             fc = tests_report[std_name][task_name]['env_filled_cells']
#             try:
#                 image = draw_robot_environment(rp, walls, fc, False)
#                 img_filename = f'{std_name}-{env_file_name}.png'
#                 img_path = os.path.join(img_dir, img_filename)
#                 image.save(img_path)
#                 report_file.write(f'<img src="{img_path}">\n')
#             except Exception as e:
#                 print(std_name, e)
#
#         report_file.write('</section>\n')
#     report_file.write('</section>\n')
#
# report_file.write('</body>')
# report_file.close()
