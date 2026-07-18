from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base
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

    example: Mapped[str] = mapped_column(String(255), default="", server_default="")
    example_translation: Mapped[str] = mapped_column(
        String(255), default="", server_default=""
    )

    pack_id: Mapped[int] = mapped_column(
        ForeignKey("packs.id"),
        index=True,
    )
