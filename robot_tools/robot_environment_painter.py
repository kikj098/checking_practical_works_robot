from PIL import Image, ImageDraw, ImageFont
from robot_tools.domain.robot_environment_model import RobotEnvironmentModel

# image = Image.new('RGB', (500, 500), (255, 255, 255))
# draw = ImageDraw.Draw(image)
#
# draw.line((100, 100, 400, 400), fill=(255, 0, 0), width=2)
# draw.rectangle((200, 200, 300, 300), fill=(0, 255, 0))
# draw.ellipse((150, 350, 250, 450), fill=(0, 0, 255))

# image.show()

# image = Image.new('RGBA', (500, 500), (0, 0, 0, 0))
# draw = ImageDraw.Draw(image)
#
# points = [(100, 100), (400, 100), (400, 400), (100, 400)]
# draw.polygon(points, fill=(255, 0, 0, 128))
#
# text = 'Привет, мир!'
# unicode_font = ImageFont.truetype("../fonts/DejaVuSansMono.ttf", 18)
# draw.text((200, 200), text, font=unicode_font, fill=(255, 255, 255))

# image.show()


def sign_image(img, text):
    draw = ImageDraw.Draw(img)
    draw.rectangle((100, 25, img.width - 100, 75), fill=(100, 100, 100))
    unicode_font = ImageFont.truetype("../fonts/DejaVuSansMono.ttf", 32)
    draw.text((110, 30), text, font=unicode_font, fill=(255, 255, 255))
    return img


def get_outer_walls(cols, rows):
    return [(x, -1, x, 0) for x in range(cols)] + \
           [(x, rows-1, x, rows) for x in range(cols)] + \
           [(-1, y, 0, y) for y in range(rows)] + \
           [(cols-1, y, cols, y) for y in range(rows)]


def get_field_size(rp, walls, fc):
    x, y = rp
    min_x = max_x = x
    min_y = max_y = y
    for x, y in fc:
        min_x = min(min_x, x)
        min_y = min(min_y, y)
        max_x = max(max_x, x)
        max_y = max(max_y, y)
    for x1, y1, x2, y2 in walls:
        min_x = min(min_x, x1, x2)
        min_y = min(min_y, y1, y2)
        max_x = max(max_x, x1, x2)
        max_y = max(max_y, y1, y2)
    return (max_x - min_x - 1, max_y - min_y - 1)


def draw_robot_environment(rp, walls, fc, robot_is_broken, fs=None):
    robot_position = rp # (3, 0)
    field_size = get_field_size(rp, walls, fc) if fs is None else fs # (10, 10)
    cell_size = 100
    line_thickness = 4
    wall_thickness = 10

    filled_cells = fc # [(1, 1), (3, 3), (1, 5)]

    image = Image.new('RGB', (cell_size * (field_size[0] + 2), cell_size * (field_size[1] + 2)), (255, 255, 255))
    draw = ImageDraw.Draw(image)

    # Закрасить клетки
    for x, y in filled_cells:
        xs = (x + 1) * cell_size
        ys = (y + 1) * cell_size
        xe = (x + 2) * cell_size
        ye = (y + 2) * cell_size
        draw.rectangle((xs, ys, xe, ye), fill=(200, 200, 200))

    # Нарисовать линии
    for k in range(1, field_size[0] + 2):
        x = k * cell_size - line_thickness // 2
        draw.line((x, 0, x, cell_size * (field_size[1] + 2)), fill=(0, 0, 0), width=line_thickness)

    for k in range(1, field_size[1] + 2):
        y = k * cell_size - line_thickness // 2
        draw.line((0, y, cell_size * (field_size[0] + 2), y), fill=(0, 0, 0), width=line_thickness)

    # Нарисовать стены
    half_wall = wall_thickness // 2
    for x1, y1, x2, y2 in walls:
        if x1 == x2:
            xs = (x1 + 1) * cell_size - half_wall
            xe = (x1 + 2) * cell_size + half_wall
            ys = ye = (max(y1, y2) + 1) * cell_size
        else:
            ys = (y1 + 1) * cell_size - half_wall
            ye = (y1 + 2) * cell_size + half_wall
            xs = xe = (max(x1, x2) + 1) * cell_size
        draw.line((xs, ys, xe, ye), fill=(255, 255, 0), width=wall_thickness)

    # Нарисовать Робота
    x, y = robot_position
    xs = (x + 1.25) * cell_size
    ys = (y + 1.25) * cell_size
    xe = (x + 1.75) * cell_size
    ye = (y + 1.75) * cell_size
    fill_color = (255, 100, 100) if robot_is_broken else (100, 100, 100)
    draw.ellipse((xs, ys, xe, ye), fill=fill_color, outline=(0, 0, 0), width=line_thickness)

    # image.show()
    return image


def get_image_for_env(environment: RobotEnvironmentModel):
    rp = environment.robot_position
    walls = environment.walls
    fc = environment.filled_cells
    return draw_robot_environment(rp, walls, fc, environment.is_broken)


def merge_images(images):
    width = sum([i.width for i in images])
    height = max([i.height for i in images])
    result_image = Image.new("RGB", (width, height))
    x = 0
    for i in images:
        result_image.paste(i, (x, 0))
        x += i.width
    return result_image


if __name__ == '__main__':
    fs = (7, 7)
    rp = (0, 3)
    walls = get_outer_walls(*fs)
    fc = sum([[(0, k), (k, 0), (6, k), (k, 6)] for k in range(1, 6)], [])
    draw_robot_environment(rp, walls, fc, False).save('Квадрат.png')

    fs = (7, 7)
    rp = (1, 1)
    walls = get_outer_walls(*fs) + [(k, k, k, k+1) for k in range(1, 6)] + [(k, k, k-1, k) for k in range(2, 6)]
    fc = [(k, k) for k in range(1, 6)]
    draw_robot_environment(rp, walls, fc, False).save('Лесенка 1.png')

    fs = (10, 7)
    rp = (1, 5)
    walls = get_outer_walls(*fs) + \
            sum([[(1+2*k, 5-k, 1+2*k, 6-k), (2+2*k, 5-k, 2+2*k, 6-k)] for k in range(4)], []) + \
            [(2+2*k, 5-k, 3+2*k, 5-k) for k in range(3)]
    fc = sum([[(1+2*k, 5-k), (2+2*k, 5-k)] for k in range(4)], [])
    draw_robot_environment(rp, walls, fc, False).save('Лесенка 2.png')
