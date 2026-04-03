# 📊 Daten-Management System

Das Hyperdashboard verfügt über ein umfassendes Daten-Management-System, das es ermöglicht, neue Daten strukturiert hinzuzufügen, zu organisieren und zu verwalten.

## 🚀 Funktionen

### ✨ Hauptfunktionen
- **Strukturierte Datenorganisation** mit automatischer Kategorisierung
- **Multi-Format-Support** (CSV, JSON, XML, API-Daten, Logs, Bilder, Dokumente)
- **Automatische Metadaten-Generierung** mit Dateigröße, Anzahl und Zeitstempel
- **Tag-basierte Kategorisierung** für bessere Auffindbarkeit
- **Web-Interface und CLI-Tools** für verschiedene Nutzungsszenarien
- **Backup-System** für sichere Datenlöschung
- **RESTful API** für Integration in andere Systeme

### 🎯 Datentypen
Das System unterstützt verschiedene Datentypen:
- `csv` - Comma-Separated Values Dateien
- `json` - JSON-Datenstrukturen  
- `xml` - XML-Dokumente
- `api` - API-Dumps und Responses
- `logs` - Log-Dateien und Monitoring-Daten
- `images` - Bilder und Grafiken
- `documents` - Textdokumente, PDFs, etc.
- `general` - Allgemeine Dateien

## 🛠️ Verwendung

### 1. Command Line Interface (CLI)

Das CLI-Tool bietet verschiedene Modi für die Datenverarbeitung:

#### Interaktiver Modus
```bash
./scripts/add_data.sh interactive
```
Führt Sie durch einen benutzerfreundlichen Dialog zum Hinzufügen neuer Daten.

#### Quick-Add Modus  
```bash
./scripts/add_data.sh quick
```
Bietet vordefinierte Templates für häufige Datentypen.

#### Direkter Modus
```bash
./scripts/add_data.sh add "Dataset Name" /path/to/source --description "Beschreibung" --type csv --tags "tag1,tag2"
```

#### Weitere Befehle
```bash
# Alle Datasets auflisten
./scripts/add_data.sh list

# Dataset entfernen
./scripts/add_data.sh remove dataset_id

# Hilfe anzeigen
./scripts/add_data.sh help
```

### 2. Python API

Direkter Zugriff über die Python-Klasse:

```python
from scripts.add_new_data import DataManager

# DataManager initialisieren
dm = DataManager()

# Dataset hinzufügen
result = dm.add_dataset(
    name="Sales Data Q1",
    source_path="/path/to/sales.csv", 
    description="Verkaufsdaten erstes Quartal 2024",
    data_type="csv",
    tags=["sales", "quarterly", "2024"]
)

# Alle Datasets auflisten
datasets = dm.list_datasets()

# Dataset entfernen
dm.remove_dataset("sales_data_q1_20240709_143022")
```

### 3. Web Interface

Das React-Frontend bietet eine benutzerfreundliche Oberfläche:

- **Dashboard-Integration**: Zugriff über das Haupt-Dashboard
- **Drag & Drop Upload**: Einfaches Hochladen per Drag & Drop
- **Echtzeit-Statistiken**: Übersicht über Datenbestand
- **Filterung und Suche**: Schnelles Finden spezifischer Datasets
- **Batch-Operationen**: Mehrere Datasets gleichzeitig verwalten

### 4. REST API

Programmatischer Zugriff über HTTP-Endpunkte:

```http
# Dataset hochladen
POST /data/upload
Content-Type: multipart/form-data

# Alle Datasets abrufen
GET /data/datasets

# Dataset-Details abrufen  
GET /data/datasets/{dataset_id}

# Dataset löschen
DELETE /data/datasets/{dataset_id}

# Statistiken abrufen
GET /data/stats

# Dataset verarbeiten
POST /data/datasets/{dataset_id}/process
```

## 📁 Verzeichnisstruktur

Das System organisiert Daten in folgender Struktur:

```
data/
├── raw/                    # Rohdaten nach Import
│   ├── dataset_1_timestamp/
│   │   ├── metadata.json
│   │   └── [imported files]
│   └── dataset_2_timestamp/
├── processed/              # Verarbeitete Daten
├── exports/                # Exportierte Daten
├── imports/                # Temporäre Import-Dateien
├── backups/                # Gelöschte Datasets (Backup)
└── dataset_registry.json   # Zentrale Dataset-Registry

docs/data_documentation/    # Automatische Dokumentation
config/data_sources/        # Konfigurationen für Datenquellen
```

## 🔧 Konfiguration

### Umgebungsvariablen

