import sqlite3
from src.flashcard_model import FlashcardModel

def get_connection():
    return sqlite3.connect("data/flashcards.db")

def create_flashcards_table(connection):
    table_format="""flashcards (
    id INTEGER PRIMARY KEY,
    language TEXT NOT NULL,
    word TEXT NOT NULL,
    translation TEXT NOT NULL,
    part_of_speech TEXT,
    gender TEXT,
    example TEXT
    )"""
    command = f"CREATE TABLE IF NOT EXISTS {table_format}"
    connection.execute(command)
    connection.commit()

def add_flashcard(connection, card: FlashcardModel):
    values = card.model_dump()
    command = """INSERT INTO flashcards (language, word, translation, part_of_speech, gender, example)
    VALUES (?, ?, ?, ?, ?, ?)"""
    cursor = connection.execute(command, (values["language"], values["word"], values["translation"], values["part_of_speech"], values["gender"], values["example"]))
    connection.commit()
    return cursor.lastrowid  # Return the ID of the newly inserted flashcard

def get_flashcards(connection):
    command = """SELECT * FROM flashcards"""
    cursor = connection.execute(command) 
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    cards = []
    for row in rows:
        card_dict = dict(zip(columns, row))
        card_dict.pop("id") # remove the id field from the dictionary before creating a FlashcardModel instance
        card = FlashcardModel.model_validate(card_dict) # create a FlashcardModel instance from the dictionary
        cards.append(card)

    return cards

def update_flashcard_translation(connection, flashcard_id, new_translation):
    command = """UPDATE flashcards
    SET translation = ?
    WHERE id = ?"""
    cursor = connection.execute(command, (new_translation, flashcard_id))
    connection.commit()
    return cursor.rowcount  # Return the number of rows updated

def delete_flashcard(connection, flashcard_id):
    command = """DELETE FROM flashcards
    WHERE id = ?"""
    cursor = connection.execute(command, (flashcard_id,))
    connection.commit()
    return cursor.rowcount

if __name__=="__main__":
    connection = get_connection()

    """
    create_flashcards_table(connection)
    cursor = connection.execute("PRAGMA table_info(flashcards)")
    columns = cursor.fetchall()
    print(columns)
    

    flashcard = FlashcardModel(language="French", word="Bonjour", translation="Hello", part_of_speech="interjection", gender=None, example="Bonjour, comment ça va?")
    add_flashcard(connection, flashcard)

    """
    

    cards = get_flashcards(connection)
    for card in cards:
        print(card)
        print(type(card))

    new_translation = "Hi!"
    flashcard_id = 3  # Replace with the actual ID of the flashcard you
    updated_rows = update_flashcard_translation(connection, flashcard_id, new_translation)
    print(f"Updated {updated_rows} row(s) for flashcard ID {flashcard_id}.")

    connection.close()