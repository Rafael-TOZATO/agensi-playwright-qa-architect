#!/usr/bin/env python3
"""Validate and package the Playwright QA Architect skill for Agensi."""
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md",
    "README.md",
    "templates/api.spec.ts",
    "templates/ui-flow.spec.ts",
    "templates/test-matrix.md",
    "templates/examples/sample-openapi.json",
)

def main() -> int:
    validator = ROOT / "scripts" / "validate-skill-package.py"
    result = subprocess.run([sys.executable, str(validator)], cwd=ROOT)
    if result.returncode:
        return result.returncode
    output = ROOT / "dist" / "playwright-qa-architect-1.1.0.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in FILES:
            archive.write(ROOT / relative, arcname=relative)
    with zipfile.ZipFile(output, "r") as archive:
        names = set(archive.namelist())
        missing = [name for name in FILES if name not in names]
        bad = archive.testzip()
        if bad or missing or "SKILL.md" not in names:
            print(f"FAIL: invalid ZIP; bad={bad}; missing={missing}")
            return 1
        if any(name.startswith("agensi-playwright-qa-architect-main/") for name in names):
            print("FAIL: ZIP contains an unexpected nested repository directory")
            return 1
    print(f"PASS: generated {output} with {len(FILES)} files; SKILL.md at ZIP root; ZIP integrity OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
