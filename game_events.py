import pygame
import settings
from screen import Screen
from blocks import Blocks


class GameEvents:
    def __init__(self, screen):
        self.screen_class = Screen(screen)
        self.blocks = Blocks(screen)

        self.num_fig = "7"
        self.position = "g"

    def exit_game(self):
        # функция выхода из игры
        # при нажатии на i или на кнопку "Завершить игру" ключ game_active меняется с True на False и удаляется игровое поле
        settings.GAME_ACTIVE = False
        self.screen_class.delete_grid()

    def start_game(self):
        # функция начала игры
        # при нажатии на enter или на кнопку "Играть" ключ game_active меняется с False на True и добавляется сетка
        settings.GAME_ACTIVE = True
        self.screen_class.handle_grid()

    def rotate_block(self):
        # функция поворота блока (вызывается при нажатии на пробел (также не будет поворачиваться когда находится у границ игрового поля))
        if (
            settings.CURRENT_BLOCK["coord"][0]
            + settings.W_CELL * settings.CURRENT_BLOCK["cells_block"][2]
            <= settings.X_END_AREA
            and settings.CURRENT_BLOCK["coord"][0] - settings.W_CELL
            >= settings.X_START_AREA
            and settings.CURRENT_BLOCK["coord"][1]
            + settings.H_CELL * settings.CURRENT_BLOCK["cells_block"][2]
            <= settings.Y_END_AREA
        ):
            if settings.CURRENT_BLOCK["position"]:
                settings.CURRENT_BLOCK["position"] = False

            else:
                settings.CURRENT_BLOCK["position"] = True

    # def lowering_block_by_arrow(self):
    #     # TODO чтобы примыкало к границам экрана
    #     # функция падения блока вниз при нажатии на стрелку вниз
    #     settings.CURRENT_BLOCK["coord"][1] = (
    #         settings.Y_END_AREA
    #         - settings.W_CELL * settings.CURRENT_BLOCK["cells_block"][2]
    #     )

    def move_left(self, timer):
        # вызов функции движения блока с ключом left
        self.blocks.move_aside_blocks(self.num_fig, self.position, "left")
        # обнуление таймера
        pygame.time.set_timer(timer, 0)

    def move_right(self, timer):
        # вызов функции движения блока с ключом right
        self.blocks.move_aside_blocks(self.num_fig, self.position, "right")
        # обнуление таймера
        pygame.time.set_timer(timer, 0)
