import pygame

import settings
from screen import Screen
from buttons import Buttons
from game_events import GameEvents
from cube import Cube


class Events:
    def __init__(self, screen):
        self.screen_class = Screen(screen)
        self.buttons = Buttons(screen, "Завершить игру", "Играть")
        self.game_events = GameEvents(screen)
        self.cube = Cube(screen)

        # таймер
        self.USEREVENT = pygame.USEREVENT
        self.delay_time = 300
        pygame.time.set_timer(self.USEREVENT, self.delay_time)

    def set_events(self):
        # функция установки событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    exit()

                if settings.GAME_ACTIVE:
                    if event.key == pygame.K_i:
                        self.game_events.exit_game()

                else:
                    if event.key == pygame.K_RETURN:
                        self.game_events.start_game()

                if event.key == pygame.K_LEFT:
                    if settings.CURRENT_BLOCK["coord"][0] > settings.X_START_AREA:
                        settings.CURRENT_BLOCK["coord"][0] -= settings.W_CELL
                        settings.KEY_BUTTON = "left"
                    pygame.time.set_timer(self.USEREVENT, 0)

                elif event.key == pygame.K_RIGHT:
                    if (
                        settings.CURRENT_BLOCK["coord"][0]
                        < settings.X_END_AREA - settings.W_CELL * 3
                    ):
                        settings.CURRENT_BLOCK["coord"][0] += settings.W_CELL
                        settings.KEY_BUTTON = "right"
                    pygame.time.set_timer(self.USEREVENT, 0)

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    settings.KEY_BUTTON = ""
                    pygame.time.set_timer(self.USEREVENT, self.delay_time)

                elif event.key == pygame.K_RIGHT:
                    settings.KEY_BUTTON = ""
                    pygame.time.set_timer(self.USEREVENT, self.delay_time)

            elif event.type == self.USEREVENT and not bool(settings.KEY_BUTTON):
                self.cube.move_cube()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.buttons.rect_active.collidepoint(event.pos):
                    mouse_pos_active_button = pygame.mouse.get_pos()
                    self.buttons.exit_game_button(mouse_pos_active_button)

                elif self.buttons.rect_inactive.collidepoint(event.pos):
                    mouse_pos_inactive_button = pygame.mouse.get_pos()
                    self.buttons.start_game_button(mouse_pos_inactive_button)

    def set_conditions_active_game(self):
        # функция установки условий активности игры
        print(settings.GAME_ACTIVE)
        if settings.GAME_ACTIVE:
            self.screen_class.handle_grid()
            self.buttons.draw_active_button()
            self.cube.draw_squares()

        else:
            self.buttons.draw_inactive_button()
