from src.flashcard import Flashcard

def test_flashcard_creation():
    card = Flashcard(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )

    assert card.language == "French"
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert card.part_of_speech == "noun"
    assert card.gender == "feminine"

def test_flashcard_optional_fields():
    card = Flashcard(
        language = "Korean",
        word = "집",
        translation = "dom"
    )

    assert card.language == "Korean"
    assert card.word == "집"
    assert card.translation == "dom"
    assert card.part_of_speech is None
    assert card.gender is None
    assert card.example is None

def test_flashcard_modification():
    card1 = Flashcard(
            language="French",
            word="la maison",
            translation="dom",
            part_of_speech="noun",
            gender="feminine",
            example="J'aime ma maison."
        )

    card2 = Flashcard(
            language = "Korean",
            word = "집",
            translation = "dom"
        )
    
    card1.word = "le chat"
    card2.translation = "domek"

    assert card1.word == "le chat"
    assert card2.translation == "domek"