#!/usr/bin/env bash

MEMORY_DIR="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
mkdir -p "$MEMORY_DIR"

# Titel-Liste (hier nur exemplarisch, bitte mit allen 150 Titeln/Beschreibungen aus deiner Liste ergänzen!)
titles=(
    "parse_request|Parse Request: Analyse einer neuen Nutzeranfrage"
    "load_memory|Memory laden: Laden des Memory-Index und Einträge"
    "code_scan|Code-Scan: Quellcode-Scan im dashboard/"
    "fusion_struktur|Fusion & Struktur: Zusammenführen von Memory und Code"
    "compose_output|Compose Output: Enddokument im vorgeschriebenen Format"
    "validate_paths|Pfad- und Namenskonformität prüfen"
    "save_document|Dokument speichern: Output im richtigen Ordner"
    "error_handling|Fehlerbehandlung und Protokoll"
    "final_output|Erstellung der finalen Prompt-Datei"
    "checklist_done|Checkliste abhaken: §3 abarbeiten"
    # ... bis 150 ergänzen!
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