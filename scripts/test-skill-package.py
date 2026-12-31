#!/usr/bin/env python3
"""Offline regression tests for the distributable skill package."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def run_validator() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate-skill-package.py")],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS:" in result.stdout


def verify_openapi_example() -> None:
    spec = json.loads((ROOT / "templates/examples/sample-openapi.json").read_text(encoding="utf-8"))
    assert spec["openapi"].startswith("3.")
    assert spec["paths"]
    assert "BearerAuth" in spec["components"]["securitySchemes"]


def verify_no_secrets_or_env_files_in_package() -> None:
    tracked = [
        p for p in ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts and "dist" not in p.parts
    ]
    forbidden = [p for p in tracked if p.name == ".env" or p.name.startswith(".env.")]
    assert not forbidden, f"Potential environment/secret files found: {forbidden}"
    patterns = ("BEGIN PRIVATE KEY", "ghp_", "github_pat_", "sk-live-")
    for path in tracked:
        if path.resolve() == Path(__file__).resolve() or path.suffix.lower() not in {".md", ".py", ".ts", ".json", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in patterns:
            assert pattern not in text, f"Potential secret marker {pattern!r} in {path.relative_to(ROOT)}"


def verify_package_archive() -> None:
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / "skill.zip"
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "package-agensi-skill.py"), "--output", str(output)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        with zipfile.ZipFile(output) as archive:
            assert archive.testzip() is None
            names = set(archive.namelist())
            assert "SKILL.md" in names
            assert "templates/security.spec.ts" in names
            assert "templates/accessibility.spec.ts" in names
            assert "docs/HOMOLOGACAO-E-ESCOPO-DE-VALIDACAO.md" in names
            assert not any(name.startswith("/") or ".." in Path(name).parts for name in names)


if __name__ == "__main__":
    run_validator()
    verify_openapi_example()
    verify_no_secrets_or_env_files_in_package()
    verify_package_archive()
    print("PASS: validator, OpenAPI example, secret hygiene, and ZIP regression checks")
