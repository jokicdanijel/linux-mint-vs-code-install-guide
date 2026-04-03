#!/usr/bin/env python3

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .src.routes.api import router as api_router
import uvicorn
import os

app = FastAPI(
    title="Hyperdashboard Projektkoordinator",
    description="Backend-API für das Hyperdashboard – Status, Memory, Automatisierung.",
    version="0.1.0",
)

# Statische Dateien (Frontend)
static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# API-Routen
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run(
        "pt-projektkoordinator.main:app", host="0.0.0.0", port=8000, reload=True
    )
