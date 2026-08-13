#!/usr/bin/env python3
"""Verify every relative markdown link in the library resolves."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
broken, checked = [], 0

for dirpath, _, files in os.walk(ROOT):
    if any(p in dirpath for p in (".git", "site", "dist", "tools")):
        continue
    for f in files:
        if not f.endswith(".md"):
            continue
        path = os.path.join(dirpath, f)
        text = open(path, encoding="utf-8").read()
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
            if target.startswith(("http", "#", "mailto:")):
                continue
            checked += 1
            resolved = os.path.normpath(os.path.join(dirpath, target))
            if not os.path.exists(resolved):
                broken.append(f"{os.path.relpath(path, ROOT)} → {target}")

if broken:
    print(f"{len(broken)} broken link(s):")
    for b in broken:
        print("  " + b)
    sys.exit(1)
print(f"ok — {checked} relative links resolve")
