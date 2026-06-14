from sqlalchemy import select

from app.models import User
from app.services.base import BaseService


class UserService(BaseService):
    """Сервис для работы с пользователями.

    Предоставляет методы для создания, получения и управления пользователями.
    В текущей реализации используется Telegram ID для идентификации.
    """
    async def get_or_create_user(self, telegram_id: int) -> User:
        """Получить существующего пользователя или создать нового.

        Ищет пользователя по Telegram ID. Если пользователь найден - возвращает его.
        Если нет - создает нового пользователя с указанныm Telegram ID.

        Args:
            telegram_id: Уникальный идентификатор пользователя в Telegram.

        Returns:
            User: Найденный или созданный пользователь.
        """
        result = await self.session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()
        if user:
            return user

        user = User(telegram_id=telegram_id)
        self.session.add(user)
        await self.session.commit()
        return user
