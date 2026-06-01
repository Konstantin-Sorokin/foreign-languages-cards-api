from pydantic import BaseModel


class TranslationCardCreate(BaseModel):
    original: str
    translation: str

    example: str = ""
    example_translation: str = ""

    pack_id: int | None = None


class TranslationCardRead(BaseModel):
    id: int
    original: str
    translation: str

    example: str
    example_translation: str


class IrregularVerbCardRead(BaseModel):
    id: int

    v_1: str
    v_2: str
    v_3: str
    translation: str

    v_1_example: str
    v_2_example: str
    v_3_example: str

    v_1_example_translation: str
    v_2_example_translation: str
    v_3_example_translation: str
