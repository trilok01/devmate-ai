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

    prompt_tokens = result["prompt_eval_count"]
    generated_tokens = result["eval_count"]

    prompt_time = result["prompt_eval_duration"] / 1e9
    generation_time = result["eval_duration"] / 1e9
    total_time = result["total_duration"] / 1e9

    tokens_per_second = generated_tokens / generation_time

    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Generated tokens: {generated_tokens}")
    print(f"Prompt processing: {prompt_time:.2f}s")
    print(f"Generation time: {generation_time:.2f}s")
    print(f"Total inference time: {total_time:.2f}s")
    print(f"Generation speed: {tokens_per_second:.2f} tokens/sec")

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