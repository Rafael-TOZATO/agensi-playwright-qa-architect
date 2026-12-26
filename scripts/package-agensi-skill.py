#!/usr/bin/env python3
"""Validate and package the Playwright QA Architect skill for Agensi."""
from pathlib import Path
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md",
    "README.md",
    "templates/api.spec.ts",
    "templates/ui-flow.spec.ts",
    "templates/test-matrix.md",
    "examples/sample-openapi.json",
]

def main():
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    if missing:
        print("FAIL missing: " + ", ".join(missing))
        return 1
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or not re.search(r"(?m)^name:\\s*playwright-qa-architect$", skill):
        print("FAIL invalid SKILL.md frontmatter")
        return 1
    if not re.search(r"(?m)^version:\\s*1\\.1\\.0$", skill):
        print("FAIL wrong skill version")
        return 1
    try:
        spec = json.loads((ROOT / "examples/sample-openapi.json").read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL invalid OpenAPI JSON: {exc}")
        return 1
    if spec.get("openapi") != "3.0.3" or "/api/health" not in spec.get("paths", {}):
        print("FAIL sample OpenAPI structure invalid")
        return 1
    if "SKILL.md" not in (ROOT / "README.md").read_text(encoding="utf-8"):
        print("FAIL README missing skill reference")
        return 1
    out = ROOT / "dist" / "playwright-qa-architect-1.1.0.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in REQUIRED:
            z.write(ROOT / rel, rel)
        # Preserve the existing animated identity asset in repository, but do not
        # inflate the installable skill package with a 3.4 MB README-only banner.
    with zipfile.ZipFile(out) as z:
        bad = z.testzip()
        names = set(z.namelist())
        if bad or "SKILL.md" not in names or any(n.startswith("agensi-playwright-qa-architect-main/") for n in names):
            print(f"FAIL zip integrity/root structure: {bad}")
            return 1
    print(f"PASS: {out} ({len(REQUIRED)} files), SKILL.md at root, JSON valid, ZIP integrity OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
