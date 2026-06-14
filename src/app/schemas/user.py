from pydantic import BaseModel


class UserCreate(BaseModel):
    """Схема для создания или получения пользователя.

    Используется при регистрации нового пользователя или получении существующего.
    В текущей реализации используется только Telegram ID для идентификации.

    Attributes:
        telegram_id: Уникальный идентификатор пользователя в Telegram.
    """
    telegram_id: int
    # email: EmailStr | None
    # password: str | None
    # first_name: str
    # last_name: str | None
    # username: str | None


class UserResponse(BaseModel):
    """Схема ответа с данными пользователя.

    Используется для возврата минимальной информации о пользователе клиенту.
    Содержит только идентификатор пользователя.

    Attributes:
        id: Уникальный идентификатор пользователя в системе.
    """
    id: int


class UserUpdate(BaseModel):
    """Схема для обновления данных пользователя.

    Используется при обновлении личной информации пользователя.
    Все поля являются опциональными.

    Attributes:
        first_name: Имя пользователя (опционально).
        last_name: Фамилия пользователя (опционально).
        username: Имя пользователя в системе (опционально).
    """
    first_name: str | None
    last_name: str | None
    username: str | None


class UserRead(BaseModel):
    """Схема для чтения данных пользователя.

    Используется для возврата полной информации о пользователе клиенту.
    Включает имя и опциональные фамилию и username.

    Attributes:
        first_name: Имя пользователя (обязательное поле).
        last_name: Фамилия пользователя (опционально).
        username: Имя пользователя в системе (опционально).
    """
    first_name: str
    last_name: str | None
    username: str | None
