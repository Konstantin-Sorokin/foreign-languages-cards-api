from collections.abc import AsyncGenerator

from pydantic import PostgresDsn
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings


class DatabaseHelper:
    """Помощник для работы с базой данных.

    Управляет подключением к базе данных, создает асинхронные сессии
    и предоставляет методы для жизненного цикла соединений.

    Attributes:
        engine: Асинхронный движок SQLAlchemy для подключения к БД.
        session_factory: Фабрика для создания асинхронных сессий.
    """

    def __init__(
        self,
        url: PostgresDsn,
        echo: bool = False,
        echo_pool: bool = False,
        pool_size: int = 5,
        max_overflow: int = 10,
    ) -> None:
        self.engine: AsyncEngine = create_async_engine(
            url=str(url),
            echo=echo,
            echo_pool=echo_pool,
            pool_size=pool_size,
            max_overflow=max_overflow,
        )
        self.session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    async def dispose(self) -> None:
        """Освобождает ресурсы движка базы данных.

        Закрывает все соединения и освобождает ресурсы, связанные с движком.
        """
        await self.engine.dispose()

    async def session_getter(self) -> AsyncGenerator[AsyncSession]:
        """Возвращает асинхронную сессию базы данных.

        Создает новую сессию, возвращает её через yield, и автоматически
        закрывает после использования. Используется как зависимость FastAPI.

        Yields:
            AsyncSession: Асинхронная сессия базы данных.
        """
        async with self.session_factory() as session:
            yield session


db_helper = DatabaseHelper(
    url=settings.db.url,
    echo=settings.db.echo,
    echo_pool=settings.db.echo_pool,
    pool_size=settings.db.pool_size,
    max_overflow=settings.db.max_overflow,
)
