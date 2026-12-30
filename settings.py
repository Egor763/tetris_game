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
    "position": "r",
    "coord": [170, -20],
    "cells_block": (0, 0),
    "count_block_screen": 0,
}

# ключ кнопки
KEY_BUTTON = ""

# словарь в котором указаны цвет блока и его координаты
COORDS_BLOCKS = {}

# * новый словарь с номером фигуры положением координатами кубиков и цветами
# t - 0 (или 360)
# r - 90
# b - 180
# l - 270
STRUCT_BLOCKS = {
    "1": {
        "r": [
            [0, 0],
            [0, H_CELL],
            [0, H_CELL * 2],
            [0, H_CELL * 3],
        ],
        "b": [
            [0, 0],
            [W_CELL, 0],
            [W_CELL * 2, 0],
            [W_CELL * 3, 0],
        ],
        "color": {
            "color": "red",
            "color_init": (255, 0, 0),
            "color_light": (151, 151, 255),
            "color_dark": (0, 0, 130),
        },
    },
    "2": {
        "r": [
            [W_CELL, 0],
            [W_CELL, H_CELL],
            [W_CELL, H_CELL * 2],
            [0, H_CELL * 2],
        ],
        "b": [
            [0, -H_CELL],
            [0, 0],
            [W_CELL, 0],
            [W_CELL * 2, 0],
        ],
        "l": [
            [W_CELL, 0],
            [0, 0],
            [0, H_CELL],
            [0, H_CELL * 2],
        ],
        "t": [
            [0, 0],
            [W_CELL, 0],
            [W_CELL * 2, 0],
            [W_CELL * 2, H_CELL],
        ],
        "color": {
            "color": "purple",
            "color_init": (139, 0, 255),
            "color_light": (255, 0, 255),
            "color_dark": (95, 0, 95),
        },
    },
    "3": {
        "r": [
            [0, H_CELL],
            [W_CELL, H_CELL],
            [W_CELL, 0],
            [W_CELL * 2, 0],
            [W_CELL * 3, H_CELL * 2],
        ],
        "b": [
            [0, 0],
            [0, H_CELL],
            [W_CELL, H_CELL],
            [W_CELL, H_CELL * 2],
            [W_CELL * 2, H_CELL * 3],
        ],
        "color": {
            "color": "dark_blue",
            "color_init": (0, 0, 255),
            "color_light": (255, 142, 142),
            "color_dark": (119, 0, 0),
        },
    },
    "4": {
        "r": [
            [0, 0],
            [0, H_CELL],
            [0, H_CELL * 2],
            [W_CELL, H_CELL * 2],
        ],
        "b": [
            [0, 0],
            [0, -H_CELL],
            [W_CELL, -H_CELL],
            [W_CELL * 2, -H_CELL],
        ],
        "l": [
            [0, 0],
            [W_CELL, 0],
            [W_CELL, H_CELL],
            [W_CELL, H_CELL * 2],
        ],
        "t": [
            [0, 0],
            [W_CELL, 0],
            [W_CELL * 2, 0],
            [W_CELL * 2, -H_CELL],
        ],
        "color": {
            "color": "yellow",
            "color_init": (255, 255, 0),
            "color_light": (255, 237, 157),
            "color_dark": (110, 96, 32),
        },
    },
    "5": {
        "r": [
            [0, 0],
            [W_CELL, 0],
            [0, H_CELL],
            [W_CELL, H_CELL],
        ],
        # "v": [
        #     [0, 0],
        #     [W_CELL, 0],
        #     [0, H_CELL],
        #     [W_CELL, H_CELL],
        # ],
        "color": {
            "color": "blue",
            "color_init": (53, 153, 252),
            "color_light": (169, 212, 255),
            "color_dark": (59, 86, 113),
        },
    },
    "6": {
        "r": [
            [0, H_CELL],
            [W_CELL, H_CELL],
            [W_CELL * 2, H_CELL],
            [W_CELL, 0],
        ],
        "b": [
            [W_CELL, 0],
            [W_CELL, H_CELL],
            [W_CELL, H_CELL * 2],
            [0, H_CELL],
        ],
        "color": {
            "color": "gray",
            "color_init": (164, 171, 187),
            "color_light": (255, 255, 255),
            "color_dark": (132, 132, 132),
        },
    },
    "7": {
        "r": [
            [0, 0],
            [W_CELL, 0],
            [W_CELL, H_CELL],
            [W_CELL * 2, H_CELL],
            [W_CELL * 3, H_CELL * 2],
        ],
        "b": [
            [W_CELL, 0],
            [W_CELL, H_CELL],
            [0, H_CELL],
            [0, H_CELL * 2],
            [W_CELL * 2, H_CELL * 3],
        ],
        # "l": [
        #     [0, H_CELL],
        #     [W_CELL, H_CELL],
        #     [W_CELL, 0],
        #     [W_CELL * 2, 0],
        # ],
        # "t": [
        #     [W_CELL, 0],
        #     [W_CELL, H_CELL],
        #     [0, H_CELL],
        #     [0, H_CELL * 2],
        # ],
        "color": {
            "color": "green",
            "color_init": (0, 128, 0),
            "color_light": (125, 255, 125),
            "color_dark": (0, 92, 0),
        },
    },
}

# номер блока
NUM_BLOCK = random.randrange(1, 8)

# словарь сохраненных фигур
FIGURS = {}
SCORE = 0
LEVEL = 0
BLOCKS = 0
HIGH_SCORE = 0
