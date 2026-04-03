#!/usr/bin/env bash

# Backup-Skript für das Dashboard-Verzeichnis
# Erstellt ein komprimiertes Archiv mit Zeitstempel

BACKUP_DIR="../dashboard_backups"
SRC_DIR="$(pwd)"
DATE=$(date +"%Y%m%d_%H%M%S")
ARCHIVE_NAME="dashboard_backup_${DATE}.tar.gz"

mkdir -p "$BACKUP_DIR"
tar -czf "$BACKUP_DIR/$ARCHIVE_NAME" .

echo "Backup erstellt: $BACKUP_DIR/$ARCHIVE_NAME"
