from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base


class UserPack(Base):
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        primary_key=True,
    )
    pack_id: Mapped[int] = mapped_column(
        ForeignKey("packs.id"),
        primary_key=True,
    )
