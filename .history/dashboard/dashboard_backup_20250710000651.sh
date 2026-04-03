#!/usr/bin/env bash

set -e
SRC_DIR="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
BACKUP_DIR="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/backup"
TS=$(date -u +"%Y-%m-%dT%H-%M-%SZ")
FILENAME="dashboard_backup_${TS}.zip"

mkdir -p "$BACKUP_DIR"

cd "$SRC_DIR"
zip -r "$BACKUP_DIR/$FILENAME" . -x "backup/*"

echo "✅ Backup erstellt: $BACKUP_DIR/$FILENAME"

