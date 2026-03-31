import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

FAST_MODEL = os.getenv("FAST_MODEL", "phi3")
QUALITY_MODEL = os.getenv("QUALITY_MODEL", "llama3")


def call_fast_model(prompt: str) -> str:
    return _call_ollama(prompt, FAST_MODEL)


def call_quality_model(prompt: str) -> str:
    return _call_ollama(prompt, QUALITY_MODEL)


def _call_ollama(prompt: str, model: str) -> str:
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/generate"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 1200,
            "temperature": 0.2,
            "top_p": 0.9,
            "num_ctx": 8192,  
        }
    }

    response = requests.post(url, json=payload, timeout=600)

    print("OLLAMA STATUS:", response.status_code)
    print("OLLAMA RAW RESPONSE:", response.text)

    response.raise_for_status()

    data = response.json()

    print("OLLAMA PARSED:", data)

    result = data.get("response", "")
    return result.strip() if result else ""

def call_mistral_model(prompt: str) -> str:
    api_key = os.getenv("MISTRAL_API_KEY")

    if not api_key:
        raise RuntimeError("MISTRAL_API_KEY not set")

    url = "https://api.mistral.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "mistral-small-latest",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": 900
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    data = response.json()

    return data["choices"][0]["message"]["content"]