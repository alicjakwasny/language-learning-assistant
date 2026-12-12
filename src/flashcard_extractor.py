import json
from src.flashcard_model import FlashcardModel
from pathlib import Path
from src.ollama_client import generate_response
from pydantic import ValidationError

PROMPT_PATH = Path(__file__).parent / "prompts" / "flashcard_extraction.txt"

def load_prompt(text: str) -> str:
    prompt_template = PROMPT_PATH.read_text(encoding="utf-8")

    return prompt_template.replace("{{TEXT}}", text)

def extract_flashcards(text: str) -> str:
    prompt = load_prompt(text)
    response = generate_response(prompt)

    return response

def clean_json_response(response: str) -> str:
    response = response.strip()

    response = response.removeprefix("```json")
    response = response.removeprefix("```")
    response = response.removesuffix("```")

    return response.strip()

def normalize_flashcard_data(data: dict) -> dict:
    if data.get("gender") == "null":
        data["gender"] = None

    return data

def parse_flashcards(response: str) -> list[FlashcardModel]:
    cleaned_response = clean_json_response(response)

    data = json.loads(cleaned_response)

    flashcards = []

    for item in data:
        try:
            normalized_item = normalize_flashcard_data(item)
            card = FlashcardModel.model_validate(normalized_item)
            flashcards.append(card)
        except ValidationError as error:
            print(f"Niepoprawna fiszka: {item}")
            print(f"Szczegóły błędu: {error}")

    return flashcards