from src.flashcard import Flashcard
from src.flashcard_json import (
    flashcard_to_dict,
    dict_to_flashcard,
    flashcard_to_json,
    json_to_flashcard,
)

def test_flashcard_to_dict():
    card = Flashcard(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )

    card_dict = flashcard_to_dict(card)

    assert isinstance(card_dict, dict)
    assert card_dict["language"] == "French"
    assert card_dict["word"] == "la maison"
    assert card_dict["translation"] == "dom"
    assert card_dict["gender"] == "feminine"


def test_dict_to_flashcard():
    card_dict = {"language": "French",
                 "word": "la maison",
                 "translation": "dom",
                 "part_of_speech": "noun",
                 "gender": "feminine",
                 "example": "J'aime ma maison."}

    card = dict_to_flashcard(card_dict)

    assert isinstance(card, Flashcard)
    assert card.language == "French"
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert card.gender == "feminine"
    card.example == "J'aime ma maison."


def test_dict_flashcard_dict():
    card_dict = {"language": "French",
                 "word": "la maison",
                 "translation": "dom",
                 "part_of_speech": "noun",
                 "gender": "feminine",
                 "example": "J'aime ma maison."}

    card = dict_to_flashcard(card_dict)
    card_dict_converted = flashcard_to_dict(card)

    assert card_dict == card_dict_converted

def test_flashcard_json_conversion():
    card = Flashcard(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )

    json_str = flashcard_to_json(card)

    assert isinstance(json_str, str)

def test_json_flashcard_conversion():
    json_str = '{"language": "French", "word": "la maison", "translation": "dom"}'

    card = json_to_flashcard(json_str)
    
    assert isinstance(card, Flashcard)

def test_flashcard_json_round_trip():
    card = Flashcard(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )

    json_str = flashcard_to_json(card)
    card_converted = json_to_flashcard(json_str)

    assert card.language == card_converted.language
    assert card.word == card_converted.word
    assert card.translation == card_converted.translation
    assert card.part_of_speech == card_converted.part_of_speech
    assert card.gender == card_converted.gender
    assert card.example == card_converted.example

def test_flashcard_unicode():
    card = Flashcard(
        language = "Korean",
        word = "집",
        translation = "dom"
    )

    json_str = flashcard_to_json(card)
    card_converted = json_to_flashcard(json_str)

    assert card.language == card_converted.language
    assert card.word == card_converted.word
    assert card.translation == card_converted.translation
