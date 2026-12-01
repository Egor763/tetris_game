import pygame

import settings
from blocks import Blocks


class Cube:
    def __init__(self, screen):
        self.blocks = Blocks(screen)

    def move_cube(self):
        # изменение координат блока
        if (
            settings.CURRENT_BLOCK["coord"][1]
            < settings.Y_END_AREA - settings.H_CELL * 2
        ):
            settings.CURRENT_BLOCK["coord"][1] += settings.H_CELL
            print(settings.CURRENT_BLOCK["coord"][1])

    def draw_squares(self):
        # отрисовка блока
        if settings.GAME_ACTIVE:
            self.blocks.draw_figurs()
