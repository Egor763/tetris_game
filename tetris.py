import pygame

import settings
from screen import Screen
from events import Events
from game_events import GameEvents

from buttons import Buttons


class Tetris:
    def __init__(self):
        pygame.init()

        self.clock = pygame.time.Clock()

        self.screen = pygame.display.set_mode(settings.WINDOW_SIZE)

        self.screen_class = Screen(self.screen)
        self.events = Events(self.screen)
        msg_active = "Завершить игру"
        msg_inactive = "Играть"
        self.game_events = GameEvents(self.screen, self.events, self)
        self.events.game_events = self.game_events
        buttons = Buttons(self.screen, msg_active, msg_inactive, self.game_events)

        self.screen_class.screen_game()

        pygame.display.set_caption("Тетрис")

    def run_game(self):
        while True:
            self.screen_class.screen_game()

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
