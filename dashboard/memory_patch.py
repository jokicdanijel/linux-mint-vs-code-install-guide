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
