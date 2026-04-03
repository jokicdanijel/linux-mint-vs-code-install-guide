import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY") or "DEIN_OPENAI_API_KEY_HIER"

response = openai.ChatCompletion.create(
    model="gpt-4.1-nano-2025-04-14",
    messages=[{"role": "user", "content": "Sag Hallo!"}],
    max_tokens=20
)
print(response.choices[0].message["content"])
