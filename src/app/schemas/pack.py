from pydantic import BaseModel

from app.schemas.mixins import ConfigDictMixin


class PackRead(ConfigDictMixin):
    id: int
    name: str
    description: str
    parent_id: int
    order: int
    year: int | None


class PackChildrenResponse(BaseModel):
    children: list[PackRead]


class PackStatusRead(PackRead):
    added: bool


class AddPackRequest(BaseModel):
    user_id: int
