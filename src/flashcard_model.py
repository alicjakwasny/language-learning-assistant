from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class FlashcardModel(BaseModel):
    model_config = ConfigDict(extra="forbid")   # odrzuć pola, które nie są zdefiniowane w modelu

    language: str = Field(pattern=r"^[a-z]{2}$")
    word: str
    translation: str
    part_of_speech: Literal[
        "noun",
        "verb",
        "adjective",
        "adverb",
        "pronoun",
        "determiner",
        "preposition",
        "conjunction",
        "interjection",
        "numeral",
        "particle",
        "phrase",
        ]
    
    gender: Literal[
        "masculine",
        "feminine",
        "neuter",
        ] | None

    example: str

    @field_validator("language", "word", "translation", "example")
    @classmethod
    def check_non_empty(cls, value: str):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value
