from app.core.config import settings
from app.core.db_helper import db_helper
from app.core.unit_of_work import UnitOfWork
from app.rabbit.helper import RabbitHelper
from app.rabbit.publisher import RabbitPublisher
from app.services.notification import NotificationService

rabbit_helper = RabbitHelper(
    url=str(settings.rabbit.url),
)


async def create_notification_service():
    """Build a NotificationService with its dependencies (DB session, RabbitMQ)."""

    connection = await rabbit_helper.get_connection()

    rabbit_publisher = RabbitPublisher(
        connection=connection,
    )

    session = db_helper.session_factory()

    uow = UnitOfWork(
        session=session,
    )

    return NotificationService(
        uow=uow,
        rabbit=rabbit_publisher,
    )
