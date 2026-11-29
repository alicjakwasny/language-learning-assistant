from pydantic import ValidationError
from src.flashcard_model import FlashcardModel
import pytest

def test_create_flashcard():
    card = FlashcardModel(
        language="French",
        word="la maison",
        translation="dom",
    )

    assert card.language == "French"
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert card.gender is None

def test_missing_required_field():
    with pytest.raises(ValidationError):
        card = FlashcardModel(
            language="French",
            word="la maison",
        )
        
def test_field_type_mismatch():
    with pytest.raises(ValidationError):
        card  = FlashcardModel(
            language=123,
            word="la maison",
            translation="dom"
        )

def test_extra_field_forbidden():
    with pytest.raises(ValidationError):
        card = FlashcardModel(
            language="French",
            word="la maison",
            translation="dom",
            extra_field="not allowed"
        )

def test_empty_word_rejected():
    with pytest.raises(ValidationError):
        card = FlashcardModel(
            language="French",
            word="",
            translation="dom"
        )

def test_whitespace_word_rejected():
    with pytest.raises(ValidationError):
        card = FlashcardModel(
            language="French",
            word="   ",
            translation="dom"
        )