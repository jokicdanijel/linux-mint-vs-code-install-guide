# FastAPI Projekt

Dieses Projekt ist eine einfache FastAPI-Anwendung, die als Einstiegspunkt für die Entwicklung von APIs dient. Es enthält grundlegende Strukturen für Modelle, Schemata und Routen.

## Projektstruktur

```
fastapi-projekt
├── app
│   ├── main.py               # Einstiegspunkt der Anwendung
│   ├── api
│   │   └── routes.py         # Definition der API-Routen
│   ├── models
│   │   └── __init__.py       # Datenmodelle der Anwendung
│   ├── schemas
│   │   └── __init__.py       # Pydantic-Schemas für Validierung und Serialisierung
│   └── config
│       └── settings.py       # Konfigurationseinstellungen der Anwendung
├── requirements.txt           # Abhängigkeiten der Anwendung
└── README.md                  # Dokumentation des Projekts
```

## Installation

Um die Anwendung auszuführen, stellen Sie sicher, dass Sie Python 3.7 oder höher installiert haben. Installieren Sie die Abhängigkeiten mit:

```
pip install -r requirements.txt
```

## Verwendung

Um die Anwendung zu starten, führen Sie den folgenden Befehl aus:

```
uvicorn app.main:app --reload
```

Die Anwendung wird standardmäßig unter `http://127.0.0.1:8000` verfügbar sein.

## Endpunkte

Die verfügbaren Endpunkte werden in der Datei `app/api/routes.py` definiert. Weitere Informationen zu den spezifischen Endpunkten und deren Verwendung finden Sie in der entsprechenden Datei.