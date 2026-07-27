from datetime import UTC, datetime, timedelta

from app.schemas.progress import ProgressUpdateRequest
from app.schemas.translation_card import TranslationCardRead
from app.services.base import BaseService
from app.services.repetition import decrease_level, get_interval, increase_level


class LearningService(BaseService):
    async def get_due_cards(
        self,
        user_id: int,
    ) -> list[TranslationCardRead]:
        cards = await self.uow.progress.get_due_cards(user_id)

        return [TranslationCardRead.model_validate(card) for card in cards]

    async def update_progress(self, card_id: int, data: ProgressUpdateRequest) -> None:
        """Update the spaced repetition interval based on recall success."""
        async with self.uow:
            progress = await self.uow.progress.get(
                card_id=card_id,
                user_id=data.user_id,
            )

            if data.success:
                progress.interval_level = increase_level(progress.interval_level)
            else:
                progress.interval_level = decrease_level(progress.interval_level)

            interval = get_interval(progress.interval_level)

            progress.next_repeat = datetime.now(UTC) + timedelta(days=interval)
