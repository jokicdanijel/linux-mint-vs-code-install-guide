#!/usr/bin/env bash

set -e

BASE="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"

echo "Starte alle Agenten & Dashboard..."

# Beispiel: CodeAgent starten (Python, mit venv)
if [ -d "$BASE/dashboard/codeagent/venv" ]; then
  echo "Starte CodeAgent..."
  cd "$BASE/dashboard/codeagent"
  source venv/bin/activate
  nohup python3 codeagent.py > $BASE/dashboard/codeagent/codeagent.log 2>&1 &
  deactivate
fi

# Beispiel: TelefonAgent starten (Python, mit venv)
if [ -d "$BASE/dashboard/telefonagent/venv" ]; then
  echo "Starte TelefonAgent..."
  cd "$BASE/dashboard/telefonagent"
  source venv/bin/activate
  nohup python3 telefonagent.py > $BASE/dashboard/telefonagent/telefonagent.log 2>&1 &
  deactivate
fi

# Beispiel: MailAgent starten (Python, mit venv)
if [ -d "$BASE/dashboard/mailagent/venv" ]; then
  echo "Starte MailAgent..."
  cd "$BASE/dashboard/mailagent"
  source venv/bin/activate
  nohup python3 mailagent.py > $BASE/dashboard/mailagent/mailagent.log 2>&1 &
  deactivate
fi

# Dashboard starten (z. B. React-Frontend und/oder Backend)
if [ -f "$BASE/dashboard/backend/start_backend.sh" ]; then
  echo "Starte Backend..."
  cd "$BASE/dashboard/backend"
  nohup ./start_backend.sh > backend.log 2>&1 &
fi

if [ -f "$BASE/dashboard/frontend/start_frontend.sh" ]; then
  echo "Starte Frontend..."
  cd "$BASE/dashboard/frontend"
  nohup ./start_frontend.sh > frontend.log 2>&1 &
fi

echo "Alle Agenten & Dashboard wurden im Hintergrund gestartet!"
