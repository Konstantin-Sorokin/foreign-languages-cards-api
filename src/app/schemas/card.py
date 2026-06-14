from pydantic import BaseModel


class TranslationCardCreate(BaseModel):
    """Схема для создания обычной карточки.

    Используется при создании новой карточки с переводом слова или фразы.
    Примеры использования являются опциональными.

    Attributes:
        original: Оригинальный text на иностранном языке.
        translation: Перевод на родной язык.
        example: Пример использования (по умолчанию пустая строка).
        example_translation: Перевод примера (по умолчанию пустая строка).
        pack_id: ID пака, к которому будет принадлежать карточка (опционально).
    """
    original: str
    translation: str

    example: str = ""
    example_translation: str = ""

    pack_id: int | None = None


class TranslationCardRead(BaseModel):
    """Схема для чтения обычной карточки.

    Используется для возврата данных карточки клиенту.
    Включает все основные поля карточки.

    Attributes:
        id: Уникальный идентификатор карточки.
        original: Оригинальный text на иностранном языке.
        translation: Перевод на родной язык.
        example: Пример использования.
        example_translation: Перевод примера.
    """
    id: int
    original: str
    translation: str

    example: str
    example_translation: str


class IrregularVerbCardRead(BaseModel):
    """Схема для чтения карточки неправильного глагола.

    Используется для возврата данных карточки с формами неправильного глагола.
    Включает три формы глагола (V1, V2, V3), перевод и примеры для каждой формы.

    Attributes:
        id: Уникальный идентификатор карточки.
        v_1: Первая форма глагола (Infinitive).
        v_2: Вторая форма глагола (Past Simple).
        v_3: Третья форма глагола (Past Participle).
        translation: Перевод глагола.
        v_1_example: Пример использования первой формы.
        v_2_example: Пример использования второй формы.
        v_3_example: Пример использования третьей формы.
        v_1_example_translation: Перевод примера для первой формы.
        v_2_example_translation: Перевод примера для второй формы.
        v_3_example_translation: Перевод примера для третьей формы.
    """
    id: int

    v_1: str
    v_2: str
    v_3: str
    translation: str

    v_1_example: str
    v_2_example: str
    v_3_example: str

    v_1_example_translation: str
    v_2_example_translation: str
    v_3_example_translation: str
