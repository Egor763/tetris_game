import pygame
import random

import settings
from blocks import Blocks
from cube import Cube


class MoveBlocks:
    def __init__(self, screen):
        self.blocks = Blocks(screen)
        self.cube = Cube(screen)

    # def change_coord(self, initial_coord):
    #     y = initial_coord + settings.H_CELL
    #     return y

    def add_figure(self):
        if len(settings.COORDS_BLOCKS) > 0:
            for coord in settings.COORDS_BLOCKS.values():
                for key, value in settings.FIGURS.items():
                    if key == str(coord[0]):
                        value.append(coord)
                        settings.COORDS_BLOCKS = {}

            settings.CURRENT_BLOCK["coord"][1] = settings.Y_START_AREA
            settings.CURRENT_BLOCK["num"] = settings.NUM_BLOCK
            settings.NUM_BLOCK = random.randrange(1, 8)
            print(settings.NUM_BLOCK)

    def move_down_block(self):
        self.blocks.draw_figurs()

        if (
            settings.CURRENT_BLOCK["coord"][1]
            + settings.H_CELL * settings.CURRENT_BLOCK["cells_block"][1]
            < settings.Y_START_AREA
        ):
            settings.CURRENT_BLOCK["coord"][1] = self.cube.move_cube(
                settings.CURRENT_BLOCK["coord"]
            )
            print("--- Отрабатывает если ---")

        elif (
            settings.CURRENT_BLOCK["coord"][1]
            + settings.H_CELL * settings.CURRENT_BLOCK["cells_block"][1]
            == settings.Y_END_AREA
        ):
            self.add_figure()
            print("--- Отбрабатывает иначе ---")
