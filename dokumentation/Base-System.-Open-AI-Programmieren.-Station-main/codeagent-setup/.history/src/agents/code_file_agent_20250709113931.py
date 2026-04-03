from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI()

class FileCreateRequest(BaseModel):
    filename: str
    content: str

@app.get("/")
async def root():
    return {"message": "CodeAgent API läuft. Siehe /docs für die API-Dokumentation."}

@app.post("/create-file/")
async def create_file(req: FileCreateRequest):
    safe_filename = os.path.basename(req.filename)
    file_path = os.path.join("generated_files", safe_filename)
    os.makedirs("generated_files", exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(req.content)
    return {"status": "success", "file": file_path}
import os
import subprocess
import sys
from textwrap import dedent

def create_directory_structure(base_path):
    directories = ["src", "src/agents", "src/scripts", "generated_files"]
    for directory in directories:
        os.makedirs(os.path.join(base_path, directory), exist_ok=True)

def create_code_file_agent(agent_path):
    with open(agent_path, "w", encoding="utf-8") as f:
        f.write(
            dedent("""
            from fastapi import FastAPI
            from pydantic import BaseModel
            import os

            app = FastAPI()

            class FileCreateRequest(BaseModel):
                filename: str
                content: str

            class FileCreateResponse(BaseModel):
                status: str
                file: str

            @app.get("/")
            async def root():
                return {"message": "CodeAgent API läuft. Siehe /docs für die API-Dokumentation."}

            @app.post("/create-file/", response_model=FileCreateResponse)
            async def create_file(req: FileCreateRequest):
                safe_filename = os.path.basename(req.filename)
                file_path = os.path.join("generated_files", safe_filename)
                os.makedirs("generated_files", exist_ok=True)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(req.content)
                return {"status": "success", "file": file_path}
            """).strip()
            + "\n"
        )

def create_virtualenv(venv_path):
    subprocess.check_call([sys.executable, "-m", "venv", venv_path])

def install_dependencies(venv_path, requirements_file):
    pip_path = os.path.join(venv_path, "bin", "pip")
    subprocess.check_call([pip_path, "install", "-r", requirements_file])

def main():
    base_path = os.getcwd()
    venv_path = os.path.join(base_path, "venv")
    requirements_file = os.path.join(base_path, "requirements.txt")
    agent_path = os.path.join(base_path, "src", "agents", "code_file_agent.py")

    create_directory_structure(base_path)
    create_code_file_agent(agent_path)
    if not os.path.exists(os.path.join(venv_path, "bin", "activate")):
        create_virtualenv(venv_path)
    install_dependencies(venv_path, requirements_file)

    print("Starte Datei-Agent automatisch auf Port 50001 ...")

    uvicorn_path = os.path.join(venv_path, "bin", "uvicorn")
    subprocess.check_call(
        [
            uvicorn_path,
            "src.agents.code_file_agent:app",
            "--host",
            "0.0.0.0",
            "--port",
            "50001",
            "--reload",
        ]
    )

if __name__ == "__main__":
    main()