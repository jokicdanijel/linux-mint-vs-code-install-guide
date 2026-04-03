"""
FastAPI Endpunkte für Daten-Management
Erweitert das Backend um APIs für das Hinzufügen und Verwalten von Daten
"""

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List
import tempfile
import os
from pathlib import Path
import sys

# Füge scripts Verzeichnis zum Python Path hinzu
sys.path.append(str(Path(__file__).parent.parent.parent / "scripts"))

try:
    from add_new_data import DataManager
except ImportError:
    # Fallback falls Import fehlschlägt
    DataManager = None

router = APIRouter(prefix="/data", tags=["data-management"])


def get_data_manager():
    """Factory function für DataManager"""
    if DataManager is None:
        raise HTTPException(status_code=500, detail="DataManager nicht verfügbar")
    return DataManager()


@router.post("/upload")
async def upload_dataset(
    name: str = Form(...),
    description: str = Form(""),
    data_type: str = Form("general"),
    tags: str = Form(""),  # Comma-separated tags
    file: UploadFile = File(...),
):
    """
    Lädt eine neue Datei hoch und fügt sie als Dataset hinzu
    """
    try:
        dm = get_data_manager()

        # Erstelle temporäre Datei
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=f"_{file.filename}"
        ) as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_path = temp_file.name

        try:
            # Parse tags
            tag_list = (
                [tag.strip() for tag in tags.split(",") if tag.strip()] if tags else []
            )

            # Füge Dataset hinzu
            result = dm.add_dataset(
                name=name,
                source_path=temp_path,
                description=description,
                data_type=data_type,
                tags=tag_list,
            )

            return {
                "success": True,
                "message": f"Dataset '{name}' erfolgreich hinzugefügt",
                "dataset": result,
            }

        finally:
            # Lösche temporäre Datei
            if os.path.exists(temp_path):
                os.unlink(temp_path)

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Hinzufügen des Datasets: {str(e)}"
        )


@router.get("/datasets")
async def list_datasets():
    """
    Listet alle verfügbaren Datasets auf
    """
    try:
        dm = get_data_manager()
        datasets = dm.list_datasets()

        return {"success": True, "datasets": datasets, "count": len(datasets)}

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Laden der Datasets: {str(e)}"
        )


@router.delete("/datasets/{dataset_id}")
async def remove_dataset(dataset_id: str):
    """
    Entfernt ein Dataset (verschiebt es ins Backup)
    """
    try:
        dm = get_data_manager()
        success = dm.remove_dataset(dataset_id)

        if success:
            return {
                "success": True,
                "message": f"Dataset '{dataset_id}' erfolgreich entfernt",
            }
        else:
            raise HTTPException(
                status_code=404, detail=f"Dataset '{dataset_id}' nicht gefunden"
            )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Entfernen des Datasets: {str(e)}"
        )


@router.get("/datasets/{dataset_id}")
async def get_dataset_info(dataset_id: str):
    """
    Lädt detaillierte Informationen zu einem Dataset
    """
    try:
        dm = get_data_manager()
        datasets = dm.list_datasets()

        dataset = next((d for d in datasets if d["id"] == dataset_id), None)
        if not dataset:
            raise HTTPException(
                status_code=404, detail=f"Dataset '{dataset_id}' nicht gefunden"
            )

        return {"success": True, "dataset": dataset}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Laden des Datasets: {str(e)}"
        )


@router.get("/stats")
async def get_data_stats():
    """
    Liefert Statistiken über alle Datasets
    """
    try:
        dm = get_data_manager()
        datasets = dm.list_datasets()

        if not datasets:
            return {
                "success": True,
                "stats": {
                    "total_datasets": 0,
                    "total_size_bytes": 0,
                    "data_types": {},
                    "tags": {},
                },
            }

        # Berechne Statistiken
        total_size = sum(d.get("size_bytes", 0) for d in datasets)
        data_types = {}
        all_tags = {}

        for dataset in datasets:
            # Datentypen zählen
            dtype = dataset.get("data_type", "unknown")
            data_types[dtype] = data_types.get(dtype, 0) + 1

            # Tags zählen
            for tag in dataset.get("tags", []):
                all_tags[tag] = all_tags.get(tag, 0) + 1

        return {
            "success": True,
            "stats": {
                "total_datasets": len(datasets),
                "total_size_bytes": total_size,
                "total_size_mb": round(total_size / (1024 * 1024), 2),
                "data_types": data_types,
                "tags": all_tags,
                "avg_size_mb": round((total_size / len(datasets)) / (1024 * 1024), 2)
                if datasets
                else 0,
            },
        }

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Berechnen der Statistiken: {str(e)}"
        )


@router.post("/datasets/{dataset_id}/process")
async def process_dataset(dataset_id: str, processing_type: str = Form("basic")):
    """
    Startet eine Verarbeitung für ein Dataset
    """
    try:
        dm = get_data_manager()
        datasets = dm.list_datasets()

        dataset = next((d for d in datasets if d["id"] == dataset_id), None)
        if not dataset:
            raise HTTPException(
                status_code=404, detail=f"Dataset '{dataset_id}' nicht gefunden"
            )

        # Hier könnte später echte Datenverarbeitung implementiert werden
        # Für jetzt geben wir nur eine Bestätigung zurück

        return {
            "success": True,
            "message": f"Verarbeitung '{processing_type}' für Dataset '{dataset_id}' gestartet",
            "processing_type": processing_type,
            "dataset_id": dataset_id,
            "status": "queued",
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Fehler beim Starten der Verarbeitung: {str(e)}"
        )
