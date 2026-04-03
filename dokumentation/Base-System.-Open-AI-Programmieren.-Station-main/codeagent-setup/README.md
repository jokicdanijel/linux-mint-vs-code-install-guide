# CodeAgent 6.0 Setup

Dieses Projekt automatisiert die Einrichtung von CodeAgent 6.0. Es umfasst die erforderliche Verzeichnisstruktur, die Erstellung einer virtuellen Umgebung, die Installation von Abhängigkeiten und die Integration mit systemd.

## Verzeichnisstruktur

Die Verzeichnisstruktur des Projekts sieht wie folgt aus:

```text
codeagent-setup
├── src
│   ├── agents
│   │   └── __init__.py
│   ├── scripts
│   │   └── setup_codeagent.py
│   └── __init__.py
├── requirements.txt
├── venv/  # virtuelle Umgebung (nach dem Erstellen ignorieren)
├── systemd
│   └── codeagent.service
├── .gitignore
└── README.md
```

## Voraussetzungen

Stellen Sie sicher, dass Sie Python 3.7 oder höher installiert haben.

## Installation

1. Klonen Sie das Repository:

   ```bash
   git clone <repository-url>
   cd codeagent-setup
   ```

2. Erstellen Sie die virtuelle Umgebung:

   ```bash
   python3 -m venv venv
   ```

3. Aktivieren Sie die virtuelle Umgebung:

   - Auf Linux/Mac:

     ```bash
     source venv/bin/activate
     ```

   - Auf Windows:

     ```bat
     venv\Scripts\activate
     ```

4. Installieren Sie die Abhängigkeiten:

   ```bash
   pip install -r requirements.txt
   ```

5. Führen Sie das Setup-Skript aus:

   ```bash
   python src/scripts/setup_codeagent.py
   ```
