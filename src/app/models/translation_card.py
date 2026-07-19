from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base
from app.models.mixins import IdPkMixin


class TranslationCard(IdPkMixin, Base):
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
