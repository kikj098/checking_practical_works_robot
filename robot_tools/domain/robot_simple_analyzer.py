from robot_tools.domain.robot_proven_program import Token as tk
from robot_tools.domain.robot_proven_program import ProvenProgram


def token_matching(tokens, code_strings, cursor):
    while cursor < len(code_strings):
        word = code_strings[cursor].strip()
        if word == 'вверх':
            tokens.append(tk.up)
        elif word == 'вниз':
            tokens.append(tk.down)
        elif word == 'влево':
            tokens.append(tk.left)
        elif word == 'вправо':
            tokens.append(tk.right)
        elif word == 'закрасить':
            tokens.append(tk.paint_over)
        elif word[:2] == 'нц':
            loop_start, number, times = word.split()
            for i in range(int(number)):
                loop_end_line = token_matching(tokens, code_strings, cursor + 1)
            cursor = loop_end_line
        elif word == 'кц':
            return cursor
        else:
            pass
        cursor += 1
    else:
        return tokens


def analyzer(code) -> ProvenProgram:
    code_strings = code.split('\n')
    cursor = 0
    tokens = token_matching([], code_strings, cursor)
    return ProvenProgram(tokens)
