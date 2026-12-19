from src.flashcard_model import FlashcardModel
from src.flashcard_review import accept_flashcard, edit_flashcard
from pydantic import ValidationError

def display_flashcard(card: FlashcardModel):
    print(f'---------------------------------')
    print(f'JĘZYK: {card.language.upper()}')
    print(f'SŁOWO: {card.word}')
    print(f'TŁUMACZENIE: {card.translation}')
    print(f'CZĘŚĆ MOWY: {card.part_of_speech}')
    print(f'RODZAJ: {card.gender}')
    print(f'PRZYKŁAD: {card.example}')
    print(f'---------------------------------')

def get_user_action():
    while True:
        print('[A]kceptuj / [E]dytuj / [O]drzuć / [W]yjdź')
        ans = input().strip().upper()

        if ans in ("A", "E", "O", "W"):
            return ans

        print("Nieprawidłowa opcja. Spróbuj ponownie.")

def get_flashcard_edit(card: FlashcardModel):
    new_card = card

    editable_fields = {
        "1": "word",
        "2": "translation",
        "3": "part_of_speech",
        "4": "gender",
        "5": "example"
    }

    while True:
        print('Które pole chcesz zmienić?\n[1] Słowo\n[2] Tłumaczenie\n[3] Część mowy\n[4] Rodzaj gramatyczny\n[5] Przykład\n')
        field = input().strip().lower()
        if field not in editable_fields:
            print("Niepoprawne dane. Spróbuj ponownie.")
            continue
        field = editable_fields[field]
        print('Podaj nową wartość:')
        value = input().strip()
        try:
            new_card = edit_flashcard(new_card, {field: value})
        except ValidationError as error:
            print("Niepoprawne dane. Spróbuj ponownie.")
            print(error)
            continue

        while True:
            print('Koniec? [T]ak / [N]ie')
            ans = input().strip().upper()
            if ans == "T":
                return new_card
            elif ans == "N":
                break
            else:
                print("Nieprawidłowa opcja. Spróbuj ponownie.")

def review_flashcards(connection, flashcards):
    for flashcard in flashcards:
        while True:
            display_flashcard(flashcard)
            ans = get_user_action()

            if ans == "A":
                accept_flashcard(connection, flashcard)
                break
            elif ans == "E":
                new_flashcard = get_flashcard_edit(flashcard)
                flashcard = new_flashcard
            elif ans == "O":
                break
            else:
                return