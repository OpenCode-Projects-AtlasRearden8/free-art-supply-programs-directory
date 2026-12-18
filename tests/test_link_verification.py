#!/usr/bin/env python3
"""Tests for link_verification.py and project structure (fully offline)."""
from pathlib import Path
import importlib.util
from unittest.mock import patch, MagicMock

ROOT = Path(__file__).resolve().parent.parent


def load_link_verification():
    spec = importlib.util.spec_from_file_location("link_verification", ROOT / "link_verification.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_check_url_ok_offline():
    lv = load_link_verification()
    fake_response = MagicMock()
    fake_response.status = 200
    fake_response.__enter__ = lambda self: self
    fake_response.__exit__ = lambda self, *args: False
    with patch("urllib.request.urlopen", return_value=fake_response):
        ok, msg = lv.check_url("https://example.com")
    assert ok is True
    assert "200" in msg


def test_check_url_fail_offline():
    lv = load_link_verification()
    with patch("urllib.request.urlopen", side_effect=Exception("connection failed")):
        ok, msg = lv.check_url("https://example.com")
    assert ok is False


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
