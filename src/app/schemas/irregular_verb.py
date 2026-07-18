from pydantic import BaseModel

from app.schemas.mixins import ConfigDictMixin


class Verb(BaseModel):
    verb: str
    example: str
    example_translation: str


class IrregularVerbRead(ConfigDictMixin):
    id: int

    infinitive: Verb
    past_simple: Verb
    past_participle: Verb

    translation: str
