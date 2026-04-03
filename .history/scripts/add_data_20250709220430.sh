#!/bin/bash

# =============================================================================
# Neue Daten zum Hyperdashboard-Projekt hinzufügen
# =============================================================================
# Dieses Script bietet eine einfache Benutzeroberfläche zum Hinzufügen neuer 
# Daten zum Projekt mit automatischer Organisation und Dokumentation.
# =============================================================================

set -e  # Beende bei Fehlern

# Farben für bessere Ausgabe
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Projekt-Root ermitteln
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" &> /dev/null && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DATA_MANAGER="$SCRIPT_DIR/add_new_data.py"

echo -e "${BLUE}=== Hyperdashboard Daten-Manager ===${NC}"
echo -e "Projektverzeichnis: ${PROJECT_ROOT}"
echo

# Überprüfe ob Python verfügbar ist
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python3 ist nicht verfügbar!${NC}"
    exit 1
fi

# Überprüfe ob Data Manager existiert
if [[ ! -f "$DATA_MANAGER" ]]; then
    echo -e "${RED}❌ Data Manager Script nicht gefunden: $DATA_MANAGER${NC}"
    exit 1
fi

# Funktion: Hilfe anzeigen
show_help() {
    echo -e "${BLUE}Verwendung:${NC}"
    echo "  $0 add <name> <quelle> [optionen]  - Neue Daten hinzufügen"
    echo "  $0 list                           - Alle Datasets auflisten"
    echo "  $0 remove <dataset_id>            - Dataset entfernen"
    echo "  $0 interactive                    - Interaktiver Modus"
    echo "  $0 help                           - Diese Hilfe anzeigen"
    echo
    echo -e "${BLUE}Optionen für 'add':${NC}"
    echo "  -d, --description <text>  - Beschreibung des Datasets"
    echo "  -t, --type <typ>          - Datentyp (csv, json, api, database, etc.)"
    echo "  --tags <tag1,tag2>        - Komma-getrennte Liste von Tags"
    echo
    echo -e "${BLUE}Beispiele:${NC}"
    echo "  $0 add sales_data /path/to/sales.csv -d \"Verkaufsdaten Q1 2024\" -t csv --tags sales,quarterly"
    echo "  $0 add api_logs ./logs/ -d \"API Logs vom Server\" -t logs --tags api,monitoring"
    echo "  $0 interactive"
}

# Funktion: Interaktiver Modus
interactive_mode() {
    echo -e "${YELLOW}🔧 Interaktiver Modus${NC}"
    echo
    
    # Name eingeben
    while true; do
        read -p "Name des Datasets: " dataset_name
        if [[ -n "$dataset_name" ]]; then
            break
        fi
        echo -e "${RED}Bitte geben Sie einen Namen ein.${NC}"
    done
    
    # Quelle eingeben
    while true; do
        read -p "Pfad zur Quelle (Datei oder Verzeichnis): " source_path
        if [[ -e "$source_path" ]]; then
            break
        fi
        echo -e "${RED}Pfad existiert nicht: $source_path${NC}"
    done
    
    # Beschreibung eingeben
    read -p "Beschreibung (optional): " description
    
    # Datentyp eingeben
    echo -e "${BLUE}Verfügbare Datentypen:${NC} csv, json, xml, api, database, logs, images, documents, other"
    read -p "Datentyp [general]: " data_type
    data_type=${data_type:-general}
    
    # Tags eingeben
    read -p "Tags (komma-getrennt, optional): " tags_input
    
    # Zusammenfassung anzeigen
    echo
    echo -e "${YELLOW}=== Zusammenfassung ===${NC}"
    echo "Name: $dataset_name"
    echo "Quelle: $source_path"
    echo "Beschreibung: $description"
    echo "Typ: $data_type"
    echo "Tags: $tags_input"
    echo
    
    read -p "Fortfahren? (j/N): " confirm
    if [[ ! "$confirm" =~ ^[jJ]$ ]]; then
        echo "Abgebrochen."
        exit 0
    fi
    
    # Data Manager aufrufen
    cmd_args=("$dataset_name" "$source_path")
    
    if [[ -n "$description" ]]; then
        cmd_args+=("--description" "$description")
    fi
    
    if [[ -n "$data_type" && "$data_type" != "general" ]]; then
        cmd_args+=("--type" "$data_type")
    fi
    
    if [[ -n "$tags_input" ]]; then
        # Tags aufteilen und formatieren
        IFS=',' read -ra TAGS <<< "$tags_input"
        for tag in "${TAGS[@]}"; do
            tag=$(echo "$tag" | xargs)  # Whitespace entfernen
            if [[ -n "$tag" ]]; then
                cmd_args+=("--tags" "$tag")
            fi
        done
    fi
    
    echo -e "${BLUE}Führe aus: python3 $DATA_MANAGER add ${cmd_args[*]}${NC}"
    python3 "$DATA_MANAGER" add "${cmd_args[@]}"
}

