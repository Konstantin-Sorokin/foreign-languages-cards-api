from pydantic import BaseModel

from app.schemas.mixins import ConfigDictMixin


class TranslationCardCreate(BaseModel):
    original: str
    translation: str

    example: str | None = None
    example_translation: str | None = None


class TranslationCardRead(ConfigDictMixin):
    id: int
    original: str
    translation: str

    example: str | None = None
    example_translation: str | None = None
