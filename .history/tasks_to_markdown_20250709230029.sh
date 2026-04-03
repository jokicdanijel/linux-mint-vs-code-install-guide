#!/usr/bin/env bash

# Dateiname für Task-Liste
TASKLIST="tasks.txt"
# Zielordner für Issues
OUTPUT="generated_tasks"
mkdir -p "$OUTPUT"

COUNTER=1
while IFS= read -r LINE; do
  # Leere oder Kommentarzeilen überspringen
  [[ -z "$LINE" || "$LINE" =~ ^# ]] && continue

  # Dateinamen aus Task generieren (nur Kleinbuchstaben und Unterstriche)
  TITLE=$(echo "$LINE" | tr '[:upper:]' '[:lower:]' | sed 's/ /_/g' | tr -cd 'a-z0-9_')
  FILENAME="task_${COUNTER}_${TITLE}.md"
  echo "# Task $COUNTER: $LINE" > "$OUTPUT/$FILENAME"
  echo "" >> "$OUTPUT/$FILENAME"
  echo "- [ ] Status: offen" >> "$OUTPUT/$FILENAME"
  COUNTER=$((COUNTER+1))
done <<EOF
Backend-Features testen
Beispiel-Datensatz validieren
Neue UI-Funktionen testen
UX-Feedback erfassen
Automatisierte Tests ausführen
EOF

echo "Alle Tasks als einzelne Markdown-Dateien unter $OUTPUT/ erstellt!"
