import os
from openai import OpenAI, OpenAIError

# Initialise client

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Set OPENAI_API_KEY before running this script.")
client = OpenAI()

# Initialise conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    }
]

print("ChatGPT Console Chat (type 'quit' to exit)")
print("-" * 50)

while True:
    # Get user input
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    # Add user message to history
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Get AI response
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
    except OpenAIError:
        raise SystemExit("Request failed. Check your API key, connection and quota.") from None

    # Extract assistant response
    assistant_message = completion.choices[0].message.content

    # Add assistant response to history
    messages.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )

    # Display response
    print(f"AI: {assistant_message}\n")
