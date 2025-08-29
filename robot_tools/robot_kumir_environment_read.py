def read_envirinment_fil(filename, rectangle=True):
    field_size = None
    robot_position = None
    walls = []
    filled_cells = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            if line[0] == ';':
                pass
            elif field_size is None:
                cols, rows = map(int, line.split())
                field_size = (cols, rows)
                for x in range(cols):
                    walls.append((x, 0, x, -1))
                    walls.append((x, rows, x, rows-1))
                for y in range(rows):
                    walls.append((0, y, -1, y))
                    walls.append((cols, y, cols-1, y))
            elif robot_position is None:
                x, y = map(int, line.split())
                robot_position = (x, y)
            else:
                x, y, wall, filled = map(int, line.split()[:4])
                if wall & 1: # left
                    walls.append((x, y, x-1, y))
                if wall & 2: # right
                    walls.append((x, y, x+1, y))
                if wall & 4: # bottom
                    walls.append((x, y, x, y+1))
                if wall & 8: # top
                    walls.append((x, y, x, y-1))
                if filled:
                    filled_cells.append((x, y))
    return field_size, robot_position, walls, filled_cells


if __name__ == '__main__':
    fs, rp, w, fc = read_envirinment_fil('C:\тестовые обстановки\Проба 1.fil', True)
    x, y = fs
    print(f'Field Size: {x}, {y}')
    x, y = rp
    print(f'Robot position: {x}, {y}')
    for x in w:
        print(x)
    for x in fc:
        print(x)

