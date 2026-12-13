from src.flashcard_model import FlashcardModel
from src.flashcard_review import accept_flashcard, edit_flashcard
from src.database import create_flashcards_table, get_flashcards
import pytest, sqlite3
from pydantic import ValidationError

@pytest.fixture
def connection(tmp_path):
    db_path = tmp_path / "test_flashcards.db"
    connection = sqlite3.connect(db_path)
    create_flashcards_table(connection)
    yield connection
    connection.close()

def valid_flashcard_data():
    return {
        "language": "fr",
        "word": "la maison",
        "translation": "dom",
        "part_of_speech": "noun",
        "gender": "feminine",
        "example": "J'habite dans une grande maison."
    }

def test_accept_flashcard(connection):
    card = FlashcardModel(**valid_flashcard_data())
    card_id = accept_flashcard(connection, card)

    cards = get_flashcards(connection)
    saved_card = cards[0]
    assert card_id == 1
    assert saved_card.language == "fr"
    assert saved_card.word == "la maison"
    assert saved_card.translation == "dom"
    assert saved_card.part_of_speech == "noun"
    assert saved_card.gender == "feminine"
    assert saved_card.example == "J'habite dans une grande maison."


def test_edit_flashcard():
    card = FlashcardModel.model_validate(valid_flashcard_data())
    edit = {"translation": "dom, miejsce zamieszkania"}

    edited_card = edit_flashcard(card, edit)

    assert edited_card.translation == "dom, miejsce zamieszkania"
    assert card.translation == "dom"

def test_edit_validation():
    card = FlashcardModel(**valid_flashcard_data())
    edit = {"gender": "unknown"}

    with pytest.raises(ValidationError):
        edit_flashcard(card, edit)