import pytest
from json import JSONDecodeError
from unittest.mock import patch, MagicMock
from urllib.error import URLError
from src.ollama_client import generate_response
from socket import timeout

def test_ollama_unavailable():
    with patch("src.ollama_client.urlopen", side_effect=URLError("Connection refused")):
        with pytest.raises(URLError):
            generate_response("prompt")

def test_ollama_timeout():
    with patch("src.ollama_client.urlopen", side_effect=timeout):
        with pytest.raises(timeout):
            generate_response("prompt")

def test_reading_response():
    response = b'{"response": "Bonjour"}'
    mock = MagicMock()
    mock.__enter__.return_value.read.return_value = response
    with patch("src.ollama_client.urlopen", return_value=mock):
        test_response = generate_response("prompt")
        assert test_response == "Bonjour"

def test_missing_response_key():
    response = b'{"unexpected": "value"}'
    mock = MagicMock()
    mock.__enter__.return_value.read.return_value = response
    with patch("src.ollama_client.urlopen", return_value=mock):
        with pytest.raises(KeyError):
            generate_response("prompt")

def test_invalid_json_response():
    response = b'not a json'
    mock = MagicMock()
    mock.__enter__.return_value.read.return_value = response
    with patch("src.ollama_client.urlopen", return_value=mock):
        with pytest.raises(JSONDecodeError):
            generate_response("prompt")

