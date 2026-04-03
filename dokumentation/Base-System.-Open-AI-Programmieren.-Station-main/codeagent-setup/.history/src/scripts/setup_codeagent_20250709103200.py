import os
import subprocess
import sys
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class FileCreateRequest(BaseModel):
    filename: str
    content: str

@app.post("/create-file/")
async def create_file(req: FileCreateRequest):
    safe_filename = os.path.basename(req.filename)
    file_path = os.path.join("generated_files", safe_filename)
    os.makedirs("generated_files", exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(req.content)
    return {"status": "success", "file": file_path}

def create_virtualenv(venv_path):
    subprocess.check_call([sys.executable, '-m', 'venv', venv_path])

def install_dependencies(requirements_file):
    subprocess.check_call([os.path.join('venv', 'bin', 'pip'), 'install', '-r', requirements_file])

def create_directory_structure(base_path):
    directories = [
        'src',
        'src/agents',
        'src/scripts',
        'venv'
    ]
    for directory in directories:
        os.makedirs(os.path.join(base_path, directory), exist_ok=True)

def main():
    base_path = os.getcwd()
    venv_path = os.path.join(base_path, 'venv')
    requirements_file = os.path.join(base_path, 'requirements.txt')

    create_directory_structure(base_path)
    create_virtualenv(venv_path)
    install_dependencies(requirements_file)

    print("CodeAgent 6.0 setup completed successfully.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.agents.code_file_agent:app", host="0.0.0.0", port=50000, reload=True)
    main()