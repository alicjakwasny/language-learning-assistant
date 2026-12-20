from src.database import get_connection, create_flashcards_table
from src.pipeline import process_image
from src.cli import review_flashcards
from PIL import UnidentifiedImageError
from urllib.error import URLError
from json import JSONDecodeError

def main():
    connection = get_connection()
    try:
        create_flashcards_table(connection)
        image_path = input("Podaj ścieżkę do zdjęcia: ")
        flashcards, low_confidence_words = process_image(image_path, language='fra')
        if low_confidence_words:
            print('Ostrzeżenie: OCR mógł niepoprawnie rozpoznać następujące słowa:')
            for word, confidence in low_confidence_words:
                print(f'- {word} (confidence: {confidence})')
            
        review_flashcards(connection, flashcards)
    except FileNotFoundError:
        print("Nie znaleziono wskazanego pliku. Sprawdź ścieżkę i spróbuj ponownie.")
    except (JSONDecodeError, KeyError):         # Dziedziczy po ValueError
        print("Nieprawidłowa odpowiedź modelu językowego.")
    except ValueError:
        print("Nie udało się rozpoznać tekstu.")
    except UnidentifiedImageError:
        print("Plik nie jest prawidłowym obrazem.")
    except URLError:
        print("Błąd połączenia z modelem językowym.")
    except TimeoutError:
        print("Przekroczono maksymalny czas odpowiedzi modelu językowego.")
    finally:
        connection.close()

if __name__ == "__main__":
    main()