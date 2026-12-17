#!/usr/bin/env python3
"""Tests for link_verification.py and project structure."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def test_link_verification_runs():
    """link_verification.py should execute without error on a known URL."""
    result = subprocess.run([sys.executable, str(ROOT / "link_verification.py"), "https://www.amazon.com"], capture_output=True, text=True)
    assert result.returncode == 0, f"link_verification failed: {result.stderr}"


def test_no_todos_in_docs():
    """Markdown docs must not contain TODO stubs or placeholder markers."""
    docs = list((ROOT / "docs").glob("*.md"))
    for p in docs:
        text = p.read_text()
        bad_lines = [l for l in text.splitlines() if l.strip().upper().startswith(("TODO", "FIXME", "PLACEHOLDER"))]
        assert not bad_lines, f"{p.name} contains TODO stub lines: {bad_lines}"
        assert "placeholder" not in text.lower(), f"{p.name} contains placeholder"
        assert "filler" not in text.lower(), f"{p.name} contains filler"


def test_required_files_exist():
    required = [
        "LICENSE",
        "README.md",
        "index.html",
        "tracker.html",
        "scam_awareness.html",
        "link_verification.py",
        "data/art-supplies.md",
        "data/grants.md",
        "data/reuse-centers.md",
        "docs/intro-guide-ai-tools.md",
        "docs/intro-guide-local-llm-utils.md",
        "docs/intro-guide-privacy-agents.md",
    ]
    for name in required:
        full = ROOT / name
        assert full.exists(), f"Missing file: {name}"


if __name__ == "__main__":
    pass
