import requests

LLM_API_URL = "http://llm-server:8080/v1/chat/completions"

print("=" * 50)
print("       Local LLM Chatbot")
print("=" * 50)
print("Type 'exit' to quit.\n")
while True:
    try:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input:
            continue
        
        payload = {
            "messages": [
                {"role": "user", "content": user_input}
            ],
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

        print(f"\nAssistant: {assistant_message}\n")

    except requests.exceptions.RequestException as e:
        print(f"\nAPI Error: {e}\n")

    except KeyboardInterrupt:
        print("\nExiting chatbot...")
        break

