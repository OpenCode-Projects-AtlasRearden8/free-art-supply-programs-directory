# Beginner Guide: AI Tools, Agents, MCP Servers, Local AI, Free AI Coding, GitHub, and Automation

This guide is for artists, students, teachers, and curious beginners who want to use AI tools like a friend would: in plain English, step by step, without condescension. It covers AI tools, agents, MCP servers, local AI, free AI coding, GitHub, and automation. It never gives medical, legal, or financial advice, and every service mentioned may have changed its free tier; check the current terms before you rely on anything.

## Table of contents

1. [Choose a free AI tool](#1-choose-a-free-ai-tool)
2. [Learn basic prompting](#2-learn-basic-prompting)
3. [Use an AI agent for a task](#3-use-an-ai-agent-for-a-task)
4. [Connect tools with MCP servers](#4-connect-tools-with-mcp-servers)
5. [Run AI locally with local models](#5-run-ai-locally-with-local-models)
6. [Do free AI coding](#6-do-free-ai-coding)
7. [Automate work with GitHub](#7-automate-work-with-github)
8. [Put it all together](#8-put-it-all-together)
9. [Troubleshooting](#troubleshooting)
10. [Extra practice: building a tiny agent](#10-extra-practice-building-a-tiny-agent)
11. [Summary](#summary)

## 1. Choose a free AI tool

You do not need to pay for AI. Several well-known tools offer a free tier, meaning you can create a free account and try the basics without paying. Free tiers change often, so always confirm current limits on the service's own site.

Popular choices:

- ChatGPT (openai.com) — chat and drafting.
- Claude (claude.ai) — chat and writing help.
- Gemini (gemini.google.com) — chat, image help, and coding help.

How to choose:

1. Open the service's website in a browser.
2. Look for a free plan button or a "Get started" link.
3. Sign up with an email address. Do not share private information.
4. Read the service's terms once, so you know what is private and what is used for training.

Pick one tool and use it for one task, such as "explain this term in one paragraph," before trying more. Free tiers may limit messages per day or per hour; if you hit a limit, wait or switch tools.

Tip: if you are on a shared computer or school network, use private browsing and sign out after each session.

## 2. Learn basic prompting

Prompting is just asking. Good prompts are short, clear, and tell the tool what you want back.

Try these prompts:

- "Write a one-paragraph description of a rainy sidewalk for a children's book."
- "Give me three names for a beginner knitting club."
- "Turn this bullet list into a short email."
- "Explain what 'offline' means in one sentence."

Tips:

- Start with a short request, then add detail if you need more.
- If the answer is wrong, say "That is not right. Use these facts instead: ...".
- Copy useful answers into your own notes. AI does not remember our conversations between sessions unless the service stores them, so keep important text in a file.
- If you are doing art-related writing, say "describe for a visual artist" to get useful detail.

Prompt basics checklist:

- [ ] One clear request
- [ ] Stated format (paragraph, list, table)
- [ ] Audience stated if needed (kid, beginner, expert)
- [ ] Desired length stated

## 3. Use an AI agent for a task

An AI agent is a tool that can take several steps by itself, such as planning, searching, and editing files, when you give it clear instructions.

Example task: "Plan a one-hour workshop for teens on drawing digital art with free tools, and list the materials and the steps."

How to do it with a common setup:

1. Open an AI coding environment or a general chat agent.
2. Paste the task as plain language.
3. Let the agent produce a plan with steps and a materials list.
4. Ask it to save the plan in a file if it can edit files.

Safety notes:

- Agents can click links or run commands. Only let an agent do something you understand.
- Never give an agent access to private accounts or passwords.

Agents are good for planning, summarizing, and drafting. They are weaker at precise math and real-time facts. Always double check anything involving dates, prices, or contact info.

## 4. Connect tools with MCP servers

MCP (Model Context Protocol) is a way for AI tools to use other tools, like a shared toolbox. For example, an AI can use a tool that reads files, lists folders, or runs simple commands.

What you need:

- An AI tool that supports MCP, such as a chat agent or coding assistant.
- MCP server files or one-click installs from package lists.

How to try it:

1. Find a documented MCP server for a tool you want, such as a file reader or a calendar search.
2. Follow that server's setup instructions, usually copying a small JSON file or running a command.
3. Restart the AI tool.
4. Ask: "Use your MCP tools to list the files in this folder."

If the agent cannot use the tool, the connection is missing; recheck the server's instructions.

MCP lets the AI talk to your local files, your code, and your apps without sending everything to a cloud service. That is why MCP pairs well with local models: you keep data where you control it.

## 5. Run AI locally with local models

Local AI means running an AI model on your own computer, so your data does not leave it. You need a machine with enough memory, roughly 8 GB RAM or more for small models.

Options:

- Ollama (ollama.com) — install a model and chat with it.
- LM Studio (lmstudio.ai) — a desktop app for trying local models.
- Hugging Face (huggingface.co) — model hub and tools.

Steps with Ollama:

1. Install Ollama from ollama.com.
2. Open a terminal and run: ollama list
3. Download a small model, for example: ollama pull llama3.2
4. Chat with: ollama chat

Tips:

- Start with small models; large models need more RAM.
- Local models work best for tasks you do not want to send to a cloud service.
- If a task needs internet, use a cloud free tier instead.

Local models run offline once downloaded. They are perfect for lesson plans, stories, summaries, and coding help where privacy matters.

## 6. Do free AI coding

You can write small programs with AI help, mostly for free, using open tools.

Tools to try:

- GitHub (github.com) — free hosting for code and for AI-assisted code.
- GitHub Codespaces — browser-based coding environment (may have a free trial; check current terms).
- open source editors like VS Code (code.visualstudio.com) with free AI extensions, if the store version offers them.

Example task: "Write a small HTML page that shows a list of three project ideas and a button that counts clicks."

Steps:

1. Install VS Code if you do not have it.
2. Open a new folder and create an index.html file.
3. Ask the AI tool: "Write a short HTML file with a heading and a button that counts clicks."
4. Open the file in a browser to check it.

Keep your code in a folder with a README.md explaining what it does. Push the folder to a GitHub repository for free hosting and sharing.

## 7. Automate work with GitHub

GitHub gives free hosting for code, files, and simple automation.

Practical automations for a beginner:

- Store files: upload project files to a GitHub repository.
- Use GitHub Pages to publish a static site (open-source; check current limits).
- Use GitHub Actions to run a free test script when files change (check current free minutes).

Simple automation task: "When I change a file in my repo, run a script that checks for the word TODO and prints a report."

Steps:

1. Create a repository at github.com (free).
2. Create a file named check.py in the repo root.
3. Commit the file with a message like "Add checker".
4. In the repo, add a GitHub Actions workflow file that runs the script on push.
5. Check the Actions tab to see results.

If you do not want to write Actions yet, just using GitHub to back up your files is already automation enough.

## 8. Put it all together

A small complete project, using only free or open tools:

1. Write a one-page guide in a markdown file.
2. Publish it as a static site with GitHub Pages.
3. Share it with your art class or study group.

Steps:

1. Create a folder on your computer, for example art-guide.
2. Inside it, create index.md with a heading and three short sections.
3. Create a .gitignore listing nothing; GitHub treats markdown as text.
4. On GitHub, create a new repository.
5. Upload the folder by dragging the files into the repository, or use git commands: git add . ; git commit -m "add guide"; git push.
6. In the repository settings, enable GitHub Pages for the main branch. When done, visit the Pages URL.

Verify by opening the published page in a browser. That is it: free tool, free hosting, no payment.

Keep each page under a few hundred words so it loads fast on any phone.

## 9. Troubleshooting

- Tool login fails: use the service's official sign-in page; never share passwords.
- Agent cannot find a tool: check the MCP server configuration; restart the tool after changes.
- Local model is too slow: choose a smaller model or use a cloud free tier.
- Page does not show: open the file directly; check file names and paths.
- No internet: local tools still work offline if you use local models; cloud tools need internet.
- Cannot push to GitHub: check your username, email, and access token settings.

## 10. Extra practice: building a tiny agent

If you want to go deeper than chatting with an external model, build a tiny agent yourself. This teaches you how agents can think step by step and lets you control exactly what data they see.

You need three things:

1. A local model running (Ollama or LM Studio).
2. A small script that talks to the model.
3. A way to give the agent instructions.

### Skeleton agent.py

Create a file named `agent.py` in your project folder. It uses the Ollama CLI so no extra packages are required on first try.

```python
#!/usr/bin/env python3
"""Tiny local AI agent that asks questions and prints answers."""
import subprocess
import sys

def ask_model(prompt):
    result = subprocess.run(
        ["ollama", "chat", "--model llama3.2", "-m", "user", prompt],
        capture_output=True,
        text=True,
    )
    # The output format varies; grab the last line containing "Answer:"
    for line in result.stdout.splitlines():
        if line.startswith("Answer:"):
            return line.strip()
    return ""

if __name__ == "__main__":
    user_input = input("Ask the AI: ").strip()
    print(f"Agent: {ask_model(user_input)}")
```

Run it like:

```
$ python3 agent.py
You: What is the capital of Indiana?
Agent: Indianapolis
```

Adjust the command (`ollama chat ...`) to match your installed model. If you prefer LM Studio, write the same logic in its built-in chat window.

### Why build one?

- You learn how an agent works: plan → call tools → produce output.
- You keep all data on your machine.
- You can add more steps (e.g., search the web via a local scraper) without leaving home.

Try it once. Then come back and ask about art supplies, lesson plans, or grant ideas. The agent will follow your prompts until it finishes.

## Building a real agent with MCP

To connect your local model to other tools, set up an MCP server. For beginners, the simplest servers are provided by Hugging Face Spaces or by installing a small npm package. Follow the server's setup instructions, restart the chat tool, and tell the agent: "Use my MCP tool to list files."

MCP lets the agent see your files without copying them to a remote service. That is the core privacy win.

## Extended practices for using AI safely and well

The habits below turn casual AI use into a reliable part of your week. Each practice is short, and none requires payment. Read them once, then try one practice per week. After a few months you will have a personal system that matches your work style and keeps your data where you can see it.

### Practice 1: build a simple habit

Pick one small task you repeat often, such as drafting a weekly email to parents or writing a summary of an art class. Write one good prompt once, save it in a file called `prompts/repeat.md`, and reuse it every week. Over time this saves hours and keeps your wording consistent. When the prompt stops working well, edit it instead of starting over from scratch. The goal is a prompt you trust, not a clever one.

### Practice 2: check your outputs

AI can be wrong about names, dates, prices, or grant deadlines. Before you act on anything an AI writes, open the original website and confirm the facts yourself. This is especially important for grants, deadlines, and supply store links. A quick check of two or three facts takes less than five minutes and prevents mistakes that cost hours later. If the AI cites a source, open the source and read the relevant paragraph yourself.

### Practice 3: keep notes local

Store your drafts, prompts, and agent outputs inside one folder on your own computer. Back that folder up regularly to a second drive or a private folder you control. Do not keep the only copy inside a web service where you might lose access if the service changes its free tier. If a service shuts down or removes your history, you keep working from your local copy. This single habit protects weeks of work.

### Practice 4: use MCP carefully

If you connect an MCP server to your files, review which folders it can access. Start with a single small folder for testing, such as a folder with three sample text files. Watch what the agent does with them before you connect it to anything important. Never connect an MCP server to a folder containing passwords, bank records, or student data unless you fully trust the server's source code and you have read its documentation. If a server asks for cloud tokens, skip it and pick another one.

### Practice 5: stay local when you can

For sensitive topics like health, family, or student records, prefer your local model over a cloud service. Even local models can make mistakes, but they do not send your text to a remote server by default. If you need a bigger model for a sensitive task, consider editing the text to remove names and identifiers first. Replace names with "student one" or "person two" and add them back after the draft is done.

### Practice 6: share responsibly

If you share an AI-written draft with a classmate or teacher, say clearly that AI helped write it and review it yourself before sending. Do not claim AI work as entirely your own unless you have edited it substantially. Many teachers and editors appreciate honesty about which parts came from AI help, and most will not mind as long as you reviewed the content and stand behind it.

### Practice 7: know your free tier limits

Free tiers change without warning. Keep a list of the services you use and note their current message or file limits. If one service becomes too limited, switch to another free tool or your local model instead of paying immediately. Write the limits in a file called `limits.md` and update it once a month. This prevents surprise lockouts in the middle of a project.

### Practice 8: practice one new thing a week

Pick one small feature to learn each week: a new prompt style, a new MCP tool, a new model, or a new automation. Spend twenty minutes on it, write down what worked, and move on. Over a few months you will have a personal playbook that matches your work style. Small weekly steps beat one long weekend of cramming.

### Practice 9: teach someone else

Teaching is the fastest way to learn. Show a friend or student how to write one prompt, how to run one local model, or how to check one link. When you explain it in plain English, you find the gaps in your own understanding quickly. If you cannot explain a step simply, you have found the next thing to practice.

### Practice 10: keep a "worked well" log

Save prompts that produced excellent results in a file called `wins.md`. Include the prompt, the tool, and the date. When you are stuck, browse your wins log for patterns. This is your personal prompt library and it grows more valuable every month. Review it quarterly and delete prompts that no longer work.

### Practice 11: handle mistakes calmly

When an AI makes a mistake, do not panic and do not abandon the tool. Note what went wrong, adjust the prompt, and try again. Most mistakes come from vague prompts, missing context, or asking for something the model cannot do offline. A calm fix teaches you more than a perfect first try.

### Practice 12: keep backups

Back up your project folder once a week. Use an external drive, a private cloud folder, or a second computer. Keep at least one copy away from your main machine. This applies to prompts, drafts, and any scripts you write. Ten minutes a week prevents disasters.

### Practice 13: use checklists

For repeated work, write a short checklist: steps, files to open, facts to verify. Checklists reduce errors and make handoffs easier. When a checklist saves you time, update it. Over a year, a good checklist is worth more than a clever prompt.

### Practice 14: track costs honestly

Most tools in this guide are free, but some have paid upgrades. Track any money you spend in a simple file: date, amount, reason. Review it monthly. If a paid tool saves real hours, keep it; if not, cancel it and return to the free options.

### Practice 15: join a community

Find one friendly forum or group about the tool you use most. Ask one question a month and answer one question a month. Communities share new free tools, model releases, and workarounds faster than any single website.

These practices take minutes, not hours. Together they make AI use safer, cheaper, and more useful over time. Start with practice one today and add one more each week.

## Summary

You can start today with free AI tools, free coding tools, and free GitHub hosting. Learn one step at a time: pick a tool, prompt simply, try an agent on a small task, connect tools with MCP if needed, run a local model if you want privacy, code a tiny page if you like coding, and automate with GitHub Actions if you like scripts.

## Credits

Written in plain English by Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC. No secrets or personal data are used in any example.
