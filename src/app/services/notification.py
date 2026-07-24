from app.core.unit_of_work import UnitOfWork
from app.rabbit.publisher import RabbitPublisher
from app.schemas.notification import NotificationMessage


class NotificationService:
    def __init__(
        self,
        uow: UnitOfWork,
        rabbit: RabbitPublisher,
    ):
        self.uow = uow
        self.rabbit = rabbit

    async def send_learning_reminders(self):
        """Send learning reminders to users with due cards."""

        telegram_ids = await self.uow.progress.get_users_with_due_cards()

        for telegram_id in telegram_ids:
            await self.rabbit.publish(
                queue="notifications",
                message=NotificationMessage(
                    event="learning_reminder",
                    telegram_id=telegram_id,
                ).model_dump(),
            )
