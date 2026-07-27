from datetime import UTC, datetime

from sqlalchemy import distinct, func, select

from app.models import Progress, TranslationCard, User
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
        """Get cards scheduled for repetition that are due now."""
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

    async def get_users_with_due_cards(self) -> list[int]:
        """Get telegram IDs of users who have due cards for notification."""
        stmt = (
            select(distinct(User.telegram_id))
            .join(
                Progress,
                Progress.user_id == User.id,
            )
            .where(
                Progress.next_repeat <= func.now(),
                User.telegram_id.is_not(None),
            )
        )

        result = await self.session.scalars(stmt)
        return [telegram_id for telegram_id in result if telegram_id is not None]

    async def create_for_cards(
        self,
        user_id: int,
        card_ids: list[int],
    ) -> None:
        """Create progress records for cards added to a user's collection."""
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
