# Beginner Guide: Privacy-Focused AI Agents

This guide is for artists, students, teachers, and privacy-conscious beginners who want to use AI agents without sending their personal information to a cloud service. It explains how to run agents locally, what to avoid, and how to check that your data stays private. It gives no medical or legal advice; if you need to know your rights, consult a qualified professional.

## Table of contents

1. [What is an AI agent?](#1-what-is-an-ai-agent)
2. [Why privacy matters for an agent](#2-why-privacy-matters-for-an-agent)
3. [Run an agent with a local model](#3-run-an-agent-with-a-local-model)
4. [Set up an MCP tool that stays local](#4-set-up-an-mcp-tool-that-stays-local)
5. [Keep personal data safe](#5-keep-personal-data-safe)
6. [What to do when you are unsure](#6-what-to-do-when-you-are-unsure)
7. [Troubleshooting](#7-troubleshooting)
8. [Summary](#summary)

## 1. What is an AI agent?

An AI agent is a program that can do tasks for you, often in steps: it can plan, use tools, and produce results. For example, an agent might read your files, organize them, and write a summary. Some agents run on a cloud service; others can run on your machine.

Agents are useful for everyday tasks: cleaning up folders, renaming files, drafting emails, planning events, and tutoring in a subject.

A good agent is one you can check. If you do not understand a step, pause and look at the files it changed.

## 2. Why privacy matters for an agent

When you use a cloud agent, your text may be sent to a remote server. That server may keep a copy for training or improve the service. If you are writing about a health condition, a private family matter, or a school project, you may not want that text stored elsewhere.

A local agent keeps everything on your computer. You choose what to run, what to store, and when to delete. Local is the safest option for private or sensitive content.

Cloud services are not automatically bad. Many offer settings to disable training. But if the setting is not available, assume the service may store your data.

## 3. Run an agent with a local model

You need a local model and a tool that can control it. A common simple path:

Option A: Ollama + a chat agent

1. Install Ollama from ollama.com.
2. Download a small model: `ollama pull llama3.2`.
3. Run `ollama serve`.
4. Open a chat agent that can call local tools, such as a coding assistant with Ollama support.
5. Tell the agent: "Use the local model to summarize this text file: notes.txt".

Option B: LM Studio + a desktop agent

1. Install LM Studio from lmstudio.ai.
2. Add the model file to the app.
3. Use the app's built-in chat or an automation tool that uses the local model.

Test it: type a question about something you know is local, for example "What does offline mean?" The answer should come from your local model, not from a cloud service.

For a fuller setup, see the local LLM guide: docs/intro-guide-local-llm-utils.md.

## 4. Set up an MCP tool that stays local

MCP (Model Context Protocol) tools can connect an agent to files, commands, or other local services. To keep things private:

1. Find an MCP server that runs on your machine, such as one that reads files in a folder.
2. Install it locally; many servers are small npm or pip packages.
3. Do not connect any MCP server that asks for your cloud account password.
4. Ask the agent to use the local MCP tool for a task like "list the files in my Downloads folder".

If the agent cannot use the tool, check that the MCP server is installed and that the agent was restarted after the install.

Local MCP tools let the agent see your files without copying them to a remote service. That is the core privacy win.

## 5. Keep personal data safe

Practical rules:

- Do not type private information (addresses, phone numbers, passwords) into a cloud agent unless you accept that the service may store it.
- Keep local agent files inside a folder you control.
- Delete files from local tools when you no longer need them.
- Use a password manager for accounts; never write passwords into a prompt or a file for an agent.
- Check the settings of each tool to see if it stores chats or uploads data. Many tools have a "do not save" option for test chats.

Example: for a school art project, paste only the lesson plan draft, not student names or contact details. The lesson plan draft stays on your machine.

## 6. What to do when you are unsure

If a tool says it "may use your data for training," assume it does. Use the local option instead. If a service does not say clearly, assume the worst.

Steps:

1. Read the service's privacy policy page.
2. Look for options like "offload", "local", or "no training".
3. If unclear, do not share sensitive text.
4. Use free, open tools where the source code is visible.

A simple privacy test before sharing anything:

- [ ] Is the tool local or cloud?
- [ ] Is the model stored on my machine?
- [ ] Is my data copied to the internet?
- [ ] Can I delete my data easily?

## 7. Troubleshooting

- Agent gives cloud-style answers: the agent is using a cloud model. Switch to a local model.
- MCP tool missing: check the MCP server install and restart the agent.
- Local model slow: choose a smaller model; close other programs.
- Privacy question unanswered: check the tool's privacy policy; or switch to a fully local setup.

## Extra practice: a simple privacy checklist project

Build your own privacy checklist so you can audit any tool quickly.

Create a file named `privacy-checklist.md` and fill it out for each AI tool you consider:

- Name of tool:
- Local or cloud:
- Model stored on my machine (yes/no):
- Data copied to the internet (yes/no/not sure):
- Can I delete my data easily (yes/no):
- Privacy policy read (date):

If any answer is "not sure", treat the tool as cloud and do not share sensitive text with it.

Work through one example: pick Claude or ChatGPT as a cloud tool. Read its privacy settings page. Look for "opt out of training" or "data controls". Decide if you trust it. Then compare with your local Ollama setup. This one exercise takes under an hour and builds real privacy habits.

For a school art project, paste only the lesson plan draft, not student names or contact details. For a personal health question, use your local model or skip AI entirely and ask a qualified professional.

## Building a real agent with MCP

To connect your local model to other tools, set up an MCP server. For beginners, the simplest servers are provided by Hugging Face Spaces or by installing a small npm package. Follow the server's setup instructions, restart the chat tool, and tell the agent: "Use my MCP tool to list files."

Local MCP tools let the agent see your files without copying them to a remote service. That is the core privacy win.

## 9. More details on local agents vs cloud agents

Local agents:

- Pros: data stays on your machine, no subscription fees, works offline.
- Cons: slower answers, smaller models, no real-time web access unless you add a tool.

Cloud agents:

- Pros: fast answers, up-to-date facts, real-time web, easy to start.
- Cons: your text may be stored, used for training, or leaked if the service has a breach.

Rule of thumb: use local agents for anything personal, medical, legal, or creative drafts you care about. Use cloud agents only for general, non-sensitive tasks where you have read the privacy settings.

## 10. Common mistakes and how to fix them

- Mistake: pasting a school roster into a cloud agent. Fix: remove names first, or use local.
- Mistake: saving agent output in a shared drive anyone can read. Fix: keep drafts in a private folder.
- Mistake: trusting an agent to count exact words or math. Fix: check numbers yourself.
- Mistake: leaving an agent signed in on a library computer. Fix: sign out every time.

## 11. Extra practice with local tools

Pick one simple task and finish it entirely on your local machine. Examples:

- Rename a batch of art photos to match your folder naming.
- Write three different email drafts to request a reuse-center tour.
- Summarize a one-page lesson plan into five bullet points.

For each task, write the prompt in your `privacy-checklist.md` file, run it locally, then copy the result into your final document. Do not upload anything until you are satisfied with the output.

This habit trains you to stay offline unless you truly need the internet.

## 12. Working with local files through MCP

MCP servers can connect your local model to your own files. A basic setup:

1. Create a folder called `my-drafts` with a few text files.
2. Install a local MCP file-reader server (many are small npm packages).
3. Configure your chat agent to use that server.
4. Ask: "Read my-drafts/lesson-plan.md and summarize it in two sentences."

This keeps the file content inside your computer. Never install an MCP server that asks for passwords or cloud tokens.

## 13. Choosing between local and cloud for specific tasks

Local first:

- Lesson plans and curriculum drafts.
- Personal stories, poems, or song lyrics.
- Project budgets and supply lists.
- Health, family, or financial notes.

Cloud may be okay (only after reading privacy settings):

- General trivia and public facts.
- Non-sensitive research topics.
- Tasks that need real-time web information.

When in doubt, start local and switch only if the local model cannot handle the task.

## 14. Running a local agent with the Ollama CLI

The Ollama command line is enough for most agents. It handles model selection, prompting, and output parsing.

Example workflow:

```bash
# Start the server once
ollama serve

# Ask the model directly
ollama chat "What are three free art supply stores near me?"

# Use a custom prompt file
ollama chat --prompt-file prompts/prompt_001.md

# Run an agent script that calls ollama
python3 agent.py
```

If you want to switch models without restarting, use `ollama run <model> "message"`. This keeps everything inside your machine.

## 15. Verifying data retention

Local tools keep files on disk until you delete them or the program runs out of space. To check what's stored:

- List files in the tool's home directory.
- Look for hidden files (dotfiles) that may contain logs or temporary outputs.
- Periodically run `rm -rf ~/.ollama/*` if you no longer need it.

This habit prevents accidental leaks even on a personal laptop.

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

A privacy-focused AI agent can still help you organize, draft, and plan, as long as it runs on your own machine. Use local models, local MCP tools, and avoid typing private data into cloud services. If a tool is unclear, assume it may store your data and choose the local option.

## Extending privacy habits beyond the guide

The fifteen practices listed in the extended section are a starting point. You can add your own: track which prompts worked best, note which MCP servers you trust most, or record how often your local model surprised you with useful answers. The key is to treat privacy not as a one-time checklist but as a habit that grows with each interaction. Over months and years, these habits compound into real protection for your creative work, lesson plans, and personal notes. Start with practice one today and return to this list whenever you add a new tool to your kit.

## Credits

Written in plain English by Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.
