# import pygame

# import settings


# class Screen:
#     def __init__(self, screen):
#         # settings = settings

#         self.screen = screen

#         self.vert_line_x_left = settings.X_START_AREA - 2
#         self.vert_line_x_right = settings.X_END_AREA + 2.75
#         self.font = pygame.font.SysFont("Arial", 15)
#         self.text_color = "gray"
#         self.border_width = 1

#     # Функция перерисовки экрана
#     def screen_game(self):
#         self.screen.fill(settings.BACKGROUND_COLOR)
#         self.handle_state_data()
#         return self.screen

#     # Функция удаления сетки (вызывается при завершении игры)
#     def delete_grid(self):
#         # если игра активна то срабатывает функция handle_grid отрисовка сетки
#         if settings.GAME_ACTIVE:
#             self.handle_grid()

#         # pygame.display.update()

#     # Функция отрисовки сетки (вызывается при запуске игры)
#     def handle_grid(self):
#         color = (59, 59, 59)
#         y = settings.Y_START_AREA
#         x = settings.X_START_AREA

#         while y < settings.Y_END_AREA:
#             pygame.draw.line(
#                 self.screen,
#                 color,
#                 (settings.X_START_AREA, y),
#                 (settings.X_END_AREA + 2, y),
#                 1,
#             )

#             y = y + settings.H_CELL

#         while x < settings.X_END_AREA + 2:
#             pygame.draw.line(
#                 self.screen,
#                 color,
#                 (x, settings.Y_START_AREA),
#                 (x, settings.Y_END_AREA),
#                 1,
#             )

#             x = x + settings.W_CELL

#     # Функция отработки данных
#     def handle_state_data(self):
#         # self.handle_grid()

#         self.score_text = self.font.render("Счет", True, self.text_color)
#         self.level_text = self.font.render("Уровень", True, self.text_color)
#         self.blocks_text = self.font.render("Блоков", True, self.text_color)
#         self.high_score_text = self.font.render("Лучший счет", True, self.text_color)
#         self.next = self.font.render("Следующий", True, self.text_color)

#         self.screen.blit(self.score_text, [550, settings.Y_START_AREA])
#         self.screen.blit(self.level_text, [530, 70])
#         self.screen.blit(self.blocks_text, [535, 120])
#         self.screen.blit(self.high_score_text, [495, 180])
#         self.screen.blit(self.next, [495, 350])

#         pygame.draw.line(
#             self.screen,
#             settings.COLOR_LINES,
#             (self.vert_line_x_left, settings.Y_START_AREA),
#             (self.vert_line_x_left, settings.Y_END_AREA),
#             2,
#         )

#         pygame.draw.line(
#             self.screen,
#             settings.COLOR_LINES,
#             (settings.X_START_AREA, settings.Y_END_AREA + 1),
#             (settings.X_END_AREA, settings.Y_END_AREA + 1),
#             2,
#         )

#         pygame.draw.line(
#             self.screen,
#             settings.COLOR_LINES,
#             (self.vert_line_x_right, settings.Y_START_AREA),
#             (self.vert_line_x_right, settings.Y_END_AREA),
#             2,
#         )

#     def square_item(self, square_color, coord):
#         # функция добавления блоков
#         if square_color == "red":
#             color = (255, 0, 0)
#             color_light = (151, 151, 255)
#             color_dark = (0, 0, 130)

#         elif square_color == "purple":
#             color = (139, 0, 255)
#             color_light = (255, 0, 255)
#             color_dark = (95, 0, 95)

#         elif square_color == "dark_blue":
#             color = (0, 0, 255)
#             color_light = (255, 142, 142)
#             color_dark = (119, 0, 0)

#         elif square_color == "yellow":
#             color = (255, 255, 0)
#             color_light = (255, 237, 157)
#             color_dark = (110, 96, 32)

#         elif square_color == "blue":
#             color = (53, 153, 252)
#             color_light = (169, 212, 255)
#             color_dark = (59, 86, 113)

#         elif square_color == "gray":
#             color = (164, 171, 187)
#             color_light = (255, 255, 255)
#             color_dark = (132, 132, 132)

#         elif square_color == "green":
#             color = (0, 128, 0)
#             color_light = (125, 255, 125)
#             color_dark = (0, 92, 0)

#         size_rect = 29
#         x = coord[0]
#         y = coord[1]

#         pygame.draw.rect(
#             self.screen, color, (x + 1, y + 1, settings.W_CELL - 2, settings.H_CELL - 2)
#         )

#         # низ
#         pygame.draw.line(
#             self.screen,
#             color_dark,
#             (x, y + size_rect),
#             (x + size_rect, y + size_rect),
#             self.border_width,
#         )

#         # левая
#         pygame.draw.line(
#             self.screen, color_light, (x, y), (x, y + size_rect), self.border_width
#         )

#         # правая
#         pygame.draw.line(
#             self.screen,
#             color_dark,
#             (x + size_rect, y),
#             (x + size_rect, y + size_rect),
#             self.border_width,
#         )

#         # верх
#         pygame.draw.line(
#             self.screen, color_light, (x, y), (x + size_rect, y), self.border_width
#         )
