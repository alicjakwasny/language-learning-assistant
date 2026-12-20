from unittest.mock import patch, MagicMock
from main import main
from PIL import UnidentifiedImageError
from urllib.error import URLError
from json import JSONDecodeError

def test_main_closes_connection_on_file_not_found(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=FileNotFoundError):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Nie znaleziono wskazanego pliku. Sprawdź ścieżkę i spróbuj ponownie." in captured.out

def test_main_closes_connection_on_value_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=ValueError):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Nie udało się rozpoznać tekstu." in captured.out

def test_main_closes_connection_on_unidentified_image_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=UnidentifiedImageError):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Plik nie jest prawidłowym obrazem." in captured.out

def test_main_closes_connection_url_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=URLError("Connection refused")):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Błąd połączenia z modelem językowym." in captured.out

def test_main_closes_connection_on_timeout_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=TimeoutError):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Przekroczono maksymalny czas odpowiedzi modelu językowego." in captured.out

def test_main_closes_connection_on_jsondecode_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=JSONDecodeError("Invalid JSON", "not json", 0)):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Nieprawidłowa odpowiedź modelu językowego." in captured.out

def test_main_closes_connection_on_key_error(capsys):
    mock_connection = MagicMock()
    with patch("main.get_connection", return_value=mock_connection), patch("main.process_image", side_effect=KeyError("response")):
        with patch("builtins.input", return_value="idonotexist"):
            main()
    captured = capsys.readouterr()
    mock_connection.close.assert_called_once()
    assert "Nieprawidłowa odpowiedź modelu językowego." in captured.out