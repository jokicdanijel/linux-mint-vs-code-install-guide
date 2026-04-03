from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
        codeagent-setup/
    └── src/
        └── agents/
            ├── __init__.py
            └── main.pyreturn {"message": "CodeAgent läuft!"}
