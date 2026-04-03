: '
setup_modern_hyperdashboard.sh

Dieses Skript richtet die Entwicklungsumgebung für das Projekt "Modern Hyperdashboard" ein.

Funktionen:
- Überprüft, ob das Skript im richtigen Projektverzeichnis ausgeführt wird.
- Prüft, ob die benötigten Tools (python3, npm, docker, git) installiert sind.
- Definiert und prüft die wichtigsten Projektpfade.
- Macht das Setup-Skript ausführbar.
- Gibt Hinweise zu den nächsten Schritten und zur Entwicklung aus.

Verwendung:
    ./setup_modern_hyperdashboard.sh

Voraussetzungen:
- Bash Shell
- Installierte Tools: python3, npm, docker, git
- Korrekte Projektstruktur im angegebenen Verzeichnis

Autor: [Dein Name]
'
#!/usr/bin/env bash

set -eu

# Farben für Ausgaben
GREEN='\033[1;32m'
RED='\033[1;31m'
NC='\033[0m'

# Prüfe, ob Skript im richtigen Verzeichnis ausgeführt wird
if [[ ! -d "$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard" ]]; then
    echo -e "${RED}Projektverzeichnis nicht gefunden!${NC}"
    exit 1
fi

# Prüfe benötigte Tools
for tool in python3 npm docker git; do
    if ! command -v $tool &>/dev/null; then
        echo -e "${RED}Fehler: $tool ist nicht installiert!${NC}"
        exit 1
    fi
done

# Projektpfade
ROOT="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
BACKEND="$ROOT/backend"
FRONTEND="$ROOT/frontend"
DATA="$ROOT/data"
DOCS="$ROOT/docs"
TESTS="$ROOT/tests"
SCRIPTS="$ROOT/scripts"
CONFIG="$ROOT/config"

# ... (Rest deines Skripts bleibt unverändert) ...

# Make scripts executable
chmod +x "$ROOT/setup_modern_hyperdashboard.sh"

echo -e "\n${GREEN}🎉 Modernes Hyperdashboard Setup abgeschlossen!${NC}\n"
echo "📋 Nächste Schritte:"
echo "   1. cd $ROOT"
echo "   2. docker-compose up -d     # Startet alle Services"
echo "   3. http://localhost:3000    # Frontend Dashboard"
echo "   4. http://localhost:8000/docs # API Dokumentation"
echo ""
echo "🛠️ Entwicklung:"
echo "   • Backend: cd backend && python main.py"
echo "   • Frontend: cd frontend && npm start"
echo "   • Tests: pytest (backend) && npm test (frontend)"
echo ""
echo -e "${GREEN}✅ Projekt ist bereit für moderne Dashboard-Entwicklung!${NC}"
