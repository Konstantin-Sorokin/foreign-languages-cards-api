from datetime import UTC, datetime

from app.models import Progress, TranslationCard
from app.schemas.translation_card import TranslationCardCreate
from app.services.base import BaseService


class TranslationCardService(BaseService):
    async def add_card(self, user_id: int, data: TranslationCardCreate) -> None:
        """Create a new translation card and initialize progress for the user."""
        async with self.uow:
            card = TranslationCard(**data.model_dump())
            card = await self.uow.translation_cards.create(card)

            progress = Progress(
                user_id=user_id,
                card_id=card.id,
                interval_level=0,
                next_repeat=datetime.now(UTC),
            )

            await self.uow.progress.create(progress)
