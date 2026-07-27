import asyncio

from app.celery.app import celery_app
from app.celery.container import create_notification_service


@celery_app.task(name="app.celery.tasks.notifications.send_learning_reminders")
def send_learning_reminders():
    """Send learning reminders to all users with due cards."""

    asyncio.run(_send_learning_reminders())


async def _send_learning_reminders():

    service = await create_notification_service()

    await service.send_learning_reminders()
