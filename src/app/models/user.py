from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class User(Base, IdPkMixin):
    """Модель пользователя приложения.

    Представляет пользователя, аутентифицированного через Telegram.
    В текущей реализации используется только Telegram ID для идентификации.
    В будущем планируется добавление поддержки email/password аутентификации.

    Attributes:
        id: Первичный ключ (наследуется от IdPkMixin).
        telegram_id: Уникальный идентификатор пользователя в Telegram (BigInt).
            Используется как основной способ идентификации пользователя.

    Example:
        user = User(telegram_id=123456789)
    """

    telegram_id: Mapped[int | None] = mapped_column(
        BigInteger, unique=True, nullable=False
    )  # nullable=False, пока нет email и password
    # email: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    # password: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # first_name: Mapped[str] = mapped_column(String(64))
    # last_name: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # username: Mapped[str | None] = mapped_column(String(32), nullable=True)
