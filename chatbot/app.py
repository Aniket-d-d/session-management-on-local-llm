import requests
from datetime import datetime

LLM_API_URL = "http://llm-server:8080/v1/chat/completions"

print("=" * 50)
print("       Local LLM Chatbot")
print("=" * 50)
print("Type 'exit' to quit.\n")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"file_{timestamp}.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Session Start\n")

chat = []

while True:
    try:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            with open(filename, "a", encoding="utf-8") as f:
                f.write("\nSession End\n")
            break

        if not user_input:
            continue

        chat.append({"role": "user", "content": user_input})

        payload = {
            "messages": chat,
            "temperature": 0.7,
            "max_tokens": 1024,
            "stream": False
        }

        response = requests.post(
            LLM_API_URL,
            json=payload,
            timeout=300
        )
        response.raise_for_status()

        result = response.json()
        assistant_message = result["choices"][0]["message"]["content"]

        chat.append({"role": "assistant", "content": assistant_message})

        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"\nUser: {user_input}")
            f.write(f"\nAssistant: {assistant_message}")

        print(f"\nAssistant: {assistant_message}\n")

    except requests.exceptions.RequestException as e:
        if chat and chat[-1]["role"] == "user":
            chat.pop()
        print(f"\nAPI Error: {e}\n")

    except KeyboardInterrupt:
        print("\nExiting chatbot...")
        with open(filename, "a", encoding="utf-8") as f:
            f.write("\nSession End\n")
        break