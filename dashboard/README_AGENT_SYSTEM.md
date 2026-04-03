# 🤖 Agent Dashboard - Selbst-regenerierendes Agent-System

Ein fortschrittliches Agent-System mit Long-Time-Gedächtnis, das sich selbst regeneriert und andere Agents orchestriert.

## ✨ Hauptmerkmale

- **🧠 Long-Time-Gedächtnis**: Persistente Speicherung aller Gespräche und Agent-Daten
- **🔄 Selbst-Regeneration**: Automatische Systemwartung und Optimierung
- **🎯 Agent-Orchestrierung**: Verwaltung und Koordination mehrerer Agents
- **🛣️ Pfad-Management**: Flexibles Routing-System für Agent-Interaktionen
- **💬 Prompt-Verarbeitung**: Intelligente Verarbeitung von Benutzer-Eingaben
- **📊 Echtzeit-Dashboard**: Moderne Web-Oberfläche für Systemüberwachung
- **🔌 REST API**: Vollständige API für programmatische Interaktionen

## 🚀 Schnellstart

### 1. Agent-Server starten

```bash
cd dashboard/backend
python agent_server.py
```

Der Server läuft auf `http://localhost:8000`

### 2. Dashboard öffnen

Öffnen Sie `http://localhost:8000` in Ihrem Browser

### 3. Prompts eingeben

- Geben Sie Prompts in das Textfeld ein
- Klicken Sie auf "Prompt senden"
- Nutzen Sie "System regenerieren" für Wartung

## 📁 Projektstruktur

```
dashboard/
├── backend/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── agent_base.py      # Basis-Klasse für alle Agents
│   │   ├── agent_manager.py   # Zentrale Agent-Verwaltung
│   │   ├── memory_system.py   # Long-Time-Gedächtnis
│   │   └── agent_api.py       # REST API Handler
│   ├── agent_server.py        # Haupt-Server
│   └── main.py               # FastAPI Alternative
├── test_agent_system.py      # Funktions-Tests
├── api_client_demo.py        # API Client Demo
└── README_AGENT_SYSTEM.md    # Diese Datei
```

## 🔧 Agent-System Architektur

### Agent-Manager
- Zentrale Verwaltung aller Agents
- Agent-Lebenszyklus-Management
- Orchestrierung von Agent-Interaktionen

### Memory-System
- Persistente Speicherung in JSON-Dateien
- Gesprächshistorie mit automatischer Bereinigung
- Agent-Beziehungen und Performance-Metriken

### Agent-Base
- Abstrakte Basisklasse für alle Agents
- Speicher-Integration und Routen-Management
- Standardisierte Agent-Kommunikation

## 🎯 Verwendung

### Dashboard-Interface

1. **Prompt-Eingabe**: Geben Sie Befehle oder Fragen ein
2. **System-Regeneration**: Wartung und Optimierung
3. **Agent-Überwachung**: Echtzeit-Status aller Agents
4. **Statistiken**: Systemmetriken und Performance

### Verfügbare Befehle

- `"Hallo"` - Begrüßung vom Agent
- `"Status"` - Systemstatus anzeigen
- `"Agent erstellen"` - Neuen Agent erstellen
- `"Hilfe"` - Verfügbare Befehle anzeigen

### Programmatische Nutzung

```python
from agents.agent_manager import AgentManager

# Agent-Manager initialisieren
manager = AgentManager()

# Prompt verarbeiten
response = manager.process_prompt("Hallo Agent!")
print(response['response'])

# Neuen Agent erstellen
agent_id = manager.create_agent("MeinAgent")

# System regenerieren
manager.self_regenerate()
```

## 🌐 REST API

### Endpoints

- `GET /agent/health` - Gesundheitsstatus
- `GET /agent/list` - Alle Agents auflisten
- `GET /agent/stats` - Systemstatistiken
- `POST /agent/prompt` - Prompt senden
- `POST /agent/create` - Agent erstellen
- `POST /agent/regenerate` - System regenerieren

### Beispiel-API-Aufruf

```bash
# Prompt senden
curl -X POST -H "Content-Type: application/json" \
  -d '{"prompt": "Hallo Agent!"}' \
  http://localhost:8000/agent/prompt

# Agent erstellen
curl -X POST -H "Content-Type: application/json" \
  -d '{"name": "MeinAgent", "type": "prompt_processor"}' \
  http://localhost:8000/agent/create
```

## 🧪 Tests ausführen

```bash
# Funktions-Tests
python test_agent_system.py

# API Client Demo
python api_client_demo.py
```

---

**Erstellt mit ❤️ für die Zukunft der Agent-Systeme**