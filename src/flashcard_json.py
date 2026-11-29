import json
from dataclasses import asdict
from src.flashcard import Flashcard

def flashcard_to_dict(card: Flashcard) -> dict:
    # can be replaced with pydantic's model_dump() method
    return asdict(card)

def dict_to_flashcard(data: dict) -> Flashcard:
    # can be replaced with pydantic's model_validate() method
    return Flashcard(**data)

def flashcard_to_json(card: Flashcard) -> str:
    # can be replaced with pydantic's model_dump_json() method
    card_dict = flashcard_to_dict(card)
    return json.dumps(card_dict, ensure_ascii=False)

def json_to_flashcard(json_str: str) -> Flashcard:
    # can be replaced with pydantic's model_validate_json() method
    card_dict = json.loads(json_str)
    return dict_to_flashcard(card_dict)