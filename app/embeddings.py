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

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

sentences = [
    # "I love programming.",
    # "I enjoy writing code.",
    # "The weather is very cold today.",
    # "I love programming.",
    # "Java is a programming language.",
    # "Python is a programming language.",
    # "I like eating pizza.",
    # "How do I fix a NullPointerException?",
    # "How can I resolve a null reference error?",
    "Hello",
    "Namaste",
    "Bonjour",
    "Hi",
]

embeddings = []

for sentence in sentences:
    vector = generate_embedding(sentence)
    embeddings.append(vector)

    print(f"\nSentence: {sentence}")
    print(f"Vector dimensions: {len(vector)}")
    print(f"First 5 values: {vector[:5]}")

print("\nSimilarity Results:")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        similarity = cosine_similarity(
            embeddings[i],
            embeddings[j]
        )

        print(
            f"\n'{sentences[i]}'"
            f"\n'{sentences[j]}'"
            f"\nSimilarity: {similarity:.4f}"
        )