import json
import pytest
from src.pipeline import process_text, process_image
from unittest.mock import patch
from src.flashcard_model import FlashcardModel

def mock_llm(text):
    response = [
        {
            "language": "fr",
            "word": "la santé",
            "translation": "zdrowie",
            "part_of_speech": "noun",
            "gender": "feminine",
            "example": "La santé est importante."
        }
    ]
    return json.dumps(response)


def test_process_text():
    text = "La santé est importante."

    with patch("src.pipeline.extract_flashcards", side_effect=mock_llm) as mock_extract:
        flashcards = process_text(text)
        mock_extract.assert_called_once_with(text)

        assert len(flashcards) == 1
        assert flashcards[0].word == "la santé"
        assert flashcards[0].translation == "zdrowie"
        assert flashcards[0].part_of_speech == "noun"
        assert flashcards[0].gender == "feminine"
        assert flashcards[0].example == "La santé est importante."

def test_process_image():
    img_path = "/data/uploads/sante.jpg"

    ocr_text = "La santé est importante."
    low_confidence_words = [("importante", 45)]

    expected_flashcards = [
        FlashcardModel(
                language="fr",
                word="la santé",
                translation="zdrowie",
                part_of_speech="noun",
                gender="feminine",
                example="La santé est importante."
            )
        ]

    with patch("src.pipeline.extract_text_with_confidence", return_value=(ocr_text, low_confidence_words)) as mock_ocr:
        with patch("src.pipeline.process_text", return_value=expected_flashcards) as mock_text:
            flashcards, low_confidence = process_image(img_path)

            mock_ocr.assert_called_once_with(img_path, language="fra", threshold=60)
            mock_text.assert_called_once_with(ocr_text)
            
            assert len(flashcards) == 1
            assert flashcards[0].word == "la santé"
            assert flashcards[0].translation == "zdrowie"
            assert flashcards[0].part_of_speech == "noun"
            assert flashcards[0].gender == "feminine"
            assert flashcards[0].example == "La santé est importante."
            assert low_confidence == low_confidence_words

def test_process_image_empty_text():
    img_path = "/data/uploads/sante.jpg"
    
    ocr_text = ""
    low_confidence_words = []
    
    with patch("src.pipeline.extract_text_with_confidence", return_value=(ocr_text, low_confidence_words)):
        with patch("src.pipeline.process_text") as mock_process_text:
            with pytest.raises(ValueError):
                process_image(img_path)
                
            mock_process_text.assert_not_called()

def test_process_image_nonexistent_file():
    img_path = "idonotexist.jpg"
    with patch("src.pipeline.process_text") as mock_process_text:
        with pytest.raises(FileNotFoundError):
            process_image(img_path)
        mock_process_text.assert_not_called()
    