from pydantic import BaseModel

from app.schemas.mixins import ConfigDictMixin


class UserCreate(BaseModel):
    telegram_id: int


class UserRead(ConfigDictMixin):
    id: int
    telegram_id: int
