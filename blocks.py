import pygame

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
        # изменение координат блока
        if settings.CURRENT_BLOCK["coord"][1] < settings.Y_END_AREA - settings.H_CELL:
            x = settings.CURRENT_BLOCK["coord"][0]
            y = settings.CURRENT_BLOCK["coord"][1]
            self.draw_figurs(x, y, num_fig, position, self.is_black)
            y = settings.CURRENT_BLOCK["coord"][1] = y + settings.H_CELL
            self.draw_figurs(x, y, num_fig, position)

    def move_aside_blocks(self, num_fig, position, side):
        list_cubs = settings.STRUCT_BLOCKS[num_fig][position]
        k_x_last_cube = list_cubs[len(list_cubs) - 1][0]
        x_figure = (
            settings.CURRENT_BLOCK["coord"][0] - settings.W_CELL
            if side == "left"
            else settings.CURRENT_BLOCK["coord"][0] + settings.W_CELL
        )
        x_end_cube = x_figure + k_x_last_cube

        if x_figure >= settings.X_START_AREA and x_end_cube < settings.X_END_AREA:
            x = settings.CURRENT_BLOCK["coord"][0]
            y = settings.CURRENT_BLOCK["coord"][1]

            self.draw_figurs(x, y, num_fig, position, self.is_black)
            settings.CURRENT_BLOCK["coord"][0] = x_figure
            self.draw_figurs(x_figure, y, num_fig, position)

    def draw_figurs(self, x, y, num_fig, position, k_black=False):
        # отрисовка сохраненных квадратов
        list_keys = settings.STRUCT_BLOCKS[num_fig][position]

        for keys in list_keys:
            x_cube = keys[0] + x
            y_cube = keys[1] + y
            self.cube.draw_cube(num_fig, x_cube, y_cube, k_black)
