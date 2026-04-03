#!/usr/bin/env bash

set -e

echo "-----------------------------------"
echo "Task-Automatisierungs-Umgebung wird vorbereitet..."
echo "-----------------------------------"

# 1. Bash, Python3 und pip sicherstellen
sudo apt update
sudo apt install -y bash python3 python3-pip

# 2. Hilfstools für YAML/JSON
sudo apt install -y jq

# yq als YAML-Tool installieren (empfohlen: Python-Version)
pip3 install --user yq

# 3. Projektstruktur vorbereiten
cd ~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dashboard/

# Beispiel-Taskdatei anlegen, falls nicht vorhanden
if [ ! -f tasks.txt ]; then
  echo "Backend-Features testen" > tasks.txt
  echo "Beispiel-Datensatz validieren" >> tasks.txt
  echo "Neue UI-Funktionen testen" >> tasks.txt
  echo "UX-Feedback erfassen" >> tasks.txt
fi

# 4. Skripte erstellen und ausführbar machen
cat > tasks_to_markdown.sh <<'EOF'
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
EOF

cat > tasks_to_yaml_json.sh <<'EOF'
#!/usr/bin/env bash
TASKLIST="tasks.txt"
YAML_OUT="tasks.yaml"
JSON_OUT="tasks.json"
declare -A LABELS
declare -A PRIOS
declare -A OWNERS
LABELS["Backend"]="backend"
LABELS["Frontend"]="frontend"
LABELS["Test"]="testing"
LABELS["Doku"]="documentation"
LABELS["Security"]="security"
PRIOS["Backend"]=1
PRIOS["Frontend"]=2
PRIOS["Test"]=2
PRIOS["Doku"]=3
PRIOS["Security"]=1
OWNERS["Backend"]="danijel"
OWNERS["Frontend"]="lisa"
OWNERS["Test"]="mario"
OWNERS["Doku"]="anna"
OWNERS["Security"]="max"
echo "---" > "$YAML_OUT"
echo "[" > "$JSON_OUT"
COUNTER=1
FIRST=1
while IFS= read -r LINE; do
  [[ -z "$LINE" || "$LINE" =~ ^# ]] && continue
  LABEL="general"
  PRIO=2
  OWNER="n/a"
  for KEY in "${!LABELS[@]}"; do
    if [[ "$LINE" =~ ${KEY,,} || "$LINE" =~ ${KEY^} ]]; then
      LABEL=${LABELS[$KEY]}
      PRIO=${PRIOS[$KEY]}
      OWNER=${OWNERS[$KEY]}
      break
    fi
  done
  echo "- id: $COUNTER" >> "$YAML_OUT"
  echo "  title: \"$LINE\"" >> "$YAML_OUT"
  echo "  status: open" >> "$YAML_OUT"
  echo "  label: \"$LABEL\"" >> "$YAML_OUT"
  echo "  priority: $PRIO" >> "$YAML_OUT"
  echo "  owner: \"$OWNER\"" >> "$YAML_OUT"
  if [[ $FIRST -eq 0 ]]; then
    echo "," >> "$JSON_OUT"
  else
    FIRST=0
  fi
  echo "  {" >> "$JSON_OUT"
  echo "    \"id\": $COUNTER," >> "$JSON_OUT"
  echo "    \"title\": \"$LINE\"," >> "$JSON_OUT"
  echo "    \"status\": \"open\"," >> "$JSON_OUT"
  echo "    \"label\": \"$LABEL\"," >> "$JSON_OUT"
  echo "    \"priority\": $PRIO," >> "$JSON_OUT"
  echo "    \"owner\": \"$OWNER\"" >> "$JSON_OUT"
  echo -n "  }" >> "$JSON_OUT"
  COUNTER=$((COUNTER+1))
done < "$TASKLIST"
echo "" >> "$YAML_OUT"
echo "" >> "$JSON_OUT"
echo "]" >> "$JSON_OUT"
echo "Fertig: $YAML_OUT und $JSON_OUT"
EOF

chmod +x tasks_to_markdown.sh tasks_to_yaml_json.sh

echo "-----------------------------------"
echo "Alles bereit! Nutze:"
echo "  ./tasks_to_markdown.sh"
echo "  ./tasks_to_yaml_json.sh"
echo "im Ordner:"
pwd
echo "-----------------------------------"
