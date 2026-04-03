import openai
import os

# API-Key aus Umgebungsvariable oder direkt verwenden
api_key = os.getenv(
    "OPENAI_API_KEY",
    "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",
)

openai.api_key = api_key

try:
    response = openai.ChatCompletion.create(
        model="gpt-4.1-nano-2025-04-14",
        messages=[{"role": "user", "content": "Sag Hallo!"}],
        max_tokens=20,
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Fehler bei API-Anfrage: {e}")
# This script initializes the OpenAI client and defines a function to run GPT-4.1 with a given prompt.
# It retrieves the OpenAI API key from the environment variable or uses a default value.
# The `run_gpt` function sends a chat completion request to the OpenAI API and
# returns the response content.
# If run as a script, it will execute a sample prompt and print the response.
