from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
        codeagent-setup/
    └── src/
        └── agents/
            ├── __init__.py
            └── main.py            from fastapi import FastAPI
            
            app = FastAPI()
            
            @app.get("/")
            def root():
                return {"message": "CodeAgent läuft!"}return {"message": "CodeAgent läuft!"}
