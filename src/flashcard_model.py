from pydantic import BaseModel, ConfigDict, field_validator

class FlashcardModel(BaseModel):
    model_config = ConfigDict(extra="forbid")   # odrzuć pola, które nie są zdefiniowane w modelu

    language: str
    word: str
    translation: str
    part_of_speech: str|None = None
    gender: str|None = None
    example: str|None = None

    @field_validator("language", "word", "translation")
    def check_non_empty(cls, value: str):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value
