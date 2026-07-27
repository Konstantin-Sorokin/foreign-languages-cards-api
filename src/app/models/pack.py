from enum import StrEnum

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class PackKind(StrEnum):
    CATEGORY = "category"
    SET = "set"


class ContentType(StrEnum):
    MOVIE = "movie"
    SERIES = "series"
    BOOK = "book"
    STUDY = "study"


class Pack(IdPkMixin, Base):
    name: Mapped[str] = mapped_column(String(100))
    order: Mapped[int | None] = mapped_column(nullable=True)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("packs.id"), nullable=True, index=True
    )
    year: Mapped[int | None] = mapped_column(nullable=True)
    kind: Mapped[PackKind] = mapped_column(Enum(PackKind))
    content_type: Mapped[ContentType | None] = mapped_column(
        Enum(ContentType), nullable=True
    )
