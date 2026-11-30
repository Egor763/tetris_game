import random

W = 600
H = 700
WINDOW_SIZE = (W, H)
COLOR_LINES = (255, 255, 255)

# Границы игровой области
Y_START_AREA = 10
X_START_AREA = 50
Y_END_AREA = 610
X_END_AREA = 350

# Размеры ячеек
W_CELL = 30
H_CELL = 30

# цвет экрана
BACKGROUND_COLOR = (0, 0, 0)

# активность игры
GAME_ACTIVE = True

# словарь данных о блоках
CURRENT_BLOCK = {
    "num": 7,
    "position": True,
    "coord": [170, 10],
    "cells_block": (0, 0),
    "count_block_screen": 0,
}

# ключ кнопки
KEY_BUTTON = ""

# словарь в котором указаны цвет блока и его координаты
COORDS_BLOCKS = {}

# номер блока
NUM_BLOCK = random.randrange(1, 8)

# словарь фигур
FIGURS = {}
