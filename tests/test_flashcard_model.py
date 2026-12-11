from pydantic import ValidationError
from src.flashcard_model import FlashcardModel
import pytest

def valid_flashcard_data():
    return {
        "language": "fr",
        "word": "la maison",
        "translation": "dom",
        "part_of_speech": "noun",
        "gender": "feminine",
        "example": "J'habite dans une grande maison."
    }


def test_create_flashcard():
    card = FlashcardModel(**valid_flashcard_data())

    assert card.language == "fr"
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert card.part_of_speech == "noun"
    assert card.gender == "feminine"

def test_missing_required_field():
    data = valid_flashcard_data()
    del data["translation"]

    with pytest.raises(ValidationError):
        FlashcardModel(**data)
        
def test_field_type_mismatch():
    data = valid_flashcard_data()
    data["language"] = 123
    
    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_extra_field_forbidden():
    data = valid_flashcard_data()
    data["extra_field"] = "not allowed"

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_empty_word_rejected():
    data = valid_flashcard_data()
    data["word"] = ""

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_whitespace_word_rejected():
    data = valid_flashcard_data()
    data["word"] = "    "

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_invalid_part_of_speech():
    data = valid_flashcard_data()
    data["part_of_speech"] = "not_a_part"

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_valid_gender():
    data = valid_flashcard_data()
    data["gender"] = "masculine"

    card = FlashcardModel(**data)

    assert card.gender == "masculine"

def test_gender_can_be_none():
    data = valid_flashcard_data()
    data["gender"] = None

    card = FlashcardModel(**data)

    assert card.gender is None

def test_string_null_rejected():
    data = valid_flashcard_data()
    data["gender"] = "null"

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_missing_gender_rejected():
    data = valid_flashcard_data()
    del data["gender"]

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_invalid_language_code():
    data = valid_flashcard_data()
    data["language"] = "fra"

    with pytest.raises(ValidationError):
        FlashcardModel(**data)

def test_empty_example_rejected():
    data = valid_flashcard_data()
    data["example"] = ""

    with pytest.raises(ValidationError):
        FlashcardModel(**data)