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


def test_model_dump():       # flashcard to dict
    card = FlashcardModel(**valid_flashcard_data())

    card_dict = card.model_dump()

    assert isinstance(card_dict, dict)
    assert card_dict["language"] == "fr"
    assert card_dict["word"] == "la maison"
    assert card_dict["translation"] == "dom"
    assert card_dict["gender"] == "feminine"

def test_model_validate():
    card_dict = valid_flashcard_data()

    card = FlashcardModel.model_validate(card_dict)

    assert isinstance(card, FlashcardModel)
    assert card.word == "la maison"

def test_model_dump_json():
    card = FlashcardModel(**valid_flashcard_data())

    json_str = card.model_dump_json()

    assert isinstance(json_str, str)
    assert '"word":"la maison"' in json_str

def test_model_validate_json():
    card = FlashcardModel(**valid_flashcard_data())
    json_str = card.model_dump_json()

    card_converted = FlashcardModel.model_validate_json(json_str)

    assert isinstance(card_converted, FlashcardModel)
    assert card_converted.word == card.word

def test_flashcard_json_round_trip():
    card = FlashcardModel(**valid_flashcard_data())

    json_str = card.model_dump_json()
    card_converted = FlashcardModel.model_validate_json(json_str)

    assert card == card_converted

def test_flashcard_unicode():
    data = valid_flashcard_data()

    data["language"] = "ko"
    data["word"] = "집"
    data["translation"] = "dom"

    card = FlashcardModel(**data)

    json_str = card.model_dump_json()
    card_converted = FlashcardModel.model_validate_json(json_str)

    assert card == card_converted