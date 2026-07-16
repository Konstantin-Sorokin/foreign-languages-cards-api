from datetime import UTC, datetime, timedelta

from sqlalchemy import func, select

from app.models import TranslationCard
from app.models.progress import Progress
from app.services.base import BaseService
from app.utils import decrease_interval, increase_interval


class ProgressService(BaseService):
    """Сервис для работы с прогрессом изучения карточек.

    Управляет отслеживанием прогресса пользователя при изучении карточек,
    используя метод интервального повторения.
    """

    async def create_progress(self, user_id: int, card_id: int) -> None:
        """Создать запись о прогрессе для пользователя и карточки.

        Инициализирует прогресс с текущим временем
        для следующего повторения и начальным уровнем интервала.

        Args:
            user_id: Уникальный идентификатор пользователя.
            card_id: Уникальный идентификатор карточки.
        """
        progress = Progress(
            user_id=user_id,
            card_id=card_id,
            next_repeat=datetime.now(UTC),
        )

        self.session.add(progress)

    async def get_all_need_card_by_progress(
        self, user_id: int
    ) -> list[TranslationCard]:
        """Получить все карточки, требующие повторения для пользователя.

        Возвращает карточки, у которых наступило время для следующего повторения.
        Карточки сортируются по времени следующего повторения (сначала самые старые).

        Args:
            user_id: Уникальный идентификатор пользователя.

        Returns:
            list[TranslationCard]: Список карточек, требующих повторения.
        """
        stmt = (
            select(TranslationCard)
            .join(Progress, Progress.card_id == TranslationCard.id)
            .where(
                Progress.user_id == user_id,
                Progress.next_repeat <= func.now(),
            )
            .order_by(Progress.next_repeat)
        )

        all_progress = await self.session.scalars(stmt)
        return list(all_progress)

    async def update_progress(
        self,
        user_id: int,
        card_id: int,
        success: bool,
    ) -> None:
        """Обновить прогресс изучения карточки на основе результата.

        Изменяет уровень интервала и время следующего повторения в зависимости
        от успешности ответа пользователя. При правильном ответе интервал увеличивается,
        при неправильном - уменьшается.

        Args:
            user_id: Уникальный идентификатор пользователя.
            card_id: Уникальный идентификатор карточки.
            success: Булево значение, указывающее на правильность ответа.
        """
        stmt = select(Progress).where(
            Progress.user_id == user_id,
            Progress.card_id == card_id,
        )
        progress: Progress = await self.session.scalar(stmt)

        if success:
            interval_level, interval = increase_interval(progress.interval_level)
        else:
            interval_level, interval = decrease_interval(progress.interval_level)

        progress.next_repeat = datetime.now(UTC) + timedelta(days=interval)
        progress.interval_level = interval_level

        await self.session.commit()
