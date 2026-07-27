from pydantic import BaseModel

from app.models.pack import ContentType, PackKind
from app.schemas.mixins import ConfigDictMixin


class PackRead(ConfigDictMixin):
    id: int
    name: str
    parent_id: int | None
    order: int | None
    year: int | None
    kind: PackKind
    added: bool | None = None
    content_type: ContentType | None


class PackListResponse(BaseModel):
    packs: list[PackRead]
