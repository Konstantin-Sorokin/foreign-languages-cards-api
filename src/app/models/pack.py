from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin
from app.utils.card_types import CardType


class Pack(IdPkMixin, Base):
    """Модель упаковки (набора) карточек.

    Представляет коллекцию карточек определенного типа. Упаковки используются
    для группировки карточек по темам, уровням сложности или другим критериям.

    Attributes:
        id: Первичный ключ (наследуется от IdPkMixin).
        name: Название упаковки (максимум 30 символов).
        description: Описание упаковки (максимум 255 символов).
        card_type: Тип карточек в упаковке (CardType enum).
    """
    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(255))
    card_type: Mapped[CardType]
