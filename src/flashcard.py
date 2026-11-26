from dataclasses import dataclass

@dataclass
class Flashcard:
    language: str
    word: str
    translation: str
    part_of_speech: str | None = None
    gender: str | None = None
    example: str | None = None

if __name__ == "__main__":
    card = Flashcard(
        language="French",
        word="la maison",
        translation="dom",
        part_of_speech="noun",
        gender="feminine",
        example="J'aime ma maison."
    )

    card2 = Flashcard(
        language="Spanish",
        word="el gato",
        translation="cat",
    )

    print(card2)