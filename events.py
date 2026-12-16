import pygame

import settings
from screen import Screen
from buttons import Buttons

from game_events import GameEvents

# from move_blocks import MoveBlocks
from blocks import Blocks


class Events:
    def __init__(self, screen):
        self.screen_class = Screen(screen)
        self.game_events = GameEvents(screen)
        self.buttons = Buttons(screen, "Завершить игру", "Играть", self.game_events)
        # self.move_blocks = MoveBlocks(screen)
        self.blocks = Blocks(screen)
        self.num_fig = "7"
        self.position = "g"

        # таймер
        self.USEREVENT = pygame.USEREVENT
        self.delay_time = 400
        pygame.time.set_timer(self.USEREVENT, self.delay_time)

    def set_events(self):
        # функция установки событий
        for event in pygame.event.get():
            # выход из окна pygame кликом мыши на крестик
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            elif event.type == pygame.KEYDOWN:
                # выход из окна pygame при нажатии на esc
                if event.key == pygame.K_ESCAPE:
                    exit()

                if settings.GAME_ACTIVE:
                    # выход из игры при нажатии на i (сработает только если игра активна (game_active = True))
                    if event.key == pygame.K_i:
                        self.game_events.exit_game()

                else:
                    # запуск игры при нажатии на enter (сработает только если игра неактивна (game_active = False))
                    if event.key == pygame.K_RETURN:
                        self.game_events.start_game()

                # перемещение блока влево при нажатии на стрелку влево
                if event.key == pygame.K_LEFT:
                    # новая функция в game_events (движение влево)
                    self.game_events.move_left(self.USEREVENT)

                # перемещние блока вправо при нажатии на стрелку вправо
                elif event.key == pygame.K_RIGHT:
                    # новая функция в game_events (двиежение вправо)
                    self.game_events.move_right(self.USEREVENT)

                # поворот блока при нажатии на пробел
                elif event.key == pygame.K_SPACE:
                    self.game_events.rotate_block()

                # падение блока вниз при нажатии на стрелку вниз
                elif event.key == pygame.K_DOWN:
                    self.blocks.throw_down_block(self.num_fig, self.position)

                # пауза при нажатии на l
                elif event.key == pygame.K_l:
                    pygame.time.set_timer(self.USEREVENT, 0)

                # воспроизведение при нажатии на p
                elif event.key == pygame.K_p:
                    pygame.time.set_timer(self.USEREVENT, self.delay_time)

            elif event.type == pygame.KEYUP:
                # блок перестает смещатся влево при отпускании стрелки влево
                if event.key == pygame.K_LEFT:
                    settings.KEY_BUTTON = ""
                    pygame.time.set_timer(self.USEREVENT, self.delay_time)

                # блок перестает смещатся вправо при отпускании стрелки вправо
                elif event.key == pygame.K_RIGHT:
                    settings.KEY_BUTTON = ""
                    pygame.time.set_timer(self.USEREVENT, self.delay_time)

                # elif event.key == pygame.K_DOWN:
                #     pygame.time.set_timer(self.USEREVENT, self.delay_time)

            # опускание блока вниз таймером USEREVENT
            elif (
                event.type == self.USEREVENT
                and not bool(settings.KEY_BUTTON)
                and settings.GAME_ACTIVE
            ):
                self.blocks.move_down_block(self.num_fig, self.position)
                # self.screen_class.screen_game()
                # self.cube.draw_cube(
                #     settings.STRUCT_BLOCKS["7"],
                #     settings.CURRENT_BLOCK["coord"][0],
                #     settings.CURRENT_BLOCK["coord"][1],
                # )

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # выход из игры при нажатии на кнопку "Завершить игру"
                if self.buttons.rect_active.collidepoint(event.pos):
                    self.buttons.search_button_active_coords()

                elif self.buttons.rect_inactive.collidepoint(event.pos):
                    self.buttons.search_button_inactive_coords()

    def set_conditions_active_game(self):
        # функция установки условий активности игры
        if settings.GAME_ACTIVE:
            # если игра активна то отрисовывается сетка кнопка "Завершить игру" и блок
            self.screen_class.handle_grid()
            self.buttons.draw_active_button()
            # self.cube.draw_squares()

        else:
            # если игра неактивна то отрисовывается кнопка "Играть"
            self.buttons.draw_inactive_button()
