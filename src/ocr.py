from PIL import Image
from pytesseract import image_to_string, image_to_data, Output

def extract_text(image_path, language="fra"):
    image = Image.open(image_path)#.convert("L")  # Convert to grayscale
    text = image_to_string(image, lang=language, config="--psm 3")
    return text

def extract_data(image_path, language="fra"):
    image = Image.open(image_path)
    data = image_to_data(image, lang=language, output_type=Output.DICT)
    return data

def get_low_confidence_words(data, threshold=60):
    low_confidence_words = []
    for word, conf in zip(data['text'], data['conf']):
        if word.strip() and 0 <= int(conf) < threshold:  # Exclude empty words and invalid confidence values
            low_confidence_words.append((word, int(conf)))
    return low_confidence_words

def extract_text_with_confidence(image_path, language="fra", threshold=60):
    text = extract_text(image_path, language)
    data = extract_data(image_path, language)
    low_confidence_words = get_low_confidence_words(data, threshold)
    return text, low_confidence_words