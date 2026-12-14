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

    def move_block(self):
        # изменение координат блока
        num_fig = "7"
        position = "g"
        if settings.CURRENT_BLOCK["coord"][1] < settings.Y_END_AREA - settings.H_CELL:
            init_x = settings.CURRENT_BLOCK["coord"][0]
            init_y = settings.CURRENT_BLOCK["coord"][1]
            self.move_black_block(num_fig, position, init_x, init_y)
            settings.CURRENT_BLOCK["coord"][1] += settings.H_CELL
            # init_x = settings.CURRENT_BLOCK["coord"][0]
            # init_y = settings.CURRENT_BLOCK["coord"][1]
            self.draw_figurs(init_x, init_y, num_fig, position)

    def draw_figurs(self, init_x, init_y, num_fig, position):
        # отрисовка сохраненных квадратов
        list_keys = settings.STRUCT_BLOCKS[num_fig][position]

        for keys in list_keys:
            x = keys[0] + init_x
            y = keys[1] + init_y
            self.cube.draw_cube(num_fig, x, y)

    def move_black_block(self, num_fig, position, init_x, init_y):
        list_keys = settings.STRUCT_BLOCKS[num_fig][position]

        for keys in list_keys:
            x = keys[0] + init_x
            y = keys[1] + init_y
            pygame.draw.rect(
                self.screen,
                settings.BACKGROUND_COLOR,
                (
                    x,
                    y - settings.H_CELL,
                    settings.W_CELL,
                    settings.H_CELL,
                ),
            )
