import os
from openai import OpenAI, OpenAIError

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Set OPENAI_API_KEY before running this script.")
client = OpenAI()

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello! What is AI?"}
        ]
    )
except OpenAIError:
    raise SystemExit("Request failed. Check your API key, connection and quota.") from None

print(response.choices[0].message.content)
