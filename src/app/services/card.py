from sqlalchemy import select

from app.models import IrregularVerbCard, TranslationCard
from app.schemas.card import TranslationCardCreate
from app.services.base import BaseService


class CardService(BaseService):
    """Сервис для работы с карточками.

    Предоставляет методы for создания, получения и управления карточками
    различных типов (перевод, неправильные глаголы).
    """
    async def get_irregular_verb_cards_by_pack_id(
        self, pack_id: int
    ) -> list[IrregularVerbCard]:
        """Получить все карточки неправильных глаголов для указанного пака.

        Args:
            pack_id: Уникальный идентификатор пака.

        Returns:
            list[IrregularVerbCard]: Список карточек неправильных глаголов из пака.
        """
        stmt = select(IrregularVerbCard).where(IrregularVerbCard.pack_id == pack_id)
        cards = await self.session.scalars(stmt)
        return list(cards)

    async def get_or_create_card(
        self, request: TranslationCardCreate
    ) -> TranslationCard:
        """Получить существующую карточку или создать новую.

        Ищет карточку по комбинации полей: original, translation, example, example_translation.
        Если карточка найдена - возвращает её. Если нет - создает новую карточку
        и сохраняет её в базу данных (с использованием flush).

        Args:
            request: Объект TranslationCardCreate с данными для создания/поиска карточки.

        Returns:
            TranslationCard: Найденная или созданная карточка перевода.
        """
        filters = {
            "original": request.original,
            "translation": request.translation,
            "example": request.example,
            "example_translation": request.example_translation,
        }

        stmt = select(TranslationCard).filter_by(**filters)
        card = await self.session.scalar(stmt)
        if card:
            return card

        card = TranslationCard(**request.model_dump())
        self.session.add(card)
        await self.session.flush()
        return card
