from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class TranslationCard(IdPkMixin, Base):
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
