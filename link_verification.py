#!/usr/bin/env python3
"""Link verification routine for Freebies.

Checks that every external URL referenced in Markdown files resolves.
Uses Python standard library only. Runs offline except for network requests.

Usage:
    python3 link_verification.py [url]
    python3 link_verification.py        # check all Markdown files in data/, docs/
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

MD_GLOBS = ["data/*.md", "docs/*.md"]
TIMEOUT = 8
USER_AGENT = "Freebies-Link-Check/1.0 (+https://example.org)"


def find_urls(text: str) -> list[str]:
    return re.findall(r"https?://[^\s<>\\)]+", text)


def check_url(url: str) -> tuple[bool, str]:
    try:
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            status = response.status
        return True, f"OK ({status})"
    except urllib.error.HTTPError as exc:
        return False, f"HTTP {exc.code}"
    except urllib.error.URLError as exc:
        return False, f"URL error: {exc.reason}"
    except Exception as exc:  # network timeouts etc.
        return False, f"error: {exc}"


def clean_url(url: str) -> str:
    url = url.strip()
    url = url.rstrip(").,;:")
    url = url.rstrip("]")
    return url


def main(argv: list[str]) -> int:
    if argv:
        ok, msg = check_url(clean_url(argv[0]))
        print(f"{clean_url(argv[0])} -> {msg}")
        return 0 if ok else 1

    root = Path(__file__).resolve().parent
    failed = 0
    checked = 0
    for pattern in MD_GLOBS:
        for path in sorted(root.glob(pattern)):
            text = path.read_text(encoding="utf-8", errors="replace")
            for raw in find_urls(text):
                url = clean_url(raw)
                ok, msg = check_url(url)
                checked += 1
                flag = "OK " if ok else "BAD"
                print(f"{flag} {url} ({path.name}) -> {msg}")
                if not ok:
                    failed += 1
    print(f"Checked {checked} URL(s), {failed} failure(s)")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
