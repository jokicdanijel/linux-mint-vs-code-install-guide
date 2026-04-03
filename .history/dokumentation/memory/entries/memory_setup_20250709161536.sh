#!/usr/bin/env bash

MEMORY_DIR="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
mkdir -p "$MEMORY_DIR"

# Titel-Liste für die Szenen
titles=(
    # ... wie gehabt ...
)

for i in $(seq 1 150); do
    idx=$((i-1))
    if [ $idx -lt ${#titles[@]} ]; then
        entry="${titles[$idx]}"
    else
        entry="szene_$i|Arbeitsschritt $i"
    fi
    key="${entry%%|*}"
    desc="${entry#*|}"

    timestamp=$(date -u +"%Y-%m-%dT%H-%M-%SZ")
    fname="prompt_${key}_${timestamp}.md"

    cat > "$MEMORY_DIR/$fname" <<EOF
# $desc

**Szene:** $i / 150  
**Dateiname:** $fname  
**Erstellt am:** $timestamp  
**Pfad:** $MEMORY_DIR/$fname

## Inhalt  
- [ ] Hier dokumentierst du den jeweiligen Arbeitsschritt, alle Events, Ergebnisse und ggf. Fehler.

---
EOF

    sleep 1
done

echo "✅ Alle 150 Memory-Dokumentationsdateien automatisch angelegt in:"
echo "$MEMORY_DIR"