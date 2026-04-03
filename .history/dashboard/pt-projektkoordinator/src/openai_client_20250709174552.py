import os

try:
    import openai
except ImportError:
    print(
        "Das Paket 'openai' ist nicht installiert. Bitte mit 'pip3 install openai' nachinstallieren."
    )
    exit(1)

# API-Key hier direkt setzen ODER als Umgebungsvariable OPENAI_API_KEY
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or "DEIN_OPENAI_API_KEY_HIER"

if not OPENAI_API_KEY or OPENAI_API_KEY == "DEIN_OPENAI_API_KEY_HIER":
    raise RuntimeError(
        "OPENAI_API_KEY nicht gesetzt! Trage ihn als Umgebungsvariable ein oder direkt im Skript."
    )

openai.api_key = OPENAI_API_KEY


def run_gpt(prompt, model="gpt-4.1-nano-2025-04-14", max_tokens=256):
    response = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=0.3,
    )
    return response.choices[0].message["content"]
