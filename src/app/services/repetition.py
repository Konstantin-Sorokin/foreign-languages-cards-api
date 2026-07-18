INTERVALS = [0, 1, 2, 3, 5, 7, 10, 14, 21, 30, 45, 60, 90, 120, 180, 270, 360]

MIN_LEVEL = 0
MAX_LEVEL = len(INTERVALS) - 1
RESET_LEVEL = 2  # Уровень, до которого сбрасывается карточка при ошибке


def increase_level(level: int) -> int:
    return min(level + 1, MAX_LEVEL)


def decrease_level(level: int) -> int:
    if level > RESET_LEVEL:
        return RESET_LEVEL

    return max(level - 1, MIN_LEVEL)


def get_interval(level: int) -> int:
    return INTERVALS[level]
