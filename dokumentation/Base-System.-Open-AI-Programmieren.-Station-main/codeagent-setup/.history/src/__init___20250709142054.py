# Dieses Verzeichnis ist ein Python-Paket.
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "CodeAgent läuft!"}