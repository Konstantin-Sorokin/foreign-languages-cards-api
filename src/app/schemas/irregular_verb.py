from pydantic import BaseModel

from app.models import IrregularVerb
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

    @classmethod
    def from_model(cls, model: IrregularVerb) -> "IrregularVerbRead":
        """Convert ORM model to API response with per-form verb groups."""
        return cls(
            id=model.id,
            translation=model.translation,
            infinitive=Verb(
                verb=model.infinitive,
                example=model.infinitive_example,
                example_translation=model.infinitive_example_translation,
            ),
            past_simple=Verb(
                verb=model.past_simple,
                example=model.past_simple_example,
                example_translation=model.past_simple_example_translation,
            ),
            past_participle=Verb(
                verb=model.past_participle,
                example=model.past_participle_example,
                example_translation=model.past_participle_example_translation,
            ),
        )
