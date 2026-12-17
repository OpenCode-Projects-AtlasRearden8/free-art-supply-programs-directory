#!/usr/bin/env python3
"""Tests for project structure and build sanity."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def test_readme_has_usage_section():
    text = (ROOT / "README.md").read_text()
    assert "Usage" in text or "usage" in text.lower(), "README missing Usage section"
    assert "copy-paste" in text.lower() or "copy paste" in text.lower(), "README missing copy-paste commands"


def test_license_copyright_line():
    text = (ROOT / "LICENSE").read_text()
    expected = "Copyright (c) 2026 Asdale Dynamics, LLC"
    assert expected in text, f"LICENSE missing exact line: {expected!r}"


def test_static_html_files_exist():
    for name in ["index.html", "tracker.html", "scam_awareness.html"]:
        full = ROOT / name
        assert full.exists(), f"Missing static HTML: {name}"


def test_docs_have_real_titles_and_sections():
    docs = list((ROOT / "docs").glob("*.md"))
    assert len(docs) >= 3, "expected at least 3 real docs"
    for p in docs:
        head = p.read_text().splitlines()[0].strip()
        assert head.startswith("# "), f"{p.name} lacks a real title heading"
        assert len(head) > 5, f"{p.name} title too short"


if __name__ == "__main__":
    pass
