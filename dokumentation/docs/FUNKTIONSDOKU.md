# 📝 Funktionsdokumentation – Hyperdashboard

Diese Dokumentation beschreibt die wichtigsten Funktionen, Schnittstellen und Workflows des Hyperdashboard-Systems.

---

## 1. Daten-Management-System

### Hauptfunktionen
- Strukturierte Organisation und Verwaltung von Datasets
- CLI, Python-API, Web-Frontend und REST-API verfügbar
- Automatische Metadaten- und Dokumentationsgenerierung
- Backup- und Restore-Mechanismen

### CLI-Befehle (add_data.sh)
- `add <name> <quelle> [optionen]` – Neues Dataset hinzufügen
- `list` – Alle Datasets auflisten
- `remove <dataset_id>` – Dataset entfernen (Backup)
- `interactive` – Geführter Dialog
- `quick` – Schnell-Import für Standardtypen

### Python-API (add_new_data.py)
- `add_dataset()` – Fügt ein neues Dataset hinzu
- `list_datasets()` – Listet alle Datasets auf
- `remove_dataset()` – Entfernt ein Dataset (Backup)

### Web-Frontend
- React-Komponente `DataManager` für Upload, Übersicht, Suche, Batch-Operationen

### REST-API (FastAPI)
- `POST /data/upload` – Dataset hochladen
- `GET /data/datasets` – Alle Datasets abrufen
- `DELETE /data/datasets/{id}` – Dataset löschen
- `GET /data/stats` – Statistiken

---

## 2. Task-Management
- Automatischer Export von Aufgaben aus `tasks.txt` in Markdown (`tasks_to_markdown.sh`)
- Generierung von Einzeldokumenten pro Task

---

## 3. Backup & Sicherheit
- Backup-Skript für Dashboard-Daten (`dashboard_backup.sh`)
- Datenlöschung verschiebt Datasets in `/data/backups/`
- Keine automatische Cloud-Übertragung, volle Datenkontrolle

---

## 4. Systemstatus & Monitoring
- Status- und Check-Skripte für Agenten, Backend, Frontend
- Maximale IST-Dokumentation für Support/Übergabe

---

## 5. Entwicklungs- und Deployment-Workflow
- Docker- und CI/CD-Integration
- Automatisierte Tests (unittest, npm test)
- VS Code Konfigurationen für Debugging und Tasks

---

**Letzte Aktualisierung:** 2025-07-10

**Format:**
- Markdown, klare Gliederung nach Systembereichen
- Codebeispiele und CLI-Befehle für jede Funktion
- Übersichtstabellen und Workflows für schnellen Einstieg
