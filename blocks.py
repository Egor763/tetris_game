import settings
from utils import lib
from screen import Screen
from cube import Cube


class Blocks:
    def __init__(self, screen):
        self.screen = screen

        self.screen_class = Screen(screen)
        self.cube = Cube(screen)

        self.red = (255, 0, 0)
        self.purple = (139, 0, 255)
        self.dark_blue = (0, 0, 255)
        self.yellow = (255, 255, 0)
        self.blue = (0, 191, 255)
        self.gray = (128, 128, 128)
        self.green = (0, 128, 0)
        self.is_black = True
        self.num_fig = "3"
        self.position = "r"

    # с помощью этой функции бросаю блок вниз
    def throw_down_block(self):
        # получаю координаты
        x = lib.get_current_coords()[0]
        y = lib.get_current_coords()[1]
        # вызываю функцию для получения координат фигуры внизу
        self.get_coord_figure_down()

        # роняю фигуру
        settings.CURRENT_BLOCK["coord"][1] = settings.Y_START_AREA - settings.H_CELL

        # отрсовываю черную фигуру
        self.draw_figurs(x, y, self.is_black)

        # отрисовываю цветную фигуру
        self.draw_figurs(x, self.y_figure_up)

    def move_down_block(self):
        self.get_coord_figure_down()

        # изменение координат блока
        if self.y_figure_down < settings.Y_END_AREA:
            # начальные координаты по x
            x = lib.get_current_coords()[0]
            y = lib.get_current_coords()[1]
            # отрисовка черного блока
            self.draw_figurs(x, y, self.is_black)
            # изменение координат
            y = settings.CURRENT_BLOCK["coord"][1] = y + settings.H_CELL
            # отрисовка цветного блока
            self.draw_figurs(x, y)

    # ? получение координат фигуры внизу по y
    # - self.num_fig - номер фигуры
    # - self.position - положение фигуры (вертикальная/горизонтальная)
    # - self.y_figure_down - возвращаем координаты по y фигуры внизу
    def get_coord_figure_down(self):
        y = lib.get_current_coords()[1]

        # h_figure (высота фигуры) используем для расчета координат
        h_figure = settings.STRUCT_BLOCKS[self.num_fig][self.position][4][1]
        self.y_figure_up = settings.Y_END_AREA - h_figure
        self.y_figure_down = y + h_figure

    def move_aside_blocks(self, side):
        # список кубиков
        pos = settings.CURRENT_BLOCK["position"]
        list_cubs = settings.STRUCT_BLOCKS[self.num_fig][pos]

        w_figure = list_cubs[4][0]

        y = lib.get_current_coords()[1]

        # новые координаты фигуры по x
        x_figure = (
            settings.CURRENT_BLOCK["coord"][0] - settings.W_CELL
            if side == "left"
            else settings.CURRENT_BLOCK["coord"][0] + settings.W_CELL
        )
        # координаты последнего кубика
        x_end_figure = x_figure + w_figure

        k_y_last_cube = list_cubs[len(list_cubs) - 2][1]
        y_end_cube = y + k_y_last_cube

        # срабатывает если координаты больше или равны началу игровой области и также когда меньше конца игровой области
        if (
            x_figure >= settings.X_START_AREA
            and x_end_figure <= settings.X_END_AREA
            and y_end_cube < settings.Y_END_AREA - settings.H_CELL
        ):
            # x присваевается значение начальных координат и у тоже
            x = lib.get_current_coords()[0]

            # вызов функции отрисовки фигур (черной)
            self.draw_figurs(x, y, self.is_black)
            # присваеваем значение координатам новых координат
            settings.CURRENT_BLOCK["coord"][0] = x_figure
            # вызов функции отрисовки фигур (цветной)
            self.draw_figurs(x_figure, y)

    # фнукция поворота фигуры
    def rotate_block(self):
        # получаю позицию блока
        pos = settings.CURRENT_BLOCK["position"]

        y = lib.get_current_coords()[1]

        list_cubs = settings.STRUCT_BLOCKS[self.num_fig][self.position]

        k_y_last_cube = list_cubs[len(list_cubs) - 1][1]

        y_figure = y + k_y_last_cube

        if y_figure < settings.Y_END_AREA - settings.H_CELL:
            self.draw_figurs(
                settings.CURRENT_BLOCK["coord"][0],
                settings.CURRENT_BLOCK["coord"][1],
                self.is_black,
            )
            # условия поворота блока
            if pos == "r":
                self.position = "b"

            elif pos == "b":
                if "l" not in settings.STRUCT_BLOCKS[self.num_fig]:
                    self.position = "r"

                else:
                    self.position = "l"

            elif pos == "l":
                self.position = "t"

            elif pos == "t":
                self.position = "r"

            settings.CURRENT_BLOCK["position"] = self.position

        # # присваиваю значение координат переменной которая меняется (новый ключ)
        self.draw_figurs(
            settings.CURRENT_BLOCK["coord"][0],
            settings.CURRENT_BLOCK["coord"][1],
        )

    def draw_figurs(self, x, y, k_black=False):
        # отрисовка сохраненных квадратов
        pos = settings.CURRENT_BLOCK["position"]

        list_keys = settings.STRUCT_BLOCKS[self.num_fig][pos]

        # перебор координат в списке
        for index, keys in enumerate(list_keys):
            if index == 4:
                return

            # передвижение координат по x и по y
            x_cube = keys[0] + x
            y_cube = keys[1] + y
            # вызов функции отрисовки кубика
            self.cube.draw_cube(self.num_fig, x_cube, y_cube, k_black)
