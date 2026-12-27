import requests
from pgvector.psycopg2 import register_vector
from database import get_connection

connection = get_connection()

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
    return response.json()["embeddings"][0]

def store_documents():
    register_vector(connection)

    try:
        with connection.cursor() as cursor:
            for document in documents:
                embedding = generate_embedding(document)
                cursor.execute(
                    """
                        INSERT INTO documents (content, embedding) VALUES (%s, %s)
                    """,
                    (document, embedding)
                )
        connection.commit()
        print(f"Inserted {len(documents)} documents.")
    finally:
        connection.close()

if __name__ == "__main__":
    store_documents()