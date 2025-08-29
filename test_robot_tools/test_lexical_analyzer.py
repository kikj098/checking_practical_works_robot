from robot_tools.domain.symbols import Symbols as s
from robot_tools.domain.robot_lexical_analyzer import scanner


class TestLexicalAnalyzer:
    def test_correct_program_scan(self, robot_programs):
        code = robot_programs['empty']
        symbols = scanner(code)
        assert symbols == [s.use, s.robot, s.algoritm, s.start, s.end]
