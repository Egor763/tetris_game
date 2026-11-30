import pygame.font

import settings
from game_events import GameEvents


class Buttons:
    # ! msg_active это "Завершить игру" а msg_inactive это "Играть"!!!
    def __init__(self, screen, msg_active, msg_inactive):
        self.game_events = GameEvents(screen)

        self.screen = screen
        self.screen_rect = self.screen.get_rect()

        self.button_width = 300
        self.button_height = 50
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 50)
        self.button_active_color = (0, 0, 255)
        self.button_inactive_color = (0, 100, 0)

        self.rect_active = pygame.Rect(0, 0, self.button_width, self.button_height)
        self.rect_inactive = pygame.Rect(0, 0, self.button_width, self.button_height)
        self.rect_active.midbottom = self.screen_rect.midbottom
        self.rect_inactive.center = self.screen_rect.center

        self.button_active_msg(msg_active)
        self.button_inactive_msg(msg_inactive)

    def button_active_msg(self, msg_active):
        # установка шрифта текста на кнопках
        self.msg_active_image = self.font.render(
            msg_active, True, self.text_color, self.button_active_color
        )

        # координаты текста на кнопках
        self.msg_active_image_rect = self.msg_active_image.get_rect()
        self.msg_active_image_rect.center = self.rect_active.center

    def button_inactive_msg(self, msg_inactive):
        self.msg_inactive_image = self.font.render(
            msg_inactive, True, self.text_color, self.button_inactive_color
        )
        self.msg_inactive_image_rect = self.msg_inactive_image.get_rect()
        self.msg_inactive_image_rect.center = self.rect_inactive.center

    def draw_active_button(self):
        # отрисовка кнопки "Завершить игру"
        self.screen.fill(self.button_active_color, self.rect_active)
        self.screen.blit(self.msg_active_image, self.msg_active_image_rect)

    def draw_inactive_button(self):
        # отрисовка кнопки "Играть"
        self.screen.fill(self.button_inactive_color, self.rect_inactive)
        self.screen.blit(self.msg_inactive_image, self.msg_inactive_image_rect)

    def exit_game_button(self, mouse_pos_active_button):
        # функция срабатывает когда кликаю мышью по кнопке "Завершить игру"
        button_clicked = self.rect_active.collidepoint(mouse_pos_active_button)
        # выход из игры сработает при нажатии на кнопку "Завершить игру" и если игра в активном состоянии
        if button_clicked and settings.GAME_ACTIVE:
            self.game_events.exit_game()

    def start_game_button(self, mouse_pos_inactive_button):
        # функция срабатывает когда кликаю мышью по кнопке "Играть"
        button_clicked = self.rect_inactive.collidepoint(mouse_pos_inactive_button)
        # запуск игры сработает при нажатии на кнопку "Играть" и если игры в неактивном состоянии
        if button_clicked:
            self.game_events.start_game()

    def search_button_active_coords(self):
        mouse_pos_active_button = pygame.mouse.get_pos()
        self.exit_game_button(mouse_pos_active_button)

    def search_button_inactive_coords(self):
        mouse_pos_inactive_button = pygame.mouse.get_pos()
        self.start_game_button(mouse_pos_inactive_button)
