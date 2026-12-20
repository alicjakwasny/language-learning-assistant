import json
from urllib.request import Request, urlopen

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_response(prompt: str, model:str = "gemma3:4b") -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

        return result["response"]