import pygame

import settings
from screen import Screen
from events import Events


# ! В словаре под каждой фигурой в 5 значении положения содержатся габариты ширина и высота фигуры
# ! а с 1 по 4 коэффициенты увеличения при построении фигуры.
class Tetris:
    def __init__(self):
        pygame.init()

        self.clock = pygame.time.Clock()

        self.screen = pygame.display.set_mode(settings.WINDOW_SIZE)

        self.screen_class = Screen(self.screen)
        self.events = Events(self.screen)

        self.screen_class.screen_game()

        pygame.display.set_caption("Тетрис")

    def run_game(self):
        while True:
            # вызов функции всех событий
            self.events.set_events()
            # вызов функции установки условий активности игры
            self.events.set_conditions_active_game()

            pygame.display.flip()

            # скорость цикла while
            self.clock.tick(60)


if __name__ == "__main__":
    ai = Tetris()
    ai.run_game()
