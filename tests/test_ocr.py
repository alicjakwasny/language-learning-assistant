from src.ocr import get_low_confidence_words, extract_text_with_confidence
from unittest.mock import patch

def test_ocr():
    data = {
        "text": ["Bonjour", "", "malade", "maison", "???"],
        "conf": [95, -1, 40, 60, 25]
    }
    low_confidence_words = get_low_confidence_words(data, threshold=60)

    assert low_confidence_words == [("malade", 40), ("???", 25)]

def test_extract_text_with_confidence():
    with patch("src.ocr.extract_text") as mock_extract:
        with patch("src.ocr.extract_data") as mock_data:
            mock_extract.return_value = "Bonjour tout le monde."
            mock_data.return_value = {"text": ["Bonjour", "tout", "le", "monde."],
                                      "conf": [95, 90, 85, 40]}
            text, low_confidence_words = extract_text_with_confidence("fake_image.jpg")
            mock_extract.assert_called_once_with("fake_image.jpg", "fra")
            mock_data.assert_called_once_with("fake_image.jpg", "fra")
            assert text == "Bonjour tout le monde."
            assert low_confidence_words == [("monde.", 40)]
