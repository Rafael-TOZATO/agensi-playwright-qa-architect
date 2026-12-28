#!/usr/bin/env python3
"""Structural validation for the Playwright QA Architect Agensi package."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "SKILL.md",
    "README.md",
    "templates/api.spec.ts",
    "templates/ui-flow.spec.ts",
    "templates/test-matrix.md",
    "templates/examples/sample-openapi.json",
)

def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        print("FAIL: missing files: " + ", ".join(missing))
        return 1

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or not re.search(r"(?m)^name: playwright-qa-architect$", skill):
        print("FAIL: SKILL.md frontmatter/name invalid")
        return 1
    if not re.search(r"(?m)^version: 1\.1\.0$", skill):
        print("FAIL: SKILL.md version must be 1.1.0")
        return 1

    quick_start = skill.split("## Início rápido", 1)
    if len(quick_start) != 2:
        print("FAIL: SKILL.md is missing the top-level quick-start guide")
        return 1
    for command in ("npm init playwright@latest", "npm install --save-dev @playwright/test", "npx playwright install", "npx playwright test", "npx playwright show-report"):
        if command not in quick_start[1]:
            print(f"FAIL: quick-start guide is missing command: {command}")
            return 1

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in ("templates/api.spec.ts", "templates/ui-flow.spec.ts", "templates/test-matrix.md"):
        if path not in readme:
            print(f"FAIL: README does not reference {path}")
            return 1

    try:
        spec = json.loads((ROOT / "templates/examples/sample-openapi.json").read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        print(f"FAIL: sample OpenAPI JSON invalid: {exc}")
        return 1
    if spec.get("openapi") != "3.0.3" or "/api/health" not in spec.get("paths", {}):
        print("FAIL: sample OpenAPI document is missing required structure")
        return 1
    security = spec.get("components", {}).get("securitySchemes", {}).get("BearerAuth", {})
    if security.get("type") != "http" or security.get("scheme") != "bearer":
        print("FAIL: sample BearerAuth security scheme missing")
        return 1

    api_test = (ROOT / "templates/api.spec.ts").read_text(encoding="utf-8")
    ui_test = (ROOT / "templates/ui-flow.spec.ts").read_text(encoding="utf-8")
    if "401, 403" not in api_test or "toBeVisible()" not in ui_test:
        print("FAIL: template quality assertions missing")
        return 1
    print(f"PASS: {len(REQUIRED)} required files, skill metadata, README paths, OpenAPI JSON/security, and test assertions")
    return 0

if __name__ == "__main__":
    sys.exit(main())
