from pydantic import BaseModel

from app.utils.card_types import CardType


class PackCreate(BaseModel):
    """Схема для создания пака карточек.

    Используется при создании нового пака (набора) карточек.
    Определяет название, описание и тип карточек в упаковке.

    Attributes:
        name: Название пака.
        description: Описание пака.
        card_type: Тип карточек в упаковке (CardType enum).
    """
    name: str
    description: str
    card_type: CardType


class PackRead(BaseModel):
    """Схема для чтения пака карточек.

    Используется для возврата данных пака клиенту.
    Включает все поля пака.

    Attributes:
        id: Уникальный идентификатор пака.
        name: Название пака.
        description: Описание пака.
        card_type: Тип карточек в паке (CardType enum).
    """
    id: int
    name: str
    description: str
    card_type: CardType
