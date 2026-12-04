import pygame
import random

import settings
from blocks import Blocks
from cube import Cube


class MoveBlocks:
    def __init__(self, screen):
        self.cube = Cube(screen)
        self.blocks = Blocks(screen, self.cube)

    def add_figure(self):
        # функция добавления фигуры
        # количество элементов в coords_blocks должно быть больше 0
        if len(settings.COORDS_BLOCKS) > 0:
            # перебор значений (а именно координат и цветов) в словаре coords_blocks
            for coord in settings.COORDS_BLOCKS.values():
                # перебор ключей и значений в словаре figurs (пока пустой)
                for key, value in settings.FIGURS.items():
                    # если ключ равен координате по x
                    if key == str(coord[1]):
                        value.append(coord)
                        print(f"coord: {coord}")
                        settings.COORDS_BLOCKS = {}
                        print(f"figurs: {settings.FIGURS}")
                        print("--- отрабатывает if ---")

                    else:
                        print("w")
                        print("--- отрабатывает else ---")

            # когда блок касается низа экрана должен появится следующий блок и блоки должны сохранится
            settings.CURRENT_BLOCK["coord"][1] = settings.Y_START_AREA
            settings.CURRENT_BLOCK["num"] = settings.NUM_BLOCK
            settings.NUM_BLOCK = random.randrange(1, 8)
            print(settings.NUM_BLOCK)

    def move_down_block(self):
        self.blocks.draw_figurs()

        # если координаты блока не равны y_start_area то кубик продолжает опускаться
        if (
            settings.CURRENT_BLOCK["coord"][1]
            + settings.H_CELL * settings.CURRENT_BLOCK["cells_block"][1]
            < settings.Y_START_AREA
        ):
            settings.CURRENT_BLOCK["coord"][1] = self.cube.move_cube(
                settings.CURRENT_BLOCK["coord"]
            )
            print("--- Отрабатывает если ---")

        # если координаты блока равны y_end_area то фигура должна сохраниться и появиться новая фигура
        elif (
            settings.CURRENT_BLOCK["coord"][1]
            + settings.H_CELL * settings.CURRENT_BLOCK["cells_block"][1]
            == settings.Y_END_AREA
        ):
            self.add_figure()
            print("--- Отбрабатывает иначе ---")