# Funktion: Quick-Add für häufige Datentypen
quick_add() {
    echo -e "${YELLOW}🚀 Quick-Add Modus${NC}"
    echo
    echo "Verfügbare Quick-Add Optionen:"
    echo "1. CSV-Datei"
    echo "2. JSON-Datei"
    echo "3. Log-Verzeichnis"
    echo "4. API-Dump"
    echo "5. Dokumente"
    echo "6. Bilder"
    echo "7. Benutzerdefiniert"
    echo
    
    read -p "Wählen Sie eine Option (1-7): " option
    
    case $option in
        1)
            read -p "Pfad zur CSV-Datei: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type csv --tags data,csv
            ;;
        2)
            read -p "Pfad zur JSON-Datei: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type json --tags data,json
            ;;
        3)
            read -p "Pfad zum Log-Verzeichnis: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type logs --tags logs,monitoring
            ;;
        4)
            read -p "Pfad zum API-Dump: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type api --tags api,data
            ;;
        5)
            read -p "Pfad zu Dokumenten: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type documents --tags documents,text
            ;;
        6)
            read -p "Pfad zu Bildern: " source_path
            read -p "Name des Datasets: " dataset_name
            read -p "Beschreibung: " description
            python3 "$DATA_MANAGER" add "$dataset_name" "$source_path" --description "$description" --type images --tags images,media
            ;;
        7)
            interactive_mode
            ;;
        *)
            echo -e "${RED}Ungültige Option.${NC}"
            exit 1
            ;;
    esac
}

# Hauptlogik
case "${1:-}" in
    "add")
        shift
        if [[ $# -lt 2 ]]; then
            echo -e "${RED}❌ Fehler: Name und Quelle sind erforderlich${NC}"
            show_help
            exit 1
        fi
        
        echo -e "${GREEN}➕ Füge neue Daten hinzu...${NC}"
        python3 "$DATA_MANAGER" add "$@"
        ;;
        
    "list")
        echo -e "${GREEN}📋 Verfügbare Datasets:${NC}"
        python3 "$DATA_MANAGER" list
        ;;
        
    "remove")
        if [[ $# -lt 2 ]]; then
            echo -e "${RED}❌ Fehler: Dataset-ID ist erforderlich${NC}"
            show_help
            exit 1
        fi
        
        echo -e "${YELLOW}🗑️  Entferne Dataset: $2${NC}"
        python3 "$DATA_MANAGER" remove "$2"
        ;;
        
    "interactive")
        interactive_mode
        ;;
        
    "quick")
        quick_add
        ;;
        
    "help"|"-h"|"--help")
        show_help
        ;;
        
    "")
        echo -e "${YELLOW}Keine Aktion angegeben. Verfügbare Optionen:${NC}"
        echo "1. Interaktiver Modus"
        echo "2. Quick-Add"
        echo "3. Hilfe anzeigen"
        echo "4. Datasets auflisten"
        echo
        read -p "Wählen Sie eine Option (1-4): " choice
        
        case $choice in
            1) interactive_mode ;;
            2) quick_add ;;
            3) show_help ;;
            4) python3 "$DATA_MANAGER" list ;;
            *) echo -e "${RED}Ungültige Option.${NC}"; exit 1 ;;
        esac
        ;;
        
    *)
        echo -e "${RED}❌ Unbekannte Aktion: $1${NC}"
        show_help
        exit 1
        ;;
esac

echo
echo -e "${GREEN}✅ Vorgang abgeschlossen!${NC}"

# Zeige aktuellen Status
echo
echo -e "${BLUE}📊 Aktueller Datenbestand:${NC}"
python3 "$DATA_MANAGER" list | tail -n 5
