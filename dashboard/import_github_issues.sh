#!/usr/bin/env bash

# KONFIGURATION
OWNER=jokicdanijel"          # <-- Anpassen!
REPO="projekt_1_hyperdashboarde"                 # <-- Anpassen!
TASKS="tasks.json"

if [ -z "$GH_TOKEN" ]; then
  echo "Bitte setze zuerst die Umgebungsvariable GH_TOKEN auf deinen GitHub Token!"
  exit 1
fi

if [ ! -f "$TASKS" ]; then
  echo "Datei $TASKS nicht gefunden!"
  exit 2
fi

ISSUE_URL="https://api.github.com/repos/$OWNER/$REPO/issues"

echo "Importiere Issues aus $TASKS nach $OWNER/$REPO ..."
COUNT=0

jq -c '.[]' "$TASKS" | while read -r TASK; do
  TITLE=$(echo "$TASK" | jq -r '.title')
  BODY="Status: $(echo "$TASK" | jq -r '.status')"
  LABELS=$(echo "$TASK" | jq -r '.label')
  # Labels als JSON-Array formatieren
  LABELS_JSON="[$(echo "$LABELS" | sed 's/"/\\"/g' | awk '{print "\"" $0 "\""}')]"
  # Owner als Assignee setzen, falls gewünscht
  ASSIGNEE=$(echo "$TASK" | jq -r '.owner')
  [ "$ASSIGNEE" == "n/a" ] && ASSIGNEE=""

  # Baue JSON-Body für Issue-API
  JSON=$(jq -n \
    --arg title "$TITLE" \
    --arg body "$BODY" \
    --argjson labels "$LABELS_JSON" \
    --arg assignee "$ASSIGNEE" \
    '{
      title: $title,
      body: $body,
      labels: $labels
    } + (if $assignee != "" then {assignees: [$assignee]} else {} end)'
  )

  # Issue erstellen via GitHub API
  curl -s -H "Authorization: token $GH_TOKEN" \
       -H "Accept: application/vnd.github+json" \
       -X POST "$ISSUE_URL" \
       -d "$JSON"

  COUNT=$((COUNT+1))
  echo "Issue $COUNT erstellt: $TITLE"
  sleep 1  # GitHub API Limit beachten
done

echo "Fertig! $COUNT Issues importiert."

