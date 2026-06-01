from sqlalchemy import select

from app.models import IrregularVerbCard, TranslationCard
from app.schemas.card import TranslationCardCreate
from app.services.base import BaseService


class CardService(BaseService):
    async def get_irregular_verb_cards_by_pack_id(
        self, pack_id: int
    ) -> list[IrregularVerbCard]:
        stmt = select(IrregularVerbCard).where(IrregularVerbCard.pack_id == pack_id)
        cards = await self.session.scalars(stmt)
        return list(cards)

    async def get_or_create_card(
        self, request: TranslationCardCreate
    ) -> TranslationCard:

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
