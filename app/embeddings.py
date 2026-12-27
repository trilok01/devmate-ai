import requests
import numpy as np

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"

def generate_embedding(text):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "input": text
        }
    )

    response.raise_for_status()
    result = response.json()
    return np.array(result["embeddings"][0])