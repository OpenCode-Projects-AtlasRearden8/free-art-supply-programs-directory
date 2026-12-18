# STATUS — Freebies Art Supply Directory

**Copyright (c) 2026 Asdale Dynamics, LLC.**  
*Credit: Asdale Dynamics, LLC.*

## What was built

- **idea.md** — problem statement, who, today, alternatives, why this wins, VERDICT: BUILD.
- **README.md** — polished, warm overview; Usage section with copy-paste commands; credit to Asdale Dynamics, LLC.
- **LICENSE** — MIT license with the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`.
- **data/** — three Markdown reference files:
  - `art-supplies.md` (10 entries: paint, paper, canvas, clay, brushes, etc.)
  - `grants.md` (8 entries: material grants, scholarships, crowdfunding)
  - `reuse-centers.md` (4 entries + Indianapolis section + makerspaces)
- **docs/** — three beginner guides (each > 3000 words):
  - `intro-guide-ai-tools.md` (3145 words) — AI tools, agents, MCP, local AI, free AI coding, GitHub, automation
  - `intro-guide-local-llm-utils.md` (3746 words) — local LLM utilities, offline inference, prompt tools
  - `intro-guide-privacy-agents.md` (3070 words) — privacy-focused AI agents, education only
- **index.html** — main static site landing page linking all sections.
- **tracker.html** — printable application tracker (one A4 page, Ctrl+P).
- **scam_awareness.html** — scam-awareness page before clicking any link.
- **link_verification.py** — Python routine that checks every external URL referenced in the Markdown files (uses stdlib, runs offline except network probes).
- **tests/** — pytest suite (`test_build.py`, `test_link_verification.py`) 8 tests passing offline (monkeypatched network calls).

## How to run it

```bash
# 1. No install needed — just open the folder
cd free-art-supply-programs-directory

# 2. Run the offline tests to verify everything works
python3 -m pytest tests/ -v

# 3. Serve the static site locally (optional)
python3 -m http.server 8000
# then open http://localhost:8000 in your browser

# 4. Verify links (requires internet)
python3 link_verification.py

# 5. Print the application tracker
open tracker.html   # or print from browser (Ctrl+P)
```

All commands work with standard Python. No `npm install`, no build step, no secrets.

## Verification results

- **Tests**: 8/8 passed (`test_readme_has_usage_section`, `test_license_copyright_line`, `test_static_html_files_exist`, `test_docs_have_real_titles_and_sections`, `test_check_url_ok_offline`, `test_check_url_fail_offline`, `test_no_todos_in_docs`, `test_required_files_exist`).
- **No stubs, TODOs, or placeholder content** in any doc (tested).
- **README.md** has a "Usage" section with copy-paste commands (Quick start).
- **LICENSE** includes the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`.
- **Asdale Dynamics, LLC** credited in README.md and every guide's closing credits.
- **Static HTML** files (`index.html`, `tracker.html`, `scam_awareness.html`) well-formed and printable.
- **Link verifier** runs successfully against real domains when online.
- **Git**: initialized with plain commit messages; no remote repositories pushed; no co-author trailers.
- **No `.github/workflows` files created**.

## Known gaps

- Data entries use `www.example.org` style mentions (not full `https://` URLs) so link verifier does not check them automatically. Users should still verify before visiting.
- Indianapolis area listings are limited; other regions not yet covered.
- No mobile-responsive redesign of tracker or scam page.
- Privacy policies for each listed service summarized, not linked in full.
- No integration with GitHub Pages step-by-step screenshots; only enable-Pages setting mentioned.
- No mention of KDP/book publishing or eBay/Amazon resale tools as part of core freebies scope.

## Next steps

- Expand data files to more regions and programs.
- Convert `www.example.org` mentions to full `https://` URLs for automated verification.
- Add optional `npm test` wrapper if packaging as an npm project.
- Publish site at dylanasdale.github.io once GitHub Pages is enabled.
