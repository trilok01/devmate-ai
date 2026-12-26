import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:e2b"
TEMPERATURE = 0.7
SEED = 42

messages = [
    {
        "role": "system",
        "content": "You are DevMate, a helpful AI programming assistant."
    }
]


def ask_ai(prompt):
    messages.append({
        "role": "user",
        "content": prompt
    })
    
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": TEMPERATURE,
                "seed": SEED
            }
        }
    )

    result = response.json()
    answer = result["message"]["content"]

    messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer


if __name__ == "__main__":
    while True:
        prompt = input("\nYou: ")

        if prompt.lower() == "exit":
            break

        answer = ask_ai(prompt)
        print("\nDevMate:", answer)