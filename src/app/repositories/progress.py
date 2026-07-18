from datetime import UTC, datetime

from sqlalchemy import func, select

from app.models import Progress, TranslationCard
from app.repositories.base import BaseRepository


class ProgressRepository(BaseRepository[Progress]):
    async def get(
        self,
        card_id: int,
        user_id: int,
    ) -> Progress | None:
        stmt = select(Progress).where(
            Progress.card_id == card_id,
            Progress.user_id == user_id,
        )

        return await self.session.scalar(stmt)

    async def get_due_cards(self, user_id: int) -> list[TranslationCard]:
        stmt = (
            select(TranslationCard)
            .join(Progress, Progress.card_id == TranslationCard.id)
            .where(
                Progress.user_id == user_id,
                Progress.next_repeat <= func.now(),
            )
            .order_by(Progress.next_repeat)
        )

        result = await self.session.scalars(stmt)
        return list(result)

    async def create_for_cards(
        self,
        user_id: int,
        card_ids: list[int],
    ) -> None:
        progresses = [
            Progress(
                user_id=user_id,
                card_id=card_id,
                interval_level=0,
                next_repeat=datetime.now(UTC),
            )
            for card_id in card_ids
        ]

        self.session.add_all(progresses)
