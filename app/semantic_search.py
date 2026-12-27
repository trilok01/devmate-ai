import requests
import numpy as np

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"

documents = [
    "Java is an object-oriented programming language.",
    "Python is widely used for machine learning.",
    "Spring Boot helps build Java backend applications.",
    "PostgreSQL is a relational database.",
    "Redis is an in-memory data store.",
    "Docker is used for containerization.",
    "Kubernetes manages containerized applications.",
    "NullPointerException occurs when accessing a null reference.",
    "Kafka is a distributed event streaming platform."
]

def generate_embedding(text):
    response = requests.post(
        OLLAMA_URL,
            json={
            "model": MODEL,
            "input": text
        }
    )

    response.raise_for_status()
    return np.array(response.json()["embeddings"][0])

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

document_embeddings = []

for document in documents:
    embedding = generate_embedding(document)
    document_embeddings.append(embedding)

def search(query, top_k=3):
    query_embedding = generate_embedding(query)

    results = []
    for document, document_embedding in zip(documents, document_embeddings):
        score = cosine_similarity(query_embedding, document_embedding)
        results.append((document, score))

    results.sort(key=lambda item: item[1], reverse=True)
    return results[:top_k]

if __name__ == "__main__":
    while True:
        query = input("\nSearch: ")
        if query.lower() == "exit":
            break

        results = search(query)
        print("\nMost relevant documents:")

        for document, score in results:
            print(f"\nScore: {score:.4f}")
            print(f"Document: {document}")