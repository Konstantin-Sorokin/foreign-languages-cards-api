from pydantic import BaseModel

from app.schemas.mixins import ConfigDictMixin


class TranslationCardCreate(BaseModel):
    original: str
    translation: str

    example: str = ""
    example_translation: str = ""


class TranslationCardRead(ConfigDictMixin):
    id: int
    original: str
    translation: str

    example: str = ""
    example_translation: str = ""
