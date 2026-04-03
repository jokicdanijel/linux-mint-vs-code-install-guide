import os
import openai


# Funktion, um die OpenAI-API zu testen
def test_openai():
    api_key = os.getenv("OPENAI_API_KEY", "dein_fallback_api_key")
    openai.api_key = api_key

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4.1-turbo",
            messages=[
                {"role": "system", "content": "Test der OpenAI-API."},
                {"role": "user", "content": "Hallo, teste die API."},
            ],
            max_tokens=50,
        )
        print("Antwort von GPT:", response.choices[0].message["content"])
    except Exception as e:
        print("Fehler bei der API-Anfrage:", e)


if __name__ == "__main__":
    test_openai()
# This script initializes the OpenAI client and defines a function to run GPT-4.1 with a given prompt.
# It retrieves the OpenAI API key from the environment variable or uses a default value.
# The `run_gpt` function sends a chat completion request to the OpenAI API and
# returns the response content.
# If run as a script, it will execute a sample prompt and print the response.
