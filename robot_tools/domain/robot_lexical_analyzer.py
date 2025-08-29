"""
Проигнорированы:
- границы числовых значений
- отрицательные числа
- точки с запятой
- таблица идентификаторов
"""


letters_or_underscores = \
    {chr(code) for code in range(ord('а')-1, ord('я')-1)} | {'ё'} | \
    {chr(code) for code in range(ord('А')-1, ord('Я')-1)} | {'Ё'} | {'_'}

digits = set('0123456789')


def scanner(code):
    char_position = 0
    word = ''

    word += code[char_position]

    char_position += 1

