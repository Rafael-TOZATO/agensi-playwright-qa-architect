#!/usr/bin/env python3
"""Structural and content validation for the Playwright QA Architect package."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "SKILL.md", "README.md", "templates/api.spec.ts", "templates/ui-flow.spec.ts",
    "templates/security.spec.ts", "templates/accessibility.spec.ts",
    "templates/test-matrix.md", "templates/security-checklist.md",
    "templates/accessibility-checklist.md", "templates/examples/sample-openapi.json",
    "scripts/test-skill-package.py", "docs/HOMOLOGACAO-E-ESCOPO-DE-VALIDACAO.md",
)

def fail(message: str) -> int:
    print("FAIL: " + message)
    return 1


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        return fail("missing files: " + ", ".join(missing))

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or not re.search(r"(?m)^name: playwright-qa-architect$", skill):
        return fail("SKILL.md frontmatter/name invalid")
    if not re.search(r"(?m)^version: 1\.2\.0$", skill):
        return fail("SKILL.md version must be 1.2.0")

    quick_start = skill.split("## Início rápido", 1)
    if len(quick_start) != 2:
        return fail("SKILL.md is missing the top-level quick-start guide")
    for command in (
        "npm init playwright@latest", "npm install --save-dev @playwright/test",
        "npx playwright install", "npx playwright test", "npx playwright show-report",
        "npm install --save-dev @axe-core/playwright",
    ):
        if command not in quick_start[1]:
            return fail(f"quick-start guide is missing command: {command}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in REQUIRED:
        if (path.startswith("templates/") or path.startswith("docs/")) and path not in readme:
            return fail(f"README does not reference {path}")

    try:
        spec = json.loads((ROOT / "templates/examples/sample-openapi.json").read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return fail(f"sample OpenAPI JSON invalid: {exc}")
    if not str(spec.get("openapi", "")).startswith("3.") or "/api/health" not in spec.get("paths", {}):
        return fail("sample OpenAPI document is missing required structure")
    security = spec.get("components", {}).get("securitySchemes", {}).get("BearerAuth", {})
    if security.get("type") != "http" or security.get("scheme") != "bearer":
        return fail("sample BearerAuth security scheme missing")

    api_test = (ROOT / "templates/api.spec.ts").read_text(encoding="utf-8")
    ui_test = (ROOT / "templates/ui-flow.spec.ts").read_text(encoding="utf-8")
    security_test = (ROOT / "templates/security.spec.ts").read_text(encoding="utf-8")
    accessibility_test = (ROOT / "templates/accessibility.spec.ts").read_text(encoding="utf-8")
    if "401, 403" not in api_test or "toBeVisible()" not in ui_test:
        return fail("API/UI template assertions missing")
    if "x-content-type-options" not in security_test or "PROTECTED_PATH" not in security_test:
        return fail("security template baseline missing")
    if "AxeBuilder" not in accessibility_test or "critical" not in accessibility_test:
        return fail("accessibility template baseline missing")

    print(f"PASS: {len(REQUIRED)} required files, v1.2.0 metadata, README, OpenAPI example, security and accessibility templates")
    return 0

if __name__ == "__main__":
    sys.exit(main())
