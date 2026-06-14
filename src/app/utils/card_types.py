from enum import StrEnum


class CardType(StrEnum):
    """Перечисление типов карточек.

    Определяет доступные типы карточек в системе. Используется для
    классификации упаковок и выбора соответствующего типа данных.

    Attributes:
        IRREGULAR_VERB: Карточка неправильного глагола (три формы + перевод + примеры).
        TRANSLATION: Карточка перевода (оригинал + перевод + примеры).
    """
    IRREGULAR_VERB = "irregular_verb"
    TRANSLATION = "translation"
