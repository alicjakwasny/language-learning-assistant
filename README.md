# Language Learning Assistant

[![Run tests](https://github.com/alicjakwasny/language-learning-assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/alicjakwasny/language-learning-assistant/actions/workflows/tests.yml)

A local, AI-powered application that converts photos of language-learning materials into editable flashcards. It combines OCR, large language models and structured data validation to automate vocabulary extraction while keeping the user in control of the final result.

## Features

- **OCR-based text extraction** – extracts text from images of language-learning materials using Tesseract OCR.
- **AI-powered flashcard generation** – uses a locally running language model through Ollama to identify useful vocabulary and generate translations.
- **Structured data validation** – validates generated flashcards using Pydantic models.
- **Human-in-the-loop review** – allows users to review, edit, accept or reject generated flashcards before saving them.
- **Persistent storage** – stores accepted flashcards in a local SQLite database.
- **OCR confidence warnings** – highlights words that may have been incorrectly recognized during text extraction.

## Tech Stack

**Programming Language**
- Python

**Libraries**
- Pillow – image processing
- pytesseract – Python interface for Tesseract OCR
- Pydantic – data validation and modelling

**AI and Local Inference**
- Ollama – running large language models locally
- Gemma 3 4B – local language model used for flashcard generation

**Database**
- SQLite

**Testing**
- pytest – automated testing

## Requirements

- Python 3.14.4 (tested)
- [Ollama](https://ollama.com/) installed and running
- Tesseract OCR installed
- Gemma 3 4B model downloaded through Ollama

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/alicjakwasny/language-learning-assistant.git
cd language-learning-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Tesseract OCR

On Ubuntu/Debian:

```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-fra
```

### 6. Install Ollama

Download and install Ollama following the instructions on the [official website](https://ollama.com/).

### 7. Download the language model

```bash
ollama pull gemma3:4b
```

Make sure Ollama is running before launching the application.

## Usage

After completing the installation, run the application from the project directory:

```bash
python main.py
```

When prompted, provide the path to an image containing language-learning material.

The application will:
1. Extract text from the image using OCR.
2. Generate vocabulary flashcards using a local language model.
3. Display OCR confidence warnings when necessary.
4. Allow you to review, edit, accept or reject generated flashcards.
5. Save accepted flashcards to a local SQLite database.


## Testing

The project uses pytest for automated testing.

To run the test suite:

```bash
pytest -v
```

The tests cover:
- Flashcard data validation
- OCR text extraction
- Flashcard generation and JSON parsing
- Database operations
- Flashcard review workflow
- Application error handling

## Project Structure

```text
language-learning-assistant/
├── data/                   # Local database and image data
├── docs/                   # Project documentation
├── scripts/                # Utility scripts
├── src/                    # Application source code
│   └── prompts/            # LLM prompts
├── tests/                  # Automated tests
├── .github/
│   └── workflows/          # GitHub Actions workflows
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── pytest.ini              # Pytest configuration
├── README.md
└── LICENSE
```

## Architecture

The application is organized into separate modules, each responsible for a specific part of the workflow:

- **OCR (`ocr.py`)** – extracts text from images and evaluates recognition confidence.
- **Flashcard extraction (`flashcard_extractor.py`)** – communicates with the local language model and converts extracted text into structured flashcard data.
- **Data validation (`flashcard_model.py`)** – defines and validates the flashcard data structure using Pydantic.
- **Database (`database.py`)** – handles SQLite operations and flashcard persistence.
- **Review (`flashcard_review.py`, `cli.py`)** – provides an interactive workflow for reviewing, editing and accepting generated flashcards.
- **Pipeline (`pipeline.py`)** – connects OCR and flashcard extraction into a single processing workflow.
- **Application entry point (`main.py`)** – initializes the application and coordinates the main workflow.

## Future Improvements

- **Flashcard learning system** – spaced repetition, active recall and learning progress tracking.
- **Handwriting recognition** – support for extracting vocabulary from handwritten notes.
- **Cloud-based LLM integration** – optional support for externally hosted language models and API-based inference, alongside local models.
- **Multilingual support** – improved support for different source and target languages.
- **Advanced image processing** – preprocessing techniques to improve OCR accuracy.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
