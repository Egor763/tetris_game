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

    def draw_cube(self, num_fig, x, y):
        # if square_color == "red":
        #     color = (255, 0, 0)
        #     color_light = (151, 151, 255)
        #     color_dark = (0, 0, 130)

        # elif square_color == "purple":
        #     color = (139, 0, 255)
        #     color_light = (255, 0, 255)
        #     color_dark = (95, 0, 95)

        # elif square_color == "dark_blue":
        #     color = (0, 0, 255)
        #     color_light = (255, 142, 142)
        #     color_dark = (119, 0, 0)

        # elif square_color == "yellow":
        #     color = (255, 255, 0)
        #     color_light = (255, 237, 157)
        #     color_dark = (110, 96, 32)

        # elif square_color == "blue":
        #     color = (53, 153, 252)
        #     color_light = (169, 212, 255)
        #     color_dark = (59, 86, 113)

        # elif square_color == "gray":
        #     color = (164, 171, 187)
        #     color_light = (255, 255, 255)
        #     color_dark = (132, 132, 132)

        color = settings.STRUCT_BLOCKS[num_fig]["color"]["color_init"]
        color_light = settings.STRUCT_BLOCKS[num_fig]["color"]["color_light"]
        color_dark = settings.STRUCT_BLOCKS[num_fig]["color"]["color_dark"]

        size_rect = 29

        pygame.draw.rect(
            self.screen, color, (x + 1, y + 1, settings.W_CELL - 2, settings.H_CELL - 2)
        )

        # низ
        pygame.draw.line(
            self.screen,
            color_dark,
            (x, y + size_rect),
            (x + size_rect, y + size_rect),
            self.border_width,
        )

        # левая
        pygame.draw.line(
            self.screen, color_light, (x, y), (x, y + size_rect), self.border_width
        )

        # правая
        pygame.draw.line(
            self.screen,
            color_dark,
            (x + size_rect, y),
            (x + size_rect, y + size_rect),
            self.border_width,
        )

        # верх
        pygame.draw.line(
            self.screen, color_light, (x, y), (x + size_rect, y), self.border_width
        )

    def draw_squares(self):
        # отрисовка блока
        if settings.GAME_ACTIVE:
            self.blocks.draw_figurs()
