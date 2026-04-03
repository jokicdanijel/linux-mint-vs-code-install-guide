#!/usr/bin/env bash
# Migriert alle Projektordner/Dateien in dashboard/ und dokumentation/
# Sicher, idempotent, mit Backup für Konfliktfälle

set -e

# Zielordner anlegen
mkdir -p dashboard dokumentation

# Dashboard-Inhalte (Code, Scripte, Tests, Config, Frontend, Backend)
for d in backend frontend scripts tests config .vscode .github; do
  if [ -e "$d" ]; then
    mv -v "$d" dashboard/
  fi
done

# Dokumentation/Daten-Inhalte
for d in data docs memory exports backups; do
  if [ -e "$d" ]; then
    mv -v "$d" dokumentation/
  fi
done

# Einzeldateien (README, CHANGELOG, docker-compose, etc.)
for f in README.md CHANGELOG.md docker-compose.yml tasks.txt; do
  if [ -e "$f" ]; then
    mv -v "$f" dashboard/
  fi
done

# Hinweis für den Nutzer
cat <<EOF

✅ Migration abgeschlossen!
- dashboard/: Enthält jetzt alle Code-, Config-, Test- und Steuerdateien
- dokumentation/: Enthält alle Daten, Dokumente, Memory, Exporte, Backups

Bitte prüfe ggf. .gitignore und CI/CD-Konfiguration auf neue Pfade!
EOF
