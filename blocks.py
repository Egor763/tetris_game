import pygame

import settings
from screen import Screen


class Blocks:
    def __init__(self, screen):
        self.screen = screen

        self.screen_class = Screen(screen)

        self.red = (255, 0, 0)
        self.purple = (139, 0, 255)
        self.dark_blue = (0, 0, 255)
        self.yellow = (255, 255, 0)
        self.blue = (0, 191, 255)
        self.gray = (128, 128, 128)
        self.green = (0, 128, 0)

    def create_block(self, initial_position_block, coord, num_block):
        # функция создания блоков
        if num_block == 1:
            self.block_1(initial_position_block, coord)

        if num_block == 2:
            self.block_2(initial_position_block, coord)

        if num_block == 3:
            self.block_3(initial_position_block, coord)

        if num_block == 4:
            self.block_4(initial_position_block, coord)

        if num_block == 5:
            self.block_5(initial_position_block, coord)

        if num_block == 6:
            self.block_6(initial_position_block, coord)

        if num_block == 7:
            self.block_7(initial_position_block, coord)

    def block_1(self, initial_position_block, coord):
        # функция создания блока 1
        count = 1

        # координаты
        x = coord[0]
        y = coord[1]

        if initial_position_block:
            # условие начального положения блока
            settings.CURRENT_BLOCK["cells_block"] = (1, 4, 4)
            while count < 5:
                # добавление блока в словарь coords_blocks
                settings.COORDS_BLOCKS[f"{count}"] = [x + settings.W_CELL, "red"]
                # вызов функции square_item
                self.screen_class.square_item("red", (x + settings.W_CELL, y))
                # изменение координат
                y += settings.H_CELL

                count += 1

            # pygame.display.update()

        else:
            # условие положения блока после поворота
            settings.CURRENT_BLOCK["cells_coord"] = (4, 1, 4)
            while count < 5:
                settings.COORDS_BLOCKS[f"{count}"] = [x, y, "red"]
                self.screen_class.square_item("red", (x, y))
                x += settings.W_CELL

                count += 1

            # pygame.display.update()

    def block_2(self, initial_position_block, coord):
        count = 1
        x = coord[0]
        y = coord[1]

        if initial_position_block:
            settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

            while count < 5:
                if count != 4:
                    settings.COORDS_BLOCKS[f"{count}"] = [
                        x + settings.W_CELL,
                        y,
                        "purple",
                    ]
                    self.screen_class.square_item("purple", (x + settings.W_CELL, y))

                    y += settings.H_CELL

                else:
                    settings.COORDS_BLOCKS["4"] = [x, y - settings.H_CELL, "purple"]
                    self.screen_class.square_item("purple", (x, y - settings.H_CELL))

                count += 1

            # pygame.display.update()

        else:
            settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

            while count < 5:
                if count != 4:
                    settings.COORDS_BLOCKS[f"{count}"] = [x, y, "purple"]
                    x += settings.W_CELL

                else:
                    settings.COORDS_BLOCKS["4"] = [
                        x - settings.W_CELL,
                        y + settings.H_CELL,
                        "purple",
                    ]
                    self.screen_class.square_item(
                        (x - settings.W_CELL, y + settings.H_CELL), "purple"
                    )

                count += 1

            # pygame.display.update()

    def block_3(self, initial_position_block, coord):
        count = 1

        x = coord[0]
        y = coord[1]

        if initial_position_block:
            settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

            while count < 5:
                if count == 1:
                    settings.COORDS_BLOCKS["1"] = [x, y + settings.H_CELL, "dark_blue"]
                    self.screen_class.square_item("dark_blue", (x, y + settings.H_CELL))

                if count == 2:
                    settings.COORDS_BLOCKS["2"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL,
                        "dark_blue",
                    ]
                    self.screen_class.square_item(
                        "dark_blue", (x + settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [x + settings.W_CELL, y, "dark_blue"]
                    self.screen_class.square_item("dark_blue", (x + settings.W_CELL, y))

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [
                        x + settings.W_CELL * 2,
                        y,
                        "dark_blue",
                    ]
                    self.screen_class.square_item(
                        "dark_blue", (x + settings.W_CELL * 2, y)
                    )

                count += 1

            # pygame.display.update()

        else:
            settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

            while count < 5:
                if count == 1:
                    settings.COORDS_BLOCKS["1"] = [x, y, "dark_blue"]
                    self.screen_class.square_item("dark_blue", (x, y))

                if count == 2:
                    settings.COORDS_BLOCKS["2"] = [x, y + settings.H_CELL, "dark_blue"]
                    self.screen_class.square_item("dark_blue", (x, y))

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL,
                        "dark_blue",
                    ]
                    self.screen_class.square_item(
                        "dark_blue", (x + settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL * 2,
                        "dark_blue",
                    ]
                    self.screen_class.square_item(
                        "dark_blue", (x + settings.W_CELL, y + settings.H_CELL * 2)
                    )

                count += 1

            # pygame.display.update()

    def block_4(self, initial_position_block, coord):
        count = 1
        x = coord[0]
        y = coord[1]

        if initial_position_block:
            settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

            while count < 5:
                if count != 4:
                    settings.COORDS_BLOCKS[f"{count}"] = [x, y, "yellow"]
                    self.screen_class.square_item("yellow", (x, y))

                    y += settings.H_CELL

                else:
                    settings.COORDS_BLOCKS["4"] = [
                        x + settings.W_CELL,
                        y - settings.H_CELL,
                        "yellow",
                    ]
                    self.screen_class.square_item(
                        "yellow", (x + settings.W_CELL, y - settings.H_CELL)
                    )

                count += 1

            # pygame.display.update()

        else:
            settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

            while count < 5:
                if count != 4:
                    settings.COORDS_BLOCKS[f"{count}"] = [
                        x,
                        y + settings.H_CELL,
                        "yellow",
                    ]
                    self.screen_class.square_item("yellow", (x, y + settings.H_CELL))

                    x += settings.W_CELL

                else:
                    settings.COORDS_BLOCKS["4"] = [x - settings.W_CELL, y, "yellow"]
                    self.screen_class.square_item("yellow", (x - settings.W_CELL, y))

                count += 1

            pygame.dipslay.update()

    def block_5(self, initial_position_block, coord):
        count = 1

        x = coord[0]
        y = coord[1]

        settings.CURRENT_BLOCK["cells_block"] = (2, 2, 2)

        while count < 5:
            if count == 1:
                settings.CURRENT_BLOCK["1"] = [x, y, "blue"]
                self.screen_class.square_item("blue", (x, y))

            if count == 2:
                settings.CURRENT_BLOCK["2"] = [x + settings.W_CELL, y, "blue"]
                self.screen_class.square_item("blue", (x + settings.W_CELL, y, "blue"))

            if count == 3:
                settings.CURRENT_BLOCK["3"] = [x, y + settings.H_CELL, "blue"]
                self.screen_class.square_item("blue", (x, y + settings.H_CELL))

            if count == 4:
                settings.CURRENT_BLOCK["4"] = [
                    x + settings.W_CELL,
                    y + settings.H_CELL,
                    "blue",
                ]
                self.screen_class.square_item(
                    "blue", (x + settings.W_CELL, y + settings.H_CELL)
                )

            count += 1

        pygame.display.update()

    def block_6(self, initial_position_block, coord):
        count = 1

        x = coord[0]
        y = coord[1]

        if initial_position_block:
            settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

            while count < 5:
                if count == 1:
                    settings.COORDS_BLOCKS["1"] = [x, y + settings.H_CELL, "gray"]
                    self.screen_class.square_item("gray", (x, y + settings.H_CELL))

                if count == 2:
                    settings.COORDS_BLOCKS["2"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL,
                        "gray",
                    ]
                    self.screen_class.square_item(
                        "gray", (x + settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [
                        x + settings.W_CELL * 2,
                        y + settings.H_CELL,
                        "gray",
                    ]
                    self.screen_class.square_item(
                        "gray", (x + settings.W_CELL * 2, y + settings.H_CELL)
                    )

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [x + settings.W_CELL, y, "gray"]
                    self.screen_class.square_item("gray", (x + settings.W_CELL, y))

                count += 1

            # pygame.display.update()

        else:
            settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

            while count < 5:
                if count == 1:
                    settings.CURRENT_BLOCK["1"] = [x + settings.W_CELL, y, "gray"]
                    self.screen_class.square_item("gray", (x + settings.W_CELL, y))

                if count == 2:
                    settings.CURRENT_BLOCK["2"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL,
                        "gray",
                    ]
                    self.screen_class.square_item(
                        "gray", (x + settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL * 2,
                        "gray",
                    ]
                    self.screen_class.square_item(
                        "gray", (x + settings.W_CELL, y + settings.H_CELL * 2)
                    )

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [x, y + settings.H_CELL, "gray"]
                    self.screen_class.square_item("gray", (x, y + settings.H_CELL))

                count += 1

            # pygame.display.update()

    def block_7(self, initial_position_block, coord):
        count = 1

        x = coord[0]
        y = coord[1]

        if initial_position_block:
            settings.CURRENT_BLOCK["cells_block"] = (3, 2, 3)

            while count < 5:
                if count == 1:
                    settings.COORDS_BLOCKS["1"] = [x, y, "green"]
                    self.screen_class.square_item("green", (x, y))

                if count == 2:
                    settings.COORDS_BLOCKS["2"] = [x + settings.W_CELL, y, "green"]
                    self.screen_class.square_item("green", (x + settings.W_CELL, y))

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [
                        x + settings.W_CELL,
                        y + settings.H_CELL,
                        "green",
                    ]
                    self.screen_class.square_item(
                        "green", (x + settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [
                        x + settings.W_CELL * 2,
                        y + settings.H_CELL,
                        "green",
                    ]
                    self.screen_class.square_item(
                        "green", (x + settings.W_CELL * 2, y + settings.H_CELL)
                    )

                count += 1

            # pygame.display.update()

        else:
            settings.CURRENT_BLOCK["cells_block"] = (2, 3, 3)

            while count < 5:
                if count == 1:
                    settings.COORDS_BLOCKS["1"] = [x, y, "green"]
                    self.screen_class.square_item("green", (x, y))

                if count == 2:
                    settings.COORDS_BLOCKS["2"] = [x, y + settings.H_CELL, "green"]
                    self.screen_class.square_item("green", (x, y + settings.H_CELL))

                if count == 3:
                    settings.COORDS_BLOCKS["3"] = [
                        x - settings.W_CELL,
                        y + settings.H_CELL,
                        "green",
                    ]
                    self.screen_class.square_item(
                        "green", (x - settings.W_CELL, y + settings.H_CELL)
                    )

                if count == 4:
                    settings.COORDS_BLOCKS["4"] = [
                        x - settings.W_CELL,
                        y + settings.H_CELL * 2,
                        "green",
                    ]
                    self.screen_class.square_item(
                        "green", (x - settings.W_CELL, y + settings.H_CELL * 2)
                    )

                count += 1

            # pygame.display.update()

    def draw_figurs(self):
        # отрисовка сохраненных квадратов
        for key, value in settings.FIGURS.items():
            for i in value:
                self.screen_class.square_item(i[2], (i[0], i[1]))

        self.create_block(
            settings.CURRENT_BLOCK["position"],
            settings.CURRENT_BLOCK["coord"],
            settings.CURRENT_BLOCK["num"],
        )
