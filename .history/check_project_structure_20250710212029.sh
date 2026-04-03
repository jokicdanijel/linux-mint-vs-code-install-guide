#!/bin/bash
echo "$RANDOM"  # Supported in bash. No warnings.
# check_project_structure.sh
# Überprüft die Projektstruktur und gibt eine Erfolgsmeldung oder Fehler aus
set -e
ROOT="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
DASH="$ROOT/dashboard"
DOKU="$ROOT/dokumentation"
# 1. Vorbedingungen prüfen
if [ ! -d "$ROOT" ]; then
  echo "❌ Fehler: Projektpfad $ROOT existiert nicht!"
    exit 1
fi
