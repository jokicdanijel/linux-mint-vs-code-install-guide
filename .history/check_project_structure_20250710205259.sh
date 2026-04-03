#!/usr/bin/env bash

ROOT_DIR="$(dirname "$0")"
cd "$ROOT_DIR" || { echo "❌ Projektstamm nicht gefunden!"; exit 1; }

EXPECTED1="dashboard"
EXPECTED2="dokumentation"

dirs=($(find . -maxdepth 1 -type d | sed 's|./||' | grep -v '^$' | sort))

if [ "${#dirs[@]}" -ne 2 ] || [[ ! " ${dirs[*]} " =~ " $EXPECTED1 " ]] || [[ ! " ${dirs[*]} " =~ " $EXPECTED2 " ]]; then
  echo "❌ Fehler: Es dürfen nur die Ordner '$EXPECTED1/' und '$EXPECTED2/' im Projektstamm liegen!"
  echo "Gefunden:"
  printf ' - %s\n' "${dirs[@]}"
  exit 2
else
  echo "✅ Projektstruktur korrekt: Nur '$EXPECTED1/' und '$EXPECTED2/' sind vorhanden."
fi
