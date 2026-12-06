import pygame

import settings
from screen import Screen


class Blocks:
    def __init__(self, screen, cube):
        self.screen = screen

        self.screen_class = Screen(screen)
        self.cube = cube

        self.red = (255, 0, 0)
        self.purple = (139, 0, 255)
        self.dark_blue = (0, 0, 255)
        self.yellow = (255, 255, 0)
        self.blue = (0, 191, 255)
        self.gray = (128, 128, 128)
        self.green = (0, 128, 0)

    def create_block(self, initial_position_block, coord, num_block):
        # функция создания блоков
        if num_block == 7:
            # self.block_7(initial_position_block, coord)
            # вызов функции всех блоков
            self.all_blocks(
                settings.CURRENT_BLOCK["num"], settings.STRUCT_BLOCKS["7"]["g"]
            )

    def all_blocks(self, num_fig, position):
        # функция всех блоков
        count = 1

        # если номер фигуры равен 7, фигура в горизонтальном состоянии то вызывается функция draw_cube
        if num_fig == 7:
            if position:
                if count == 1:
                    coords = settings.STRUCT_BLOCKS["7"]["g"][0]
                    color = settings.STRUCT_BLOCKS["7"]["color"]["color_init"]
                    self.cube.draw_cube(
                        num_fig,
                        settings.STRUCT_BLOCKS["7"]["g"][0][0],
                        settings.STRUCT_BLOCKS["7"]["g"][0][1],
                    )

                if count == 2:
                    coords = settings.STRUCT_BLOCKS["7"]["g"][1]
                    color = settings.STRUCT_BLOCKS["7"]["color"]["color_init"]
                    self.cube.draw.cube(
                        num_fig,
                        settings.STRUCT_BLOCKS["7"]["g"][1][0],
                        settings.STRUCT_BLOCKS["7"]["g"][1][1],
                    )

                if count == 3:
                    coords = settings.STRUCT_BLOCKS["7"]["g"][2]
                    color = settings.STRUCT_BLOCKS["7"]["color"]["color_init"]
                    self.cube.draw_cube(
                        num_fig,
                        settings.STRUCT_BLOCKS["7"]["g"][2][0],
                        settings.STRUCT_BLOCKS["7"]["g"][2][1],
                    )

                if count == 4:
                    coords = settings.STRUCT_BLOCKS["7"]["g"][3]
                    color = settings.STRUCT_BLOCKS["7"]["color"]["color_init"]
                    self.cube.draw_cube(
                        num_fig,
                        settings.STRUCT_BLOCKS["7"]["g"][3][0],
                        settings.STRUCT_BLOCKS["7"]["g"][3][1],
                    )

    # def block_7(self, initial_position_block, coord):
    #     count = 1

    #     x = coord[0]
    #     y = coord[1]

    #     if initial_position_block:
    #         settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

    #         while count < 5:
    #             if count == 1:
    #                 settings.COORDS_BLOCKS["1"] = [x, y, "green"]
    #                 self.screen_class.square_item("green", (x, y))

    #             if count == 2:
    #                 settings.COORDS_BLOCKS["2"] = [x + settings.W_CELL, y, "green"]
    #                 self.screen_class.square_item("green", (x + settings.W_CELL, y))

    #             if count == 3:
    #                 settings.COORDS_BLOCKS["3"] = [
    #                     x + settings.W_CELL,
    #                     y + settings.H_CELL,
    #                     "green",
    #                 ]
    #                 self.screen_class.square_item(
    #                     "green", (x + settings.W_CELL, y + settings.H_CELL)
    #                 )

    #             if count == 4:
    #                 settings.COORDS_BLOCKS["4"] = [
    #                     x + settings.W_CELL * 2,
    #                     y + settings.H_CELL,
    #                     "green",
    #                 ]
    #                 self.screen_class.square_item(
    #                     "green", (x + settings.W_CELL * 2, y + settings.H_CELL)
    #                 )

    #             count += 1

    #         # pygame.display.update()

    #     else:
    #         settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

    #         while count < 5:
    #             if count == 1:
    #                 settings.COORDS_BLOCKS["1"] = [x, y, "green"]
    #                 self.screen_class.square_item("green", (x, y))

    #             if count == 2:
    #                 settings.COORDS_BLOCKS["2"] = [x, y + settings.H_CELL, "green"]
    #                 self.screen_class.square_item("green", (x, y + settings.H_CELL))

    #             if count == 3:
    #                 settings.COORDS_BLOCKS["3"] = [
    #                     x - settings.W_CELL,
    #                     y + settings.H_CELL,
    #                     "green",
    #                 ]
    #                 self.screen_class.square_item(
    #                     "green", (x - settings.W_CELL, y + settings.H_CELL)
    #                 )

    #             if count == 4:
    #                 settings.COORDS_BLOCKS["4"] = [
    #                     x - settings.W_CELL,
    #                     y + settings.H_CELL * 2,
    #                     "green",
    #                 ]
    #                 self.screen_class.square_item(
    #                     "green", (x - settings.W_CELL, y + settings.H_CELL * 2)
    #                 )

    #             count += 1

    #         # pygame.display.update()

    def draw_figurs(self):
        # отрисовка сохраненных квадратов
        for key, value in settings.FIGURS.items():
            for i in value:
                self.screen_class.square_item(i[2], (i[0], i[1]))
                print(f"figurs: {settings.FIGURS}")

        self.create_block(
            settings.CURRENT_BLOCK["position"],
            settings.CURRENT_BLOCK["coord"],
            settings.CURRENT_BLOCK["num"],
        )
