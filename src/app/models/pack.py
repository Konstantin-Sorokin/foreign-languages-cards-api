from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class Pack(IdPkMixin, Base):
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(255), default="", server_default="")
    order: Mapped[int | None] = mapped_column(nullable=True)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("packs.id"), nullable=True, index=True
    )
    year: Mapped[int | None] = mapped_column(nullable=True)
