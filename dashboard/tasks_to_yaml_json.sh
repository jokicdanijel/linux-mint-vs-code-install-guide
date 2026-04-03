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
