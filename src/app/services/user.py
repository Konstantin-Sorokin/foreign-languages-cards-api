from app.models import User
from app.schemas.user import UserCreate, UserRead
from app.services.base import BaseService


class UserService(BaseService):
    async def get_or_create_user_by_telegram(self, data: UserCreate) -> UserRead:
        """Find an existing user by telegram ID or register a new one."""
        user = await self.uow.users.get_by_telegram_id(telegram_id=data.telegram_id)
        if user:
            return UserRead.model_validate(user)

        user = User(telegram_id=data.telegram_id)

        await self.uow.users.create(user)
        await self.uow.commit()

        return UserRead.model_validate(user)
