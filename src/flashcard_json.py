import json
from dataclasses import asdict
from src.flashcard import Flashcard

def flashcard_to_dict(card: Flashcard) -> dict:
    return asdict(card)

def dict_to_flashcard(data: dict) -> Flashcard:
    return Flashcard(**data)

def flashcard_to_json(card: Flashcard) -> str:
    card_dict = flashcard_to_dict(card)
    return json.dumps(card_dict, ensure_ascii=False)

def json_to_flashcard(json_str: str) -> Flashcard:
    card_dict = json.loads(json_str)
    return dict_to_flashcard(card_dict)