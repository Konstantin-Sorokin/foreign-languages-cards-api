from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Index, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.translation_card import TranslationCard


class Progress(Base):
    """Модель прогресса изучения карточки пользователем.

    Отслеживает прогресс пользователя при изучении карточек, используя
    интервальное повторение (spaced repetition). Составной первичный ключ
    из user_id и card_id обеспечивает уникальность записи для каждой пары
    пользователь-карточка.

    Attributes:
        user_id: Внешний ключ на таблицу users, часть составного первичного ключа.
        card_id: Внешний ключ на таблицу translation_cards, часть составного первичного ключа.
        interval_level: Текущий уровень интервала повторения (начинается с 0).
            Используется для расчета следующего времени повторения.
        next_repeat: Дата и время следующего запланированного повторения карточки.
            Хранится с учетом часового пояса.
        card: Отношение к объекту TranslationCard для удобного доступа к данным карточки.

    Example:
        progress = Progress(
            user_id=1,
            card_id=42,
            interval_level=3,
            next_repeat=datetime.now(timezone.utc) + timedelta(days=7)
        )
    """

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    card_id: Mapped[int] = mapped_column(
        ForeignKey("translation_cards.id"), primary_key=True
    )
    interval_level: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    next_repeat: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    card: Mapped["TranslationCard"] = relationship("TranslationCard")

    __table_args__ = (
        Index(None, "user_id", "next_repeat"),
        Index(None, "next_repeat"),
    )
