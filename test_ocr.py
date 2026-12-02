from src.ocr import extract_text_with_confidence

text, low_confidence_words = extract_text_with_confidence('./data/uploads/sante.jpg')

print(text)
print(low_confidence_words)