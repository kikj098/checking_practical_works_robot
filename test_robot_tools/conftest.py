import pytest
import os
import importlib.resources


def read_code(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()


@pytest.fixture
def robot_programs():
    tests_dir_path = importlib.resources.path('test_robot_tools', 'robot_programs_for_tests')
    print(tests_dir_path)
    files_with_program = [
        (name[:-4], os.path.join(tests_dir_path, name))
        for name in os.listdir(tests_dir_path)
        if os.path.isfile(os.path.join(tests_dir_path, name))
    ]
    return {name: read_code(path) for name, path in files_with_program}