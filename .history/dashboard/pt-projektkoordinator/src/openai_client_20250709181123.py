import os
import openai
from src.openai_client import run_gpt

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or "DEIN_OPENAI_API_KEY_HIER"

client = openai.OpenAI(api_key=OPENAI_API_KEY)


def run_gpt(prompt, model="gpt-4.1-nano-2025-04-14", max_tokens=256):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=0.3,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    prompt = "Was ist das Hyperdashboard?"
    antwort = run_gpt(prompt)
    print(antwort)
    antwort = run_gpt("Sag Hallo!", max_tokens=20)
    print(antwort)
# This script initializes the OpenAI client and defines a function to run GPT-4.1 with a given prompt.
# It retrieves the OpenAI API key from the environment variable or uses a default value.
# The `run_gpt` function sends a chat completion request to the OpenAI API and
# returns the response content.
# If run as a script, it will execute a sample prompt and print the response.
