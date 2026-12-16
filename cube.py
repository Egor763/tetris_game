import pygame

import settings


class Cube:
    def __init__(self, screen):
        self.screen = screen

        self.border_width = 1

    def draw_cube(self, num_fig, x, y, k_black=False):
        # ? присваеваем значение цветам
        color_light = (
            settings.BACKGROUND_COLOR
            if k_black
            else settings.STRUCT_BLOCKS[num_fig]["color"]["color_light"]
        )

        color_dark = (
            settings.BACKGROUND_COLOR
            if k_black
            else settings.STRUCT_BLOCKS[num_fig]["color"]["color_dark"]
        )

        color = (
            settings.BACKGROUND_COLOR
            if k_black
            else settings.STRUCT_BLOCKS[num_fig]["color"]["color_init"]
        )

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
