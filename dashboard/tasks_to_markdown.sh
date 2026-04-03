#!/usr/bin/env bash
TASKLIST="tasks.txt"
OUTPUT="generated_tasks"
mkdir -p "$OUTPUT"
COUNTER=1
while IFS= read -r LINE; do
  [[ -z "$LINE" || "$LINE" =~ ^# ]] && continue
  TITLE=$(echo "$LINE" | tr '[:upper:]' '[:lower:]' | sed 's/ /_/g' | tr -cd 'a-z0-9_')
  FILENAME="task_${COUNTER}_${TITLE}.md"
  echo "# Task $COUNTER: $LINE" > "$OUTPUT/$FILENAME"
  echo "" >> "$OUTPUT/$FILENAME"
  echo "- [ ] Status: offen" >> "$OUTPUT/$FILENAME"
  COUNTER=$((COUNTER+1))
done < "$TASKLIST"
echo "Alle Tasks als einzelne Markdown-Dateien unter $OUTPUT/ erstellt!"
