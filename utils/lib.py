import settings


def get_current_coords():
    x = settings.CURRENT_BLOCK["coord"][0]
    y = settings.CURRENT_BLOCK["coord"][1]
    return (x, y)
