import sqlite3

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


if __name__=="__main__":
    connection = get_connection()
    print(connection)
    create_flashcards_table(connection)
    cursor = connection.execute("PRAGMA table_info(flashcards)")
    columns = cursor.fetchall()
    print(columns)
    connection.close()