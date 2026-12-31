#!/usr/bin/env python3
"""Validate and package the Playwright QA Architect skill for Agensi."""
from pathlib import Path
import argparse
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md", "README.md", "templates/api.spec.ts", "templates/ui-flow.spec.ts",
    "templates/security.spec.ts", "templates/accessibility.spec.ts",
    "templates/test-matrix.md", "templates/security-checklist.md",
    "templates/accessibility-checklist.md", "templates/examples/sample-openapi.json", "docs/HOMOLOGACAO-E-ESCOPO-DE-VALIDACAO.md",
)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "playwright-qa-architect-1.2.0.zip")
    args = parser.parse_args()
    output = args.output if args.output.is_absolute() else ROOT / args.output

    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate-skill-package.py")], cwd=ROOT)
    if result.returncode:
        return result.returncode
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in FILES:
            archive.write(ROOT / relative, arcname=relative)
    with zipfile.ZipFile(output, "r") as archive:
        names = set(archive.namelist())
        missing = [name for name in FILES if name not in names]
        bad = archive.testzip()
        unsafe = [name for name in names if name.startswith("/") or ".." in Path(name).parts]
        if bad or missing or unsafe or "SKILL.md" not in names:
            print(f"FAIL: invalid ZIP; bad={bad}; missing={missing}; unsafe={unsafe}")
            return 1
    print(f"PASS: generated {output} with {len(FILES)} files; SKILL.md at ZIP root; ZIP integrity OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
