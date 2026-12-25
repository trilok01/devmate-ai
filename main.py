import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma4:e2b"


def ask_ai(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()

    return response.json()["response"]


if __name__ == "__main__":
    while True:
        prompt = input("\nYou: ")

        if prompt.lower() == "exit":
            break

        answer = ask_ai(prompt)
        print("\nAI:", answer)