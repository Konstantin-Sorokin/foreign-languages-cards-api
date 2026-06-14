from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class TranslationCard(IdPkMixin, Base):
    """Модель карточки для перевода слов/фраз.

    Представляет карточку с оригинальным текстом и его переводом,
    а также опциональными примерами использования. Используется
    для изучения иностранных слов и выражений.

    Attributes:
        id: Первичный ключ (наследуется от IdPkMixin).
        original: Оригинальный текст (слово или фраза) на иностранном языке.
        translation: Перевод текста на родной язык пользователя.
        example: Пример использования оригинального текста (опционально).
        example_translation: Перевод примера использования (опционально).
        pack_id: Внешний ключ на таблицу packs, связывающий карточку с упаковкой.

    Example:
        card = TranslationCard(
            original="hello",
            translation="привет",
            example="Hello, how are you?",
            example_translation="Привет, как дела?"
        )
    """
    original: Mapped[str] = mapped_column(String(255))
    translation: Mapped[str] = mapped_column(String(255))

    example: Mapped[str | None] = mapped_column(
        String(255), default="", server_default=""
    )
    example_translation: Mapped[str | None] = mapped_column(
        String(255), default="", server_default=""
    )

    pack_id: Mapped[int | None] = mapped_column(
        ForeignKey("packs.id"),
        nullable=True,
        index=True,
    )


class IrregularVerbCard(IdPkMixin, Base):
    """Модель карточки для неправильных глаголов.

    Представляет карточку с тремя формами неправильного глагола (V1, V2, V3),
    переводом и примерами использования для каждой формы. Специализированная
    модель для изучения неправильных глаголов в английском языке.

    Attributes:
        id: Первичный ключ (наследуется от IdPkMixin).
        v_1: Первая форма глагола (Infinitive), например "go".
        v_2: Вторая форма глагола (Past Simple), например "went".
        v_3: Третья форма глагола (Past Participle), например "gone".
        translation: Перевод глагола на родной язык.
        v_1_example: Пример использования первой формы.
        v_2_example: Пример использования второй формы.
        v_3_example: Пример использования третьей формы.
        v_1_example_translation: Перевод примера для первой формы.
        v_2_example_translation: Перевод примера для второй формы.
        v_3_example_translation: Перевод примера для третьей формы.
        pack_id: Внешний ключ на таблицу packs (обязательное поле).

    Example:
        card = IrregularVerbCard(
            v_1="go",
            v_2="went",
            v_3="gone",
            translation="идти",
            v_1_example="I go to school",
            v_2_example="I went to school yesterday",
            v_3_example="I have gone to school",
            v_1_example_translation="Я хожу в школу",
            v_2_example_translation="Я ходил в школу вчера",
            v_3_example_translation="Я ходил в школу"
        )
    """
    v_1: Mapped[str] = mapped_column(String(30))
    v_2: Mapped[str] = mapped_column(String(30))
    v_3: Mapped[str] = mapped_column(String(30))

    translation: Mapped[str] = mapped_column(String(60))

    v_1_example: Mapped[str] = mapped_column(String(200))
    v_2_example: Mapped[str] = mapped_column(String(200))
    v_3_example: Mapped[str] = mapped_column(String(200))

    v_1_example_translation: Mapped[str] = mapped_column(String(250))
    v_2_example_translation: Mapped[str] = mapped_column(String(250))
    v_3_example_translation: Mapped[str] = mapped_column(String(250))

    pack_id: Mapped[int] = mapped_column(
        ForeignKey("packs.id"),
        nullable=False,
        index=True,
    )
