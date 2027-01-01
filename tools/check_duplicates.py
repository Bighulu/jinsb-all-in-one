#!/usr/bin/env python3
"""Compare other jinsb sources against this repo and report duplicates / new.

Usage:
    python3 tools/check_duplicates.py <repo.json URL or local file> [...]

Comparison is by package id, against this repo's repo.json (next to tools/).
Only reads JSON; never executes tweak code.
"""
import json
import os
import sys
import urllib.request


def load_packages(src):
    if src.startswith(("http://", "https://")):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
    else:
        with open(src, encoding="utf-8") as f:
            data = json.load(f)
    return data.get("packages", [])


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mine = {p["id"]: p for p in load_packages(os.path.join(here, "repo.json"))}
    print(f"This repo: {len(mine)} packages")
    for src in argv:
        try:
            pkgs = load_packages(src)
        except Exception as e:
            print(f"\n{src}: FAILED to load ({e})")
            continue
        dup = [p for p in pkgs if p.get("id") in mine]
        new = [p for p in pkgs if p.get("id") not in mine]
        print(f"\n{src}: {len(pkgs)} packages, {len(dup)} duplicates, {len(new)} new")
        if dup:
            print("  duplicates (already included):")
            for p in dup:
                print(f"    - {p.get('name')} ({p.get('id')}) v{p.get('version')}"
                      f"  [here: {mine[p['id']].get('name')} v{mine[p['id']].get('version')}]")
        if new:
            print("  new (not included yet):")
            for p in new:
                print(f"    + {p.get('name')} ({p.get('id')}) v{p.get('version')}"
                      f" by {p.get('author')}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
