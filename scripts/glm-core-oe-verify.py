#!/usr/bin/env python3
"""Verify glm CORE OE wire."""
from __future__ import annotations
import json, sys
from pathlib import Path

def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/github-energycapitalx0/glm"),
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-GLM-REPO-WIRE-20261225"),
    ]
    reg = None
    path = None
    for r in roots:
        for rel in ("oe/core/CORE-OE-STACKS.json", "registers/CORE-OE-STACKS.json"):
            p = r / rel
            if p.exists():
                reg = json.loads(p.read_text()); path = p; break
        if reg:
            break
    if not reg:
        print("FAIL no register"); return 1
    print("register", path)
    ids = [s["id"] for s in reg.get("stacks", [])]
    need = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]
    miss = [n for n in need if n not in ids]
    print("ids", ids)
    print("substrate", reg.get("substrate_repo"))
    print("all_core_up", reg.get("all_core_up"))
    if miss:
        print("FAIL missing", miss); return 1
    if reg.get("substrate_repo") != "https://github.com/energycapitalx0/glm":
        print("FAIL substrate"); return 1
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
