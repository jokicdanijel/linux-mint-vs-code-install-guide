#!/usr/bin/env python3
import os
import subprocess
import sys

AGENTS = {"dashboard": "src.agents.agent:app", "file": "src.agents.code_file_agent:app"}


def create_directory_structure(base_path):
    directories = ["src", "src/agents", "src/scripts", "generated_files"]
    for directory in directories:
        os.makedirs(os.path.join(base_path, directory), exist_ok=True)


def create_virtualenv(venv_path):
    subprocess.check_call([sys.executable, "-m", "venv", venv_path])


def install_dependencies(venv_path, requirements_file):
    pip_path = os.path.join(venv_path, "bin", "pip")
    subprocess.check_call([pip_path, "install", "-r", requirements_file])


def main():
    base_path = os.getcwd()
    venv_path = os.path.join(base_path, "venv")
    requirements_file = os.path.join(base_path, "requirements.txt")

    create_directory_structure(base_path)
    if not os.path.exists(os.path.join(venv_path, "bin", "activate")):
        create_virtualenv(venv_path)
    install_dependencies(venv_path, requirements_file)

    print("CodeAgent 6.0 setup completed successfully.")

    # Auswahl des Agenten
    print("Welchen Agenten möchtest du starten?")
    print("1 = Dashboard (Web-Oberfläche)")
    print("2 = Datei-Agent (Dateien per API anlegen)")
    auswahl = input("Bitte 1 oder 2 eingeben: ").strip()

    if auswahl == "1":
        agent = AGENTS["dashboard"]
        print("Starte Dashboard-Agent auf Port 50000 ...")
    elif auswahl == "2":
        agent = AGENTS["file"]
        print("Starte Datei-Agent auf Port 50000 ...")
    else:
        print("Ungültige Auswahl. Abbruch.")
        sys.exit(1)

    uvicorn_path = os.path.join(venv_path, "bin", "uvicorn")
    subprocess.check_call(
        [
            uvicorn_path,
            agent,
            "--host",
            "0.0.0.0",
            "--port",
            "50000",
            "--reload",
        ]
    )


if __name__ == "__main__":
    main()
# This script sets up the CodeAgent environment, creates necessary directories,
# and installs dependencies in a virtual environment.
# It also starts the FastAPI server automatically on port 50000.
# Make sure to run this script in the root directory of your project.
# Adjust the paths as necessary for your specific setup.
# Ensure you have a `requirements.txt` file in the root directory with the necessary dependencies.
# The script assumes you have Python 3.6 or higher installed.
