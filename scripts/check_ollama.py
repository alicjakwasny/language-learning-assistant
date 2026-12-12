from src.ollama_client import generate_response

response = generate_response(
    prompt="Translate the French word 'santé' into Polish. Return only the translation."
)

print(response)