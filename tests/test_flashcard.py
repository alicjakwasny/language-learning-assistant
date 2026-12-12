from src.flashcard_model import FlashcardModel

def valid_flashcard_data():
    return {
        "language": "fr",
        "word": "la maison",
        "translation": "dom",
        "part_of_speech": "noun",
        "gender": "feminine",
        "example": "J'aime ma maison."
    }

def test_flashcard_creation():
    card = FlashcardModel(**valid_flashcard_data())

    assert card.language == "fr"
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert card.part_of_speech == "noun"
    assert card.gender == "feminine"
    assert card.example == "J'aime ma maison."

def test_flashcard_none_gender():
    data = valid_flashcard_data()
    data["part_of_speech"] = "adjective"
    data["gender"] = None

    card = FlashcardModel(**data)

    assert card.gender is None

def test_flashcard_modification():
    card = FlashcardModel(**valid_flashcard_data())

    card.word = "le chat"
    card.translation = "kot"

    assert card.word == "le chat"
    assert card.translation == "kot"