#!/usr/bin/env python3
"""
Daten-Management Script für das Hyperdashboard Projekt
Dieses Script ermöglicht das strukturierte Hinzufügen neuer Daten zum Projekt.
"""

import json
import datetime
from pathlib import Path
from typing import Dict, List, Any, Union
import shutil
import argparse

class DataManager:
    """Verwaltet das Hinzufügen und Organisieren von Projektdaten"""
    
    def __init__(self, project_root: str | None = None):
        self.project_root = Path(project_root) if project_root else Path(__file__).parent.parent
        self.data_dir = self.project_root / "data"
        self.docs_dir = self.project_root / "docs"
        self.config_dir = self.project_root / "config"
        
        # Stelle sicher, dass alle Verzeichnisse existieren
        self._ensure_directories()
        
    def _ensure_directories(self):
        """Erstellt notwendige Verzeichnisse falls sie nicht existieren"""
        directories = [
            self.data_dir / "raw",
            self.data_dir / "processed", 
            self.data_dir / "exports",
            self.data_dir / "imports",
            self.data_dir / "backups",
            self.docs_dir / "data_documentation",
            self.config_dir / "data_sources"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            
    def add_dataset(self, 
                   name: str, 
                   source_path: str, 
                   description: str = "",
                   data_type: str = "general",
                   tags: List[str] | None = None) -> Dict[str, Any]:
        """
        Fügt ein neues Dataset zum Projekt hinzu
        
        Args:
            name: Name des Datasets
            source_path: Pfad zur Quelldatei/zum Quellverzeichnis
            description: Beschreibung des Datasets
            data_type: Typ der Daten (csv, json, api, database, etc.)
            tags: Liste von Tags für Kategorisierung
        
        Returns:
            Dictionary mit Informationen über das hinzugefügte Dataset
        """
        if tags is None:
            tags = []
            
        # Erstelle eindeutigen Dataset-Namen mit Timestamp
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        dataset_id = f"{name}_{timestamp}"
        
        # Zielverzeichnis für das Dataset
        dataset_dir = self.data_dir / "raw" / dataset_id
        dataset_dir.mkdir(parents=True, exist_ok=True)
        
        # Kopiere Quelldaten
        source = Path(source_path)
        if source.is_file():
            destination = dataset_dir / source.name
            shutil.copy2(source, destination)
        elif source.is_dir():
            destination = dataset_dir / source.name
            shutil.copytree(source, destination)
        else:
            raise FileNotFoundError(f"Quelle nicht gefunden: {source_path}")
        
        # Erstelle Metadaten
        metadata = {
            "id": dataset_id,
            "name": name,
            "description": description,
            "data_type": data_type,
            "tags": tags,
            "source_path": str(source_path),
            "target_path": str(dataset_dir),
            "added_date": datetime.datetime.now().isoformat(),
            "file_count": len(list(dataset_dir.rglob("*"))) if dataset_dir.exists() else 0,
            "size_bytes": sum(f.stat().st_size for f in dataset_dir.rglob("*") if f.is_file())
        }
        
        # Speichere Metadaten
        metadata_file = dataset_dir / "metadata.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
            
        # Aktualisiere Dataset-Registry
        self._update_dataset_registry(metadata)
        
        # Erstelle Dokumentation
        self._create_dataset_documentation(metadata)
        
        print(f"✅ Dataset '{name}' erfolgreich hinzugefügt!")
        print(f"   ID: {dataset_id}")
        print(f"   Pfad: {dataset_dir}")
        print(f"   Dateien: {metadata['file_count']}")
        print(f"   Größe: {metadata['size_bytes']} Bytes")
        
        return metadata
        
    def _update_dataset_registry(self, metadata: Dict[str, Any]):
        """Aktualisiert die zentrale Dataset-Registry"""
        registry_file = self.data_dir / "dataset_registry.json"
        
        # Lade existierende Registry oder erstelle neue
        if registry_file.exists():
            with open(registry_file, 'r', encoding='utf-8') as f:
                registry = json.load(f)
        else:
            registry = {"datasets": [], "last_updated": None}
            
        # Füge neues Dataset hinzu
        registry["datasets"].append(metadata)
        registry["last_updated"] = datetime.datetime.now().isoformat()
        
        # Speichere aktualisierte Registry
        with open(registry_file, 'w', encoding='utf-8') as f:
            json.dump(registry, f, indent=2, ensure_ascii=False)
            
    def _create_dataset_documentation(self, metadata: Dict[str, Any]):
        """Erstellt automatische Dokumentation für das Dataset"""
        doc_file = self.docs_dir / "data_documentation" / f"{metadata['id']}.md"
        
        doc_content = f"""# Dataset: {metadata['name']}

## Übersicht
- **ID**: {metadata['id']}
- **Typ**: {metadata['data_type']}
- **Hinzugefügt**: {metadata['added_date']}
- **Dateien**: {metadata['file_count']}
- **Größe**: {metadata['size_bytes']} Bytes

## Beschreibung
{metadata['description']}

## Tags
{', '.join(metadata['tags'])}

## Dateipfade
- **Quelle**: {metadata['source_path']}
- **Ziel**: {metadata['target_path']}

## Verwendung
```python
# Beispiel für das Laden der Daten
import pandas as pd
import json
from pathlib import Path

data_path = Path("{metadata['target_path']}")
# Passe den Code entsprechend dem Datentyp an
```

## Notizen
- Automatisch generiert am {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- Weitere Informationen in der metadata.json im Dataset-Verzeichnis
"""
        
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write(doc_content)
            
    def list_datasets(self) -> List[Dict[str, Any]]:
        """Listet alle verfügbaren Datasets auf"""
        registry_file = self.data_dir / "dataset_registry.json"
        
        if not registry_file.exists():
            return []
            
        with open(registry_file, 'r', encoding='utf-8') as f:
            registry = json.load(f)
            
        return registry.get("datasets", [])
        
    def remove_dataset(self, dataset_id: str) -> bool:
        """Entfernt ein Dataset (verschiebt es ins Backup)"""
        dataset_dir = self.data_dir / "raw" / dataset_id
        
        if not dataset_dir.exists():
            print(f"❌ Dataset '{dataset_id}' nicht gefunden!")
            return False
            
        # Verschiebe ins Backup
        backup_dir = self.data_dir / "backups" / f"{dataset_id}_removed_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shutil.move(str(dataset_dir), str(backup_dir))
        
        # Entferne aus Registry
        registry_file = self.data_dir / "dataset_registry.json"
        if registry_file.exists():
            with open(registry_file, 'r', encoding='utf-8') as f:
                registry = json.load(f)
                
            registry["datasets"] = [d for d in registry["datasets"] if d["id"] != dataset_id]
            registry["last_updated"] = datetime.datetime.now().isoformat()
            
            with open(registry_file, 'w', encoding='utf-8') as f:
                json.dump(registry, f, indent=2, ensure_ascii=False)
                
        print(f"✅ Dataset '{dataset_id}' ins Backup verschoben: {backup_dir}")
        return True


def main():
    """Hauptfunktion für CLI-Verwendung"""
    parser = argparse.ArgumentParser(description="Daten-Management für Hyperdashboard")
    subparsers = parser.add_subparsers(dest="command", help="Verfügbare Befehle")
    
    # Add Dataset Command
    add_parser = subparsers.add_parser("add", help="Neues Dataset hinzufügen")
    add_parser.add_argument("name", help="Name des Datasets")
    add_parser.add_argument("source", help="Pfad zur Quelldatei/zum Quellverzeichnis")
    add_parser.add_argument("--description", "-d", default="", help="Beschreibung des Datasets")
    add_parser.add_argument("--type", "-t", default="general", help="Datentyp (csv, json, api, etc.)")
    add_parser.add_argument("--tags", nargs="*", default=[], help="Tags für Kategorisierung")
    
    # List Datasets Command
    list_parser = subparsers.add_parser("list", help="Alle Datasets auflisten")
    
    # Remove Dataset Command
    remove_parser = subparsers.add_parser("remove", help="Dataset entfernen")
    remove_parser.add_argument("dataset_id", help="ID des zu entfernenden Datasets")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
        
    dm = DataManager()
    
    if args.command == "add":
        dm.add_dataset(
            name=args.name,
            source_path=args.source,
            description=args.description,
            data_type=args.type,
            tags=args.tags
        )
        
    elif args.command == "list":
        datasets = dm.list_datasets()
        if not datasets:
            print("Keine Datasets gefunden.")
        else:
            print(f"\n📊 Verfügbare Datasets ({len(datasets)}):")
            print("-" * 80)
            for dataset in datasets:
                print(f"ID: {dataset['id']}")
                print(f"Name: {dataset['name']}")
                print(f"Typ: {dataset['data_type']}")
                print(f"Tags: {', '.join(dataset['tags'])}")
                print(f"Hinzugefügt: {dataset['added_date']}")
                print(f"Beschreibung: {dataset['description'][:100]}...")
                print("-" * 80)
                
    elif args.command == "remove":
        dm.remove_dataset(args.dataset_id)


if __name__ == "__main__":
    main()
