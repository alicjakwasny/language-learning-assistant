from src.database import get_connection, add_flashcard, get_flashcards, update_flashcard_translation, delete_flashcard, create_flashcards_table
from src.flashcard_model import FlashcardModel
import pytest, sqlite3

@pytest.fixture
def connection(tmp_path):
    db_path = tmp_path / "test_flashcards.db"
    connection = sqlite3.connect(db_path)
    create_flashcards_table(connection)
    yield connection
    connection.close()

def create_test_table(connection):
    create_flashcards_table(connection)
    yield connection
    connection.close()

def test_add_flashcard(connection):
    card = FlashcardModel(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )
    flashcard_id = add_flashcard(connection, card)
    cards = get_flashcards(connection)
    assert cards[0].language == "French"
    assert cards[0].word == "la maison"
    assert cards[0].translation == "dom"
    assert cards[0].part_of_speech == "noun"
    assert cards[0].gender == "feminine"
    assert cards[0].example == "J'aime ma maison."

def test_update_flashcard(connection):
    card = FlashcardModel(
        language="French",
        word = "le chat",
        translation = "kot",
        part_of_speech = "noun",
        gender = "masculine",
        example = "Le chat est sur le toit."
    )
    flashcard_id = add_flashcard(connection, card)
    new_translation = "kotek"
    updated_rows = update_flashcard_translation(connection, flashcard_id, new_translation)
    assert updated_rows == 1  # Ensure one row was updated
    updated_cards = get_flashcards(connection)
    assert updated_cards[0].translation == new_translation  # Check if the translation was updated

def test_delete_flashcard(connection):
    card = FlashcardModel(
        language="French",
        word = "le chien",
        translation = "pies",
        part_of_speech = "noun",
        gender = "masculine",
        example = "Le chien est dans le jardin."
    )
    flashcard_id = add_flashcard(connection, card)
    deleted_rows = delete_flashcard(connection, flashcard_id)
    assert deleted_rows == 1  # Ensure one row was deleted

def test_update_wrong_flashcard(connection):
    card = FlashcardModel(
        language="French",
        word = "le chat",
        translation = "kot",
        part_of_speech = "noun",
        gender = "masculine",
        example = "Le chat est sur le toit."
    )
    flashcard_id = add_flashcard(connection, card)
    new_translation = "kotek"
    updated_rows = update_flashcard_translation(connection, flashcard_id+2, new_translation)
    assert updated_rows == 0  # Ensure no row was updated

def test_delete_wrong_flashcard(connection):
    card = FlashcardModel(
            language="French",
            word = "le chien",
            translation = "pies",
            part_of_speech = "noun",
            gender = "masculine",
            example = "Le chien est dans le jardin."
        )
    flashcard_id = add_flashcard(connection, card)
    deleted_rows = delete_flashcard(connection, flashcard_id+2)
    assert deleted_rows == 0  # Ensure no row was deleted