def chunk_text(text, chunk_size=100, overlap=20):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

if __name__ == "__main__":

    document = """
        Java is a programming language.
        Java supports object-oriented programming.
        HashMap stores key-value pairs using hashing.
        PostgreSQL is a relational database.
        Redis is an in-memory data store.
        Spring Boot simplifies Java backend development.
    """
    chunks = chunk_text(document, chunk_size=100, overlap=20)
    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index + 1}:")
        print(chunk)