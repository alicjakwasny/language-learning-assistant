from pydantic import BaseModel, ConfigDict

class FlashcardModel(BaseModel):
    model_config = ConfigDict(extra="forbid")   # odrzuć pola, które nie są zdefiniowane w modelu

    language: str
    word: str
    translation: str
    part_of_speech: str|None = None
    gender: str|None = None
    example: str|None = None
