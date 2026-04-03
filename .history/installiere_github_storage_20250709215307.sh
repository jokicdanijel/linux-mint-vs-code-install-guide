#!/usr/bin/env bash

set -e

# 1. Absoluter Projektpfad
ROOT="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
DASH="$ROOT/dashboard"
DOKU="$ROOT/dokumentation"
MEM="$DOKU/memory/entries"

# 2. Vorbedingungen prüfen
if [ ! -d "$ROOT" ]; then
  echo "❌ Projektpfad $ROOT existiert nicht!"
  exit 1
fi

if [ ! -d "$DASH" ] || [ ! -d "$DOKU" ]; then
  echo "❌ dashboard/ oder dokumentation/ fehlt!"
  exit 2
fi

# 3. Git initialisieren (wenn noch nicht)
cd "$ROOT"
if [ ! -d .git ]; then
  git init
  echo "✅ Git-Repository initialisiert."
fi

# 4. .gitignore anlegen (falls fehlt)
cat <<EOF > .gitignore
# Backup & temporäre Dateien
*.pyc
__pycache__/
dokumentation/memory/backup/
*.zip
*.tmp
EOF

# 5. Pre-Commit-Hook für Pfadregeln setzen
HOOK="$ROOT/.git/hooks/pre-commit"
cat <<'EOS' > "$HOOK"
#!/usr/bin/env bash
ROOT="~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard"
for f in $(git diff --cached --name-only); do
  if [[ ! "$f" =~ ^dashboard/ && ! "$f" =~ ^dokumentation/ ]]; then
    echo "❌ Verbotener Pfad: $f (nur dashboard/ und dokumentation/ erlaubt)"
    exit 1
  fi
done
EOS
chmod +x "$HOOK"

# 6. Speicherstruktur vorbereiten
mkdir -p "$MEM"
mkdir -p "$DOKU/memory/backup"

# 7. Vorlage: create_new_entry.sh bereitstellen
cat <<'EOC' > "$ROOT/dashboard/create_new_entry.sh"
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
EOC
chmod +x "$ROOT/dashboard/create_new_entry.sh"

# 8. Vorlage: memory_patch.py bereitstellen
cat <<'EOP' > "$ROOT/dashboard/memory_patch.py"
#!/usr/bin/env python3
import os, re, json, zipfile
from datetime import datetime

MEMORY_DIR="dokumentation/memory/entries"
INDEX_JSON="dokumentation/memory/index.json"
INDEX_MD="dokumentation/memory/index.md"
FNAME_REGEX=re.compile(r"^(prompt|section|overview|doc|spec|log)_[a-z0-9_]+_[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}-[0-9]{2}-[0-9]{2}Z\.md$")

def backup_index():
    ts=datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    os.makedirs("dokumentation/memory/backup", exist_ok=True)
    if os.path.exists(INDEX_JSON):
        os.rename(INDEX_JSON, f"dokumentation/memory/backup/index_{ts}.json")
    if os.path.exists(INDEX_MD):
        os.rename(INDEX_MD, f"dokumentation/memory/backup/index_{ts}.md")

def import_zip(zippath):
    with zipfile.ZipFile(zippath) as z:
        for fname in z.namelist():
            base=os.path.basename(fname)
            if not fname.endswith(".md") or fname.startswith("."):
                continue
            if not FNAME_REGEX.match(base):
                continue
            target=os.path.join(MEMORY_DIR, base)
            if os.path.exists(target):
                continue
            z.extract(fname, "/tmp")
            os.rename(os.path.join("/tmp", fname), target)

def build_index():
    entries=[]
    for f in sorted(os.listdir(MEMORY_DIR), reverse=True):
        if not FNAME_REGEX.match(f): continue
        ts=f.rsplit("_",1)[1].replace(".md","")
        cat=f.split("_",1)[0]
        title="_".join(f.split("_")[1:-1])
        entries.append({"fname":f,"category":cat,"title":title,"timestamp":ts})
    with open(INDEX_JSON,"w",encoding="utf-8") as jf:
        json.dump({"last_update":datetime.utcnow().isoformat()+"Z","files":entries},jf,indent=2)
    with open(INDEX_MD,"w",encoding="utf-8") as mf:
        mf.write("# 📘 Memory Index\n\n")
        mf.write("| Datei | Kategorie | Titel | Timestamp |\n")
        mf.write("|---|---|---|---|\n")
        for e in entries:
            mf.write(f"| [{e['fname']}](entries/{e['fname']}) | {e['category']} | {e['title']} | {e['timestamp']} |\n")

if __name__=="__main__":
    import sys
    if len(sys.argv)!=2: sys.exit(1)
    backup_index(); import_zip(sys.argv[1]); build_index()
EOP
chmod +x "$ROOT/dashboard/memory_patch.py"

# 9. Erst-Commit vorbereiten
git add .gitignore dashboard/ dokumentation/
git commit -m "Initialisiere Speicherstruktur und Vorlagen für Hyperdashboard-Speichersystem"

echo "✅ GitHub-Speichersystem ist bereit für Push & weitere Nutzung."
echo "Nächster Schritt: 'git remote add origin <URL>' & 'git push -u origin main'"
