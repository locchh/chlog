---
title: "Interesting Things in August 2026"
description: "Ten tools around coding agents: lasting files, document conversion, app testing, a wiki about your code, a shared task board, an agent for long jobs, and four tools from OpenAI."
pubDate: "2026-08-06"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "tooling", "sandbox", "testing", "documentation", "multi-agent", "security", "openai", "2026"]
draft: false
---

These are ten tools from my August notes. Most of them work with **coding agents**, AI programs that read your files, change code and run commands.

The tools are separate, so skip to the ones you need. They cover [files and documents](#files-and-documents), [tests and documentation](#tests-and-documentation), [running agents](#running-agents) and [OpenAI's developer tools](#openai-tools-for-agent-development). For each one, I say who needs it and how to start. I updated this post in December 2026.

## Files and documents

### Persistent files in Cloudflare Computer

[Cloudflare Computer](https://github.com/cloudflare/computer) gives an AI agent on Cloudflare's servers a place to keep its files and run programs on them. An agent in the cloud often works in a temporary machine, and when that machine stops, its files are gone. Here, the files live in a **Durable Object**, a small Cloudflare service with its own storage. So one program can stop, and another can open the same file.

In this picture, a command-line shell saves a file and stops. Then a JavaScript program opens it.

```mermaid
%%{init: {"sequence": {"width": 100, "actorMargin": 30}}}%%
sequenceDiagram
    participant S as Shell
    participant W as Workspace
    participant J as JavaScript
    S->>W: Write rows.csv
    W-->>S: Confirm write
    Note over S: Shell exits
    J->>W: Read rows.csv
    W-->>J: Return saved bytes
```

Only saved files stay. Anything the shell kept in memory is gone, as I explain in [my post on state](/chlog/blog/state-engineering/).

To use it, add `@cloudflare/computer` to a Cloudflare project and follow [its guide](https://github.com/cloudflare/computer/blob/main/packages/computer/README.md). It comes with ready-made tools for an agent to read, write and search files. Storing files is ready for production, but two ways to run programs on them, the shell and the Linux containers, are still experimental.

### Document conversion with anydoc

[anydoc](https://github.com/firecrawl/anydoc), from Firecrawl, turns Word, PowerPoint, Excel, CSV, PDF and other documents into Markdown, plain text that AI models can read. For one file, `npx @firecrawl/anydoc report.docx` is enough. To let your coding agent do it by itself, run `npx skills add firecrawl/anydoc`.

I tried its Python version, which you install with `pip install firecrawl-anydoc`, on a small table of warehouses.

```python
import anydoc

data = b'id,region,stock\n1,North|West,0\n2,South,\n'
print(anydoc.to_markdown_bytes(data, "csv"))
```

```text
| id | region | stock |
| --- | --- | --- |
| 1 | North\|West | 0 |
| 2 | South |  |
```

The first warehouse has zero items, and the second gave no number. Those are different facts, and anydoc kept them different.

[MarkItDown](https://github.com/microsoft/markitdown), from Microsoft, is a similar tool that also handles images and audio. anydoc is stronger on old office files such as `.doc` and `.ppt`. In its own test, it read all 14 document formats and MarkItDown read six.

It can't read scanned pages by itself. You can turn on Firecrawl's online service for those, but then the document leaves your computer.

## Tests and documentation

### Browser and API tests with TestSprite

[TestSprite](https://www.testsprite.com/) opens your web app, uses it like a real user and reports what broke. A coding agent can say “done” when the button doesn't work, and then somebody has to click through the app after every change. TestSprite does the clicking, and the agent gets a report it can use to repair its own work.

```mermaid
flowchart TD
    A["The agent changes<br/>the code"] --> B["TestSprite<br/>tests the app"]
    B -->|"Something broke"| C["Report: step, cause<br/>and possible fix"]
    C --> A
    B -->|"Everything works"| D["Keep the tests<br/>for next time"]
```

Run `npm install -g @testsprite/testsprite-cli`, then `testsprite setup` in your project. You need a key from TestSprite. After that, ask your coding agent to test one feature, and TestSprite can write the test for it. It can also test an API, the part of an app without a screen. The [command-line tool](https://github.com/TestSprite/testsprite-cli) is open source, but the tests run on TestSprite's own cloud service.

Check which result each test expects. If TestSprite learned that result from a page with a bug, the test will protect the bug.

### Documentation updates with OpenWiki

[OpenWiki](https://github.com/langchain-ai/openwiki), from LangChain, writes a wiki about your code and keeps it up to date. If you ask an ordinary agent to “update the docs”, it has to guess which pages are now wrong. In OpenWiki, each page remembers which lines of code its facts came from.

```mermaid
flowchart TD
    A["Some lines of<br/>code change"] --> B["Find the facts that<br/>came from those lines"]
    B --> C["Check them again"]
    C --> D["Suggest an update<br/>to the page"]
    D --> E["A person reviews it"]
```

To start, run `npm install -g openwiki`. Then connect your agent, for example with `openwiki integrations install claude`, and ask it to write the wiki. Updates can also run on a schedule. A person should still review each one, and that's the slow part. If the review takes a week, the wrong page stays in the wiki all week.

## Running agents

### Issue assignment and review in Multica

[Multica](https://github.com/multica-ai/multica) is a shared task board for people and coding agents. You create an issue and assign it to an agent, as you would to a person. Claude Code, Codex and others share one board, each posts its result in the issue, and you can see what each run cost.

It's for teams that run several agents, each in its own terminal, where nobody sees who is doing what. Its own page says that one developer with a few agents probably doesn't need it. You can sign up online, or download the desktop app, which finds the coding agents on your computer.

Agents can finish faster than people can review, and a person still has to check the work. That's [the seat that needs a watcher](/chlog/blog/the_seat_needs_a_watcher/).

If you want to sell a service based on Multica, read its [license](https://github.com/multica-ai/multica/blob/main/LICENSE) first. It adds conditions to Apache 2.0, a common open-source license.

### Session state in Prime Agent

[Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent), from Prime Intellect, is an agent for coding and research. On a long job, many agents put every log and file into the conversation. It fills up, and the agent starts to forget. Prime Agent works inside a Python session that stays open, so most of a long log never reaches the conversation.

```mermaid
flowchart TD
    A["A very long log"] --> B["Saved in Python"]
    B --> C["Searched with code"]
    C --> D["A few useful lines"]
    D --> E["The conversation"]
```

It can also start helper agents from that code. The team calls the whole design a **recursive language model**.

On Mac or Linux, run `curl -fsSL https://app.primeintellect.ai/prime-agent/install.sh | sh`. Then type `prime-agent` in your project and use `/login` to choose a model. After a run, the `/refine` command can save a lesson for next time, and you can undo it.

Prime Agent runs the code it writes with your permissions, so give it a separate environment with only the files it needs.

## OpenAI tools for agent development

### Permissions and approvals in [Codex](https://github.com/openai/codex)

Codex is OpenAI's coding agent. It runs in a terminal, a code editor or a desktop app. In a normal chat, you copy code back and forth. Codex reads the project, changes the files and runs the tests itself.

An agent that runs commands needs limits. An instruction like “don't touch other folders” is only a request, so Codex has [two settings](https://developers.openai.com/codex/agent-approvals-security/) that work as real ones. The **sandbox** sets what a command can touch, such as only the project folder. The **approval policy** sets whether Codex can ask you for more.

```mermaid
flowchart TD
    A["Codex wants to<br/>run a command"] --> B{"Does the sandbox<br/>allow it?"}
    B -->|"Yes"| C["It runs"]
    B -->|"No"| D{"What's the<br/>approval policy?"}
    D -->|"on-request"| E["Codex can ask you"]
    D -->|"never"| F["It stays blocked"]
```

The approval policy `never` is easy to misread. It doesn't mean “allow everything”. It means that Codex never asks. With `on-request`, it can.

On Mac or Linux, run `curl -fsSL https://chatgpt.com/codex/install.sh | sh`. Then type `codex` in your project, sign in with your ChatGPT account and ask it to fix something small.

### Review coverage in [Codex Security](https://github.com/openai/codex-security)

Codex Security finds security problems in code, checks that they're real and helps fix them. Many scanners give you a long list of warnings and leave the checking to you. This one tries to prove each problem before it reports it.

Run `npm install --global @openai/codex-security`, then `cs login`. In your project, run `cs scan .` and open the report it names at the end.

It's also careful when a problem disappears. If today's report is shorter than yesterday's, maybe the scan only skipped a file. So when you [compare two saved scans](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#matching-saved-scans), it says **not observed** or **unknown**, and not “fixed”, until somebody has checked. Before you mark a problem as fixed, look at the original place in the code.

### Handoffs in [the Agents SDK](https://github.com/openai/openai-agents-python)

The Agents SDK is OpenAI's Python library for building apps with one or more AI agents. One agent with every tool and every rule can get confused, so you may want several small ones. You could write the code that connects them yourself, but the library has [two ready ways](https://openai.github.io/openai-agents-python/agents/). The first agent can use a specialist as a tool and reply itself, or it can hand the conversation over.

```mermaid
%%{init: {"sequence": {"width": 100, "actorMargin": 30}}}%%
sequenceDiagram
    participant C as Customer
    participant A as First agent
    participant S as Specialist
    Note over C,S: As a tool
    C->>A: Question
    A->>S: Ask for help
    S-->>A: Answer
    A-->>C: Reply
    Note over C,S: With a handoff
    C->>A: Question
    A->>S: Take over
    S-->>C: Reply
```

Suppose a customer asks why a package is late and whether the address can change. I'd use a **tool**, so one agent can answer both questions. I'd use a **handoff** when the specialist needs a longer talk with the customer.

To try it, run `pip install openai-agents` and set your OpenAI key. Give each agent a name and instructions, and start one with `Runner.run_sync`. It also works with models from other companies.

### JSON token counts with [tiktoken](https://github.com/openai/tiktoken)

tiktoken counts the **tokens** in a text, the small pieces of text that a model reads and that you pay for. So you can find out what a prompt costs, or whether it fits, before you send it. It's the tokenizer made for OpenAI's own models, so you get the real count and not a guess from the number of words.

There's little to set up. Run `pip install tiktoken`, and the counting happens on your computer. I used it to count the same hundred records in two layouts.

```python
import json
import tiktoken

rows = [{"id": i, "state": "ready"} for i in range(100)]
pretty = json.dumps(rows, indent=2)
compact = json.dumps(rows, separators=(",", ":"))

enc = tiktoken.get_encoding("o200k_base")
print(len(enc.encode(pretty)), len(enc.encode(compact)))
```

The layout with spaces and line breaks took **1,802 tokens**. The compact one took **803**, with the same data. So if you often send lists to a model, remove the extra spaces first. It's an easy way to [start at the cheap end](/chlog/blog/start_at_the_cheap_end/).

Each model has its own way of splitting text, called an **encoding**, so choose the one for your model. The example uses `o200k_base`, which fits GPT-5 and GPT-4o. For models from other companies, use their own counter.

## What I'd keep if I switched agents

I keep writing that the model is the rented part and the system around it is the job. So if I changed to another coding agent tomorrow, I'd keep everything around it. That means the project's files, the notes, the tests and the review reports.

This week I'd give the same task to a second agent without showing it what the first one did. Whatever I have to explain again is the first thing I'd write down in the project.
