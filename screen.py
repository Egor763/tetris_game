import pygame

import settings


class Screen:
    def __init__(self, screen):
        # settings = settings

        self.screen = screen

        self.vert_line_x_left = settings.X_START_AREA + 2
        self.vert_line_x_right = settings.X_END_AREA - 2
        self.font = pygame.font.SysFont("Arial", 15)
        self.text_color = "gray"

    # Функция перерисовки экрана
    def screen_game(self):
        self.screen.fill(settings.BACKGROUND_COLOR)
        self.handle_state_data()
        return self.screen

    # Функция удаления сетки (вызывается при завершении игры)
    def delete_grid(self):
        if settings.GAME_ACTIVE:
            self.handle_grid()

        # pygame.display.update()

    # Функция отрисовки сетки (вызывается при запуске игры)
    def handle_grid(self):
        color = (59, 59, 59)
        y = settings.Y_START_AREA
        x = settings.X_START_AREA

        while y < settings.Y_END_AREA:
            pygame.draw.line(
                self.screen,
                color,
                (settings.X_START_AREA, y),
                (settings.X_END_AREA + 2, y),
                1,
            )

            y = y + settings.H_CELL

        while x < settings.X_END_AREA + 2:
            pygame.draw.line(
                self.screen,
                color,
                (x, settings.Y_START_AREA),
                (x, settings.Y_END_AREA),
                1,
            )

            x = x + settings.W_CELL

    # Функция отработки данных
    def handle_state_data(self):
        # self.handle_grid()

        self.score_text = self.font.render("Счет", True, self.text_color)
        self.level_text = self.font.render("Уровень", True, self.text_color)
        self.blocks_text = self.font.render("Блоков", True, self.text_color)
        self.high_score_text = self.font.render("Лучший счет", True, self.text_color)
        self.next = self.font.render("Следующий", True, self.text_color)

        self.screen.blit(self.score_text, [550, settings.Y_START_AREA])
        self.screen.blit(self.level_text, [530, 70])
        self.screen.blit(self.blocks_text, [535, 120])
        self.screen.blit(self.high_score_text, [495, 180])
        self.screen.blit(self.next, [495, 350])

        pygame.draw.line(
            self.screen,
            settings.COLOR_LINES,
            (self.vert_line_x_left, settings.Y_START_AREA),
            (self.vert_line_x_left, settings.Y_END_AREA),
            2,
        )

        pygame.draw.line(
            self.screen,
            settings.COLOR_LINES,
            (settings.X_START_AREA, settings.Y_END_AREA),
            (settings.X_END_AREA, settings.Y_END_AREA),
            2,
        )

        pygame.draw.line(
            self.screen,
            settings.COLOR_LINES,
            (self.vert_line_x_right, settings.Y_START_AREA),
            (self.vert_line_x_right, settings.Y_END_AREA),
            2,
        )
