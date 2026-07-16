from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base


class PackCard(Base):
    pack_id: Mapped[int] = mapped_column(ForeignKey("packs.id"), primary_key=True)
    card_id: Mapped[int] = mapped_column(
        ForeignKey("translation_cards.id"), primary_key=True
    )
