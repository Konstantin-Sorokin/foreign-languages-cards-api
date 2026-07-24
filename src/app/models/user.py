from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import IdPkMixin


class User(Base, IdPkMixin):

    telegram_id: Mapped[int | None] = mapped_column(
        BigInteger, unique=True, nullable=False
    )  # nullable=False until email/password auth is implemented
    # email: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    # password: Mapped[str | None] = mapped_column(String(255), nullable=True)
    # first_name: Mapped[str] = mapped_column(String(64))
    # last_name: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # username: Mapped[str | None] = mapped_column(String(32), nullable=True)