```bash
# Frontend
REACT_APP_API_URL=http://localhost:8000

# Backend
DATA_STORAGE_PATH=/custom/data/path
MAX_UPLOAD_SIZE=100MB
ALLOWED_FILE_TYPES=csv,json,xml,txt,log
```

### Backend-Konfiguration

Das Data Management ist nahtlos in das FastAPI-Backend integriert:

```python
# main.py
from api.data_routes import router as data_router
app.include_router(data_router)
```

## 📊 Monitoring und Statistiken

Das System bietet umfassende Monitoring-Funktionen:

- **Dataset-Anzahl** und Gesamtgröße
- **Datentyp-Verteilung** 
- **Tag-Häufigkeiten**
- **Upload-History** mit Zeitstempel
- **Speicherplatz-Nutzung**
- **Performance-Metriken**

## 🔒 Sicherheit

### Datenschutz
- Lokale Speicherung aller Daten
- Keine automatische Cloud-Übertragung
- Vollständige Kontrolle über Datenfluss

### Backup-System
- Gelöschte Datasets werden in `/data/backups/` verschoben
- Zeitstempel-basierte Backup-Namen
- Manuelle Wiederherstellung möglich

### Validierung
- Dateigrößen-Limits
- Erlaubte Dateityp-Prüfung
- Metadaten-Validierung

## 🚀 Erweiterte Features

### Batch-Import
```bash
# Mehrere Dateien gleichzeitig importieren
./scripts/batch_import.sh /path/to/folder --pattern "*.csv" --type csv
```

### Datenverarbeitung
Das System unterstützt Pipeline-basierte Datenverarbeitung:

```python
# Beispiel: CSV-Daten verarbeiten
processor = DataProcessor(dataset_id)
processor.validate()
processor.clean()
processor.transform()
processor.export(format="json")
```

### Integration mit externen Systemen
- **Database Connectors** für PostgreSQL, MySQL, MongoDB
- **API Adapters** für REST und GraphQL APIs
- **File Watchers** für automatischen Import
- **Webhook Support** für Echtzeit-Updates

## 📝 Automatische Dokumentation

Für jedes Dataset wird automatisch eine Markdown-Dokumentation erstellt:

```markdown
# Dataset: Sales Data Q1

## Übersicht
- **ID**: sales_data_q1_20240709_143022
- **Typ**: csv
- **Hinzugefügt**: 2024-07-09 14:30:22
- **Dateien**: 1
- **Größe**: 2.4 MB

## Verwendung
\`\`\`python
import pandas as pd
df = pd.read_csv("/data/raw/sales_data_q1_20240709_143022/sales.csv")
\`\`\`
```

## 🔄 Workflow-Integration

Das Daten-Management integriert sich nahtlos in bestehende Workflows:

1. **Import** → Automatische Metadaten-Erstellung
2. **Validierung** → Datenqualität-Checks
3. **Prozessierung** → Transformation und Bereinigung  
4. **Export** → Bereitstellung für Dashboard
5. **Archivierung** → Langzeit-Speicherung

## 📈 Performance-Optimierung

- **Lazy Loading** für große Datasets
- **Chunked Processing** für Speicher-Effizienz
- **Parallel Processing** für Multi-Core-Systeme
- **Caching** für häufig abgerufene Daten
- **Compression** für Speicherplatz-Optimierung

## 🐛 Troubleshooting

### Häufige Probleme

**Upload schlägt fehl**
```bash
# Prüfe Dateiberechtigungen
ls -la /path/to/file
chmod 644 /path/to/file
```

**Python Import-Fehler**
```bash
# Prüfe Python-Pfad
python3 -c "import sys; print(sys.path)"
export PYTHONPATH="${PYTHONPATH}:/path/to/project/scripts"
```

**API nicht erreichbar**
```bash
# Prüfe Backend-Status
curl http://localhost:8000/health
```

### Debug-Modus
```bash
# Aktiviere detailliertes Logging
export DEBUG=true
./scripts/add_data.sh add "test" /path/to/file
```

## 🎯 Roadmap

### Geplante Features
- [ ] **Machine Learning Integration** für automatische Datenklassifizierung
- [ ] **Real-time Streaming** für Live-Datenquellen
- [ ] **Data Lineage Tracking** für Datenherkunft
- [ ] **Advanced Analytics** mit automatischen Insights
- [ ] **Multi-User Support** mit Berechtigungssystem
- [ ] **Cloud Integration** (optional)
- [ ] **Data Quality Monitoring** mit Alerts
- [ ] **Visual Data Profiling** für Quick-Insights

---

Das Daten-Management-System bietet eine vollständige Lösung für alle Aspekte der Datenverwaltung im Hyperdashboard und kann als Grundlage für fortgeschrittene Analyse- und Visualisierungs-Workflows dienen.
