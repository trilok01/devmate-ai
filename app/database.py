import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST"),
    "port": os.getenv("POSTGRES_PORT"),
    "database": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD")
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


if __name__ == "__main__":
    connection = get_connection()

    print("Successfully connected to PostgreSQL!")

    connection.close()