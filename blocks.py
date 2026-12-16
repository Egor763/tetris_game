# import pygame

import settings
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

    def move_down_block(self, num_fig, position):
        list_cubs = settings.STRUCT_BLOCKS[num_fig][position]
        k_y_last_cube = list_cubs[len(list_cubs) - 1][1]
        y_figure = settings.CURRENT_BLOCK["coord"][1]
        y_end_cube = y_figure + k_y_last_cube

        # изменение координат блока
        if y_end_cube < settings.Y_END_AREA:
            # начальные координаты по x
            x = settings.CURRENT_BLOCK["coord"][0]
            # начальные координаты по y
            y = settings.CURRENT_BLOCK["coord"][1]
            print(y)
            # отрисовка черного блока
            self.draw_figurs(x, y, num_fig, position, self.is_black)
            # изменение координат
            y = settings.CURRENT_BLOCK["coord"][1] = y + settings.H_CELL
            # отрисовка цветного блока
            self.draw_figurs(x, y, num_fig, position)

    def move_aside_blocks(self, num_fig, position, side):
        # список кубиков
        list_cubs = settings.STRUCT_BLOCKS[num_fig][position]
        # коэффицент последнего кубика
        k_x_last_cube = list_cubs[len(list_cubs) - 1][0]
        # новые координаты фигуры по x
        x_figure = (
            settings.CURRENT_BLOCK["coord"][0] - settings.W_CELL
            if side == "left"
            else settings.CURRENT_BLOCK["coord"][0] + settings.W_CELL
        )
        # координаты последнего кубика
        x_end_cube = x_figure + k_x_last_cube

        # срабатывает если координаты больше или равны началу игровой области и также когда меньше конца игровой области
        if x_figure >= settings.X_START_AREA and x_end_cube < settings.X_END_AREA:
            # x присваевается значение начальных координат и у тоже
            x = settings.CURRENT_BLOCK["coord"][0]
            y = settings.CURRENT_BLOCK["coord"][1]

            # вызов функции отрисовки фигур (черной)
            self.draw_figurs(x, y, num_fig, position, self.is_black)
            # присваеваем значение координатам новых координат
            settings.CURRENT_BLOCK["coord"][0] = x_figure
            # вызов функции отрисовки фигур (цветной)
            self.draw_figurs(x_figure, y, num_fig, position)

    def throw_down_block(self, num_fig, position):
        x = settings.CURRENT_BLOCK["coord"][0]
        y = settings.CURRENT_BLOCK["coord"][1]
        list_cubs = settings.STRUCT_BLOCKS[num_fig][position]
        k_y_last_cube = list_cubs[len(list_cubs) - 1][1]
        y_end_cube = y + k_y_last_cube
        h_figure = y_end_cube - y + settings.H_CELL
        y_figure_down = settings.Y_END_AREA - h_figure

        settings.CURRENT_BLOCK["coord"][1] = settings.Y_START_AREA

        self.draw_figurs(x, y, num_fig, position, self.is_black)

        self.draw_figurs(x, y_figure_down, num_fig, position)

    def draw_figurs(self, x, y, num_fig, position, k_black=False):
        # отрисовка сохраненных квадратов
        list_keys = settings.STRUCT_BLOCKS[num_fig][position]

        # перебор координат в списке
        for keys in list_keys:
            # передвижение координат по x и по y
            x_cube = keys[0] + x
            y_cube = keys[1] + y
            # вызров функции отрисовки кубика
            self.cube.draw_cube(num_fig, x_cube, y_cube, k_black)
