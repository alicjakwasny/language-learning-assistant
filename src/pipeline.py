from src.ocr import extract_text_with_confidence
from src.flashcard_extractor import extract_flashcards, parse_flashcards
from src.flashcard_model import FlashcardModel

def process_text(text: str) -> list[FlashcardModel]:
    response = extract_flashcards(text)
    flashcards = parse_flashcards(response)
    return flashcards

def process_image(img_path, language="fra", threshold=60):
    text, low_confidence_words = extract_text_with_confidence(img_path, language=language, threshold=threshold)
    if not text.strip():
        raise ValueError("OCR nie rozpoznał żadnego tekstu na obrazie.")
    flashcards = process_text(text)
    return flashcards, low_confidence_words
