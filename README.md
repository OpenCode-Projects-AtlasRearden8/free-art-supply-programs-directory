# Freebies — Art Supply Directory

Freebies is a small local-first project (Markdown + static HTML) that compiles free and low-cost art supply programs, material grants, and creative reuse centers for artists, students, and teachers who face cost barriers in Indiana and beyond.

**Copyright (c) 2026 Asdale Dynamics, LLC.**  
*Credit: Asdale Dynamics, LLC.*

## What's inside

- `data/art-supplies.md` — real free/low-cost paint, paper, canvas, clay, brushes, etc., by program.
- `data/grants.md` — free and low-cost material grants and scholarships for artists and students.
- `data/reuse-centers.md` — creative reuse centers, maker spaces, and community workshops where supplies can be picked up or shipped.
- `docs/intro-guide-ai-tools.md` — beginner guide to AI tools, agents, MCP servers, local AI, free AI coding, GitHub, automation.
- `docs/intro-guide-local-llm-utils.md` — beginner guide to local LLM utilities, offline inference, prompt tools.
- `docs/intro-guide-privacy-agents.md` — beginner guide to privacy-focused AI agents, education only, no medical advice.
- `link-verification.py` — link-checking routine that verifies URLs before publishing.
- `tracker.html` — printable application tracker (print-friendly).
- `scam_awareness.html` — scam-awareness page for free resources.
- `index.html` — main static site landing page.

All content is plain English, written without eligibility promises. Every entry lists eligibility notes so users know what they need to qualify.

## Quick start (copy-paste)

Run the whole stack locally:

```bash
git clone <repo-url>   # not needed; work in this folder directly
```

Then build the site and run the tests:

```bash
npm install            # installs static-site generators if you add one; here we use plain files
python3 -m pytest tests/ -v
```

### Usage examples

1. **View the directory overview**

   Open `index.html` in any browser, or serve it:
   ```bash
   python3 -m http.server 8000   # from the project root
   ```
   Then visit `http://localhost:8000`.

2. **Add / update an entry**

   Edit `data/<name>.md` directly with your keyboard or a text editor. The format is fixed:

   ```
   ## Title

   - **Supply type**: ...
   - **Where to find**: ...
   - **Eligibility**: ...
   - **How to apply**: ...
   - **Pickup / shipping**: ...
   ```

3. **Check links are alive**

   Run the verification script:
   ```bash
   python3 link_verification.py
   ```

4. **Print the application tracker**

   Open `tracker.html` and print it (Ctrl+P). It is designed to fit on one A4 page.

5. **Scan for scams**

   Visit `scam_awareness.html` before clicking any "free" link.

## License

See `LICENSE`. This project is distributed under the MIT license above, credited to Asdale Dynamics, LLC.
