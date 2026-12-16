import pytest
from unittest.mock import patch
from src.flashcard_model import FlashcardModel
from src.cli import display_flashcard, get_user_action, get_flashcard_edit, review_flashcards
from src.database import get_flashcards

def valid_flashcard_data():
    return {
        "language": "fr",
        "word": "la maison",
        "translation": "dom",
        "part_of_speech": "noun",
        "gender": "feminine",
        "example": "J'habite dans une grande maison."
    }

def test_display_flashcard(capsys):
    card = FlashcardModel(**valid_flashcard_data())
    display_flashcard(card)
    captured = capsys.readouterr()
    assert 'JĘZYK: FR' in captured.out
    assert 'SŁOWO: la maison' in captured.out
    assert 'TŁUMACZENIE: dom' in captured.out
    assert 'CZĘŚĆ MOWY: noun' in captured.out
    assert 'RODZAJ: feminine' in captured.out
    assert "PRZYKŁAD: J'habite dans une grande maison." in captured.out

@pytest.mark.parametrize("expected", ["A", "E", "O", "W"])
def test_user_action(expected):
    with patch("builtins.input", return_value=expected):
        ans = get_user_action()
        assert ans == expected

def test_user_action_invalid_input(capsys):
    with patch("builtins.input", side_effect=["X", "A"]):
        ans = get_user_action()
        captured = capsys.readouterr()
        assert "Nieprawidłowa opcja. Spróbuj ponownie." in captured.out
        assert ans == "A"

def test_flashcard_edit(capsys):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", side_effect=["word", "la voiture", "T"]):
        new_card = get_flashcard_edit(card)
    assert new_card.word == "la voiture"
    assert card.word == "la maison"

def test_flashcard_edit_invalid_field(capsys):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", side_effect=["słowo", "word", "la voiture", "T"]):
        new_card = get_flashcard_edit(card)
        captured = capsys.readouterr()
        assert "Niepoprawne dane. Spróbuj ponownie." in captured.out
        assert new_card.word == "la voiture"
        assert card.word == "la maison"

def test_flashcard_edit_invalid_value(capsys):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", side_effect=["gender", "unknown", "gender", "masculine", "T"]):
        new_card = get_flashcard_edit(card)
        captured = capsys.readouterr()
        assert "Niepoprawne dane. Spróbuj ponownie." in captured.out
        assert new_card.gender == "masculine"
        assert card.gender == "feminine"

def test_flashcad_edit_multimple_fields():
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", side_effect=["word", "la voiture", "N", "translation", "samochód", "T"]):
        new_card = get_flashcard_edit(card)
    assert card.word == "la maison"
    assert card.translation == "dom"
    assert new_card.word == "la voiture"
    assert new_card.translation == "samochód"

def test_review_flashcards_accept(connection):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", return_value="A"):
        review_flashcards(connection, [card])
    saved_cards = get_flashcards(connection)
    assert saved_cards == [card]

def test_review_flashcards_discard(connection):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", return_value="O"):
        review_flashcards(connection, [card])
    saved_cards = get_flashcards(connection)
    assert saved_cards == []

def test_review_flashcards_edit(connection):
    card = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", side_effect=["E", "word", "la voiture", "T", "A"]):
        review_flashcards(connection, [card])
    saved_cards = get_flashcards(connection)
    assert saved_cards[0].word == "la voiture"
    assert saved_cards[0].translation == "dom"
    assert card.word == "la maison"

def test_review_flashcards_exit(capsys, connection):
    card1 = FlashcardModel(**valid_flashcard_data())
    card2 = FlashcardModel(**valid_flashcard_data())
    with patch("builtins.input", return_value="W"):
        review_flashcards(connection, [card1, card2])
        captured = capsys.readouterr()
    saved_cards = get_flashcards(connection)
    assert saved_cards == []
    assert captured.out.count("---------------------------------") == 2
