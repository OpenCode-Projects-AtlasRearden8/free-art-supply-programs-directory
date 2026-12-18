# Freebies — Art Supply Directory

Freebies is a small local-first project (Markdown + static HTML) that compiles **free and low-cost art supply programs, material grants, and creative reuse centers** for artists, students, and teachers who face cost barriers. Built with plain English and no eligibility promises — just practical information you can act on.

**Copyright (c) 2026 Asdale Dynamics, LLC.**  
*Credit: Asdale Dynamics, LLC.*

---

## What's inside

```
data/
  art-supplies.md     — paint, paper, canvas, clay, brushes, etc.
  grants.md           — material grants, scholarships, crowdfunding
  reuse-centers.md    — creative reuse centers, makerspaces, pickup/shipping

docs/
  intro-guide-ai-tools.md           — AI tools, agents, MCP, local AI, GitHub, automation
  intro-guide-local-llm-utils.md    — local LLM utilities, offline inference, prompt tools
  intro-guide-privacy-agents.md     — privacy-focused AI agents (education only)

tools/
  link_verification.py   — verifies every external URL in the data files
  tracker.html           — printable application tracker (one A4 page)
  scam_awareness.html    — scam check before you click any "free" link

index.html               — main landing page
```

Every entry lists **supply type, region/where to find, eligibility notes, application steps, and pickup/shipping details**. No guarantees — just what's publicly available.

---

## Quick start (copy-paste)

```bash
# 1. No install needed — just open the folder
cd free-art-supply-programs-directory

# 2. Run the offline tests to verify everything works
python3 -m pytest tests/ -v

# 3. Serve the static site locally (optional)
python3 -m http.server 8000
# then open http://localhost:8000 in your browser
```

That's it. No `npm install`, no build step, no secrets.

---

## Usage examples

### 1. Browse the directory
Open `index.html` in any browser, or serve it:
```bash
python3 -m http.server 8000
```
Visit `http://localhost:8000` — you'll see links to all three data files and three guides.

### 2. Add or update an entry
Edit any file in `data/` with your text editor. The format is fixed:

```markdown
## Program Name

- **Supply type**: paint, brushes, canvas, clay, paper, etc.
- **Where to find**: city, state / organization name / website
- **Eligibility**: K-12 teachers, nonprofit orgs, individual artists, etc.
- **How to apply**: step-by-step (link, form, phone, email)
- **Pickup / shipping**: in-person, curbside, mail, or none listed
```

### 3. Verify links before sharing
```bash
python3 link_verification.py
```
Checks every `https://` URL in `data/*.md` and `docs/*.md`. Run it before you publish or share.

### 4. Print the application tracker
Open `tracker.html` and press **Ctrl+P**. Designed to fit on one A4 page.

### 5. Scan for scams first
Open `scam_awareness.html` before clicking any "free art supplies" link. Red flags, safe practices, and a quick checklist.

---

## Why this exists

Dylan Asdale (founder of Asdale Dynamics, LLC) is a registered nurse turned AI author. He wants practical tools that **work offline, cost nothing, and respect your privacy**. This directory started because real teachers and artists were spending hours on dead-end searches — this puts usable information in one place.

---

## License

See `LICENSE`. MIT license with the exact line:
```
Copyright (c) 2026 Asdale Dynamics, LLC
```

---

## Credits

Built with plain English, tested locally, no tracking.  
Questions or corrections? Open an issue or edit the Markdown directly.
