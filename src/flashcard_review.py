from src.flashcard_model import FlashcardModel
from src.database import add_flashcard

def accept_flashcard(connection, card: FlashcardModel):
    return add_flashcard(connection, card)

def edit_flashcard(card: FlashcardModel, edit: dict) -> FlashcardModel:
    card_dict = card.model_dump()

    for key, value in edit.items():
        card_dict[key] = value
        
    new_card = FlashcardModel.model_validate(card_dict)
    return new_card
    