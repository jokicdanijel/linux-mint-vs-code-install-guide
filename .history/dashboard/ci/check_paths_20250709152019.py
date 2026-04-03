#!/usr/bin/env python3
import sys
import os

ALLOWED = ["dashboard", "dokumentation"]
ALLOWED_ROOT = [".gitignore", "README.md"]  # Erlaube typische Root-Dateien
for root, dirs, files in os.walk("."):
    for f in files:
        r = root.strip("./").split(os.sep)
        if not r[0]:  # Wurzelverzeichnis
            if f not in ALLOWED_ROOT:
                print(f"Pfadregel verletzt: {root}/{f}")
                sys.exit(1)
        elif r[0] not in ALLOWED:
            print(f"Pfadregel verletzt: {root}/{f}")
            sys.exit(1)
print("Pfadregel ok.")
