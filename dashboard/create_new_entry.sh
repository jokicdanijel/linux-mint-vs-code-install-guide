#!/usr/bin/env bash
if [ $# -ne 2 ]; then
  echo "Usage: \$0 <Kategorie> <titel>"
  exit 1
fi
Kategorie=\$1; titel=\$2
TS=\$(date -u +"%Y-%m-%dT%H-%M-%SZ")
filename="\${Kategorie}_\${titel}_\${TS}.md"
filename=\$(echo "\$filename" | tr '[:upper:]' '[:lower:]' | tr ' ' '_')
touch dokumentation/memory/entries/\$filename
echo "✅ Neue Datei: \$filename"
