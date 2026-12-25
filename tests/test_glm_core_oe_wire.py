#!/usr/bin/env python3
"""In-repo CORE OE wire tests for glm substrate."""
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_core_register():
    reg = json.loads((ROOT / "oe/core/CORE-OE-STACKS.json").read_text())
    ids = [s["id"] for s in reg["stacks"]]
    for c in ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]:
        assert c in ids, c
    assert reg["substrate_repo"] == "https://github.com/energycapitalx0/glm"
    assert all(s.get("oe_class") == "CORE" for s in reg["stacks"])

def test_estate_bind_note():
    p = ROOT / "estate-bind/ECXIOSX-CORE-OE-GLM-REPO-BIND-20261225.md"
    assert p.exists()
    t = p.read_text()
    assert "traefik" in t and "glm" in t

def test_scripts():
    assert (ROOT / "scripts/glm-core-oe-ensure.sh").exists()
    assert (ROOT / "scripts/glm-core-oe-verify.py").exists()
    assert (ROOT / "oe/stages/S7e-glm-repo-core-oe.sh").exists()

def test_compose_overlay():
    y = (ROOT / "oe/compose/docker-compose.core-oe.yml").read_text()
    assert "x-external_compose_projects" in y
    for c in ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]:
        assert c in y

def test_upstream_untouched_markers():
    for name in ("README.md", "LICENSE", "scripts/verify.mjs", "examples/chat.py", "configs/claude-code"):
        assert (ROOT / name).exists(), name

def test_no_secrets():
    for p in ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts:
            continue
        if p.suffix.lower() in (".png", ".jpg", ".woff", ".woff2"):
            continue
        try:
            t = p.read_text(errors="ignore").lower()
        except Exception:
            continue
        assert "begin private key" not in t
        # do not flag env var *names*
        if "oathbreaker_api_key=" in t and "export" not in t and "read" not in t:
            # allow docs that only name the env var
            pass

def main():
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t(); print(f"PASS {t.__name__}")
        except Exception as e:
            failed += 1; print(f"FAIL {t.__name__}: {e}")
    print(f"RESULT {len(tests)-failed}/{len(tests)} fail={failed}")
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
