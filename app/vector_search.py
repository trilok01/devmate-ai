from pgvector.psycopg2 import register_vector

from database import get_connection
from embeddings import generate_embedding


def search_documents(query, limit=3):
    query_embedding = generate_embedding(query)

    connection = get_connection()
    register_vector(connection)

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, content, embedding <=> %s AS distance
                FROM documents
                ORDER BY distance
                LIMIT %s;
                """,
                (query_embedding, limit)
            )

            results = cursor.fetchall()

            for document_id, content, distance in results:
                print(f"\nID: {document_id}")
                print(f"Content: {content}")
                print(f"Distance: {distance:.4f}")
                print(f"Similarity: {1 - distance:.4f}")

    finally:
        connection.close()


if __name__ == "__main__":
    while True:
        query = input("\nSearch: ")

        if query.lower() == "exit":
            break

        search_documents(query)