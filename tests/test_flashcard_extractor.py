from src.flashcard_extractor import FlashcardModel, clean_json_response, normalize_flashcard_data, parse_flashcards
import pytest, json

def test_clean_json_response_removes_markdown():
    response = response = '''```json
{"language": "fr", "word": "santé"}
```'''

    result = clean_json_response(response)

    assert result == '{"language": "fr", "word": "santé"}'

def test_normalize_gender_string_null():
    data = {"gender": "null"}

    result = normalize_flashcard_data(data)

    assert result["gender"] is None

def test_normalize_gender_preserves_valid_value():
    data = {"gender": "feminine"}

    result = normalize_flashcard_data(data)

    assert result["gender"] == "feminine"

def test_parse_flashcards_returns_flashcard_models():
    response = """
    [
        {
            "language": "fr",
            "word": "la santé",
            "translation": "zdrowie",
            "part_of_speech": "noun",
            "gender": "feminine",
            "example": "La santé est importante."
        }
    ]
    """

    result = parse_flashcards(response)

    assert len(result) == 1
    assert isinstance(result[0], FlashcardModel)
    assert result[0].word == "la santé"

def test_parse_flashcards_skips_invalid_cards():
    response = """
    [
        {
            "language": "fr",
            "word": "",
            "translation": "chory",
            "part_of_speech": "adjective",
            "gender": null,
            "example": "Je suis malade."
        },
        {
            "language": "fr",
            "word": "la santé",
            "translation": "zdrowie",
            "part_of_speech": "noun",
            "gender": "feminine",
            "example": "La santé est importante."
        }
    ]
    """

    result = parse_flashcards(response)

    assert len(result) == 1
    assert result[0].word == "la santé"

def test_parse_flashcards_handles_markdown_code_block():
    response = """```json
    [
        {
            "language": "fr",
            "word": "la santé",
            "translation": "zdrowie",
            "part_of_speech": "noun",
            "gender": "feminine",
            "example": "La santé est importante."
        }
    ]
    ```"""

    result = parse_flashcards(response)

    assert len(result) == 1
    assert result[0].word == "la santé"

def test_parse_flashcards_raises_error_for_invalid_json():
    response = "This is not valid JSON"

    with pytest.raises(json.JSONDecodeError):
        parse_flashcards(response)