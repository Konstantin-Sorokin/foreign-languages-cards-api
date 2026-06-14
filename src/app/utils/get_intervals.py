INTERVALS = [0, 1, 3, 7, 14, 21, 35, 90]
"""Список интервалов повторения в днях.

Каждый элемент соответствует количеству дней до следующего повторения
карточки на определенном уровне. Уровень 0 - повторение в тот же день,
уровень 1 - через 1 день, уровень 2 - через 3 дня и так далее.
"""

MAX_LEVEL = len(INTERVALS) - 1
MIN_LEVEL = 0


def increase_interval(interval_level: int):
    """Увеличивает уровень интервала повторения.

    Увеличивает уровень на 1, но не более максимального уровня.
    Используется при успешном ответе пользователя.

    Args:
        interval_level: Текущий уровень интервала.

    Returns:
        tuple[int, int]: Кортеж из (новый уровень, интервал в днях).
    """
    new_level = min(interval_level + 1, MAX_LEVEL)
    return new_level, INTERVALS[new_level]


def decrease_interval(interval_level: int):
    """Уменьшает уровень интервала повторения.

    Уменьшает уровень на 1, но не менее минимального уровня (0).
    Используется при неудачном ответе пользователя.

    Args:
        interval_level: Текущий уровень интервала.

    Returns:
        tuple[int, int]: Кортеж из (новый уровень, интервал в днях).
    """
    new_level = max(interval_level - 1, MIN_LEVEL)
    return new_level, INTERVALS[new_level]
