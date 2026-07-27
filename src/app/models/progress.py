from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Progress(Base):
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    card_id: Mapped[int] = mapped_column(
        ForeignKey("translation_cards.id"), primary_key=True
    )
    interval_level: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    next_repeat: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    __table_args__ = (
        Index(None, "user_id", "next_repeat"),
        Index(None, "next_repeat"),
    )
