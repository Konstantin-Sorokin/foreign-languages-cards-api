from sqlalchemy.ext.asyncio import AsyncSession


class BaseService:
    """Базовый класс для всех сервисов приложения.

    Предоставляет общую функциональность для всех сервисов,
    включая хранение сессии базы данных.
    """
    def __init__(self, session: AsyncSession):
        """Инициализация сервиса с сессией базы данных."""
        self.session = session
