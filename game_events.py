import settings
from screen import Screen


class GameEvents:
    def __init__(self, screen):
        self.screen_class = Screen(screen)

    def exit_game(self):
        # функция выхода из игры
        settings.GAME_ACTIVE = False
        self.screen_class.delete_grid()

    def start_game(self):
        # функция начала игры
        settings.GAME_ACTIVE = True
        self.screen_class.handle_grid()
