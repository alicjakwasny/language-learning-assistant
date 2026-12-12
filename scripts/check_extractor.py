from src.flashcard_extractor import extract_flashcards, parse_flashcards

text = """
La santé est importante.
Une alimentation équilibrée donne de l'énergie.
"""

response = extract_flashcards(text)

print(response)

print("\nParsowanie i walidacja:")

flashcards = parse_flashcards(response)

for card in flashcards:
    print(card.model_dump())