import csv
import os


def read_workplace_names(filename):
    """ Прочитать имена компьютеров для кабинета """
    with open(filename, 'r') as file:
        reader = csv.reader(file, delimiter=';')
        return sum(reader, [])


def read_practical_work_parameters(filename):
    """ Прочитать парметры для практической работы """
    with open(filename, 'r', encoding='utf-8') as file:
        variants = [x for x in csv.DictReader(file, delimiter=';')]
        for i in range(len(variants)):
            variants[i]['files'] = variants[i]['files'].split(',')
        return variants


def search_solution_dirs(litera, variants, workplaces_names=None):
    """ Найти папки практических работ """
    student_solution_paths = []
    for work_param in variants:
        # Подготовка к поиску
        if workplaces_names is not None:
            starts = []
            for pc_name in workplaces_names:
                path = os.path.join('\\\\' + pc_name, work_param['start_path'].format(litera).replace('/', '\\'))
                if os.path.exists(path):
                    starts.append(path)
        else:
            starts = [os.path.join('d:', 'Файлы учеников', '2023-12-22', f'9{litera}')]

        solution_dir_path = work_param['end_path'].replace('/', '\\')

        # Найти каталоги решений
        starts_active = [path for path in starts if os.path.exists(path)]
        for group_dir_path in starts_active:
            students_dirs = os.listdir(group_dir_path)
            for student_dir_name in students_dirs:
                student_solution_dir_path = os.path.join(group_dir_path, student_dir_name, solution_dir_path)
                if os.path.exists(student_solution_dir_path):
                    student_solution_paths.append((student_dir_name, student_solution_dir_path))
    return student_solution_paths
