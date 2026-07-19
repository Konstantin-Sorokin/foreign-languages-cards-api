from enum import StrEnum

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base
from app.models.mixins import IdPkMixin


class IrregularVerbGroup(StrEnum):
    UNCHANGED = "unchanged"  # put - put - put (все формы одинаковые)
    TD = "td"  # bring - brought - brought (past = past participle)
    VOWEL = "vowel"  # sing - sang - sung (изменение гласной)
    STRONG = "strong"  # go - went - gone (все формы разные)


class IrregularVerb(IdPkMixin, Base):
    infinitive: Mapped[str] = mapped_column(
        String(30),
        unique=True,
    )
    past_simple: Mapped[str] = mapped_column(String(30))
    past_participle: Mapped[str] = mapped_column(String(30))

    translation: Mapped[str] = mapped_column(String(60))

    infinitive_example: Mapped[str] = mapped_column(String(200))
    past_simple_example: Mapped[str] = mapped_column(String(200))
    past_participle_example: Mapped[str] = mapped_column(String(200))

    infinitive_example_translation: Mapped[str] = mapped_column(String(250))
    past_simple_example_translation: Mapped[str] = mapped_column(String(250))
    past_participle_example_translation: Mapped[str] = mapped_column(String(250))

    group: Mapped[IrregularVerbGroup] = mapped_column(
        Enum(IrregularVerbGroup),
        index=True,
    )
