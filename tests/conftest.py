# Fixture for connection, used in multiple test files
import sqlite3
import pytest
from src.database import create_flashcards_table

@pytest.fixture
def connection(tmp_path):
    db_path = tmp_path / "test_flashcards.db"
    connection = sqlite3.connect(db_path)
    create_flashcards_table(connection)
    yield connection
    connection.close()