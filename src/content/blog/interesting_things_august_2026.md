---
title: "Interesting Things in August 2026"
description: "Ten tools around coding agents: lasting files, document conversion, app testing, a wiki that updates itself, a shared board, and four tools from OpenAI."
pubDate: "2026-08-06"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "tooling", "sandbox", "testing", "documentation", "multi-agent", "security", "openai", "2026"]
draft: false
---

These are ten tools from my August notes. Most of them work with **coding agents**, AI programs that read your files, change code and run commands.

The tools are separate, so skip to the ones you need. They cover [files and documents](#files-and-documents), [tests and documentation](#tests-and-documentation), [running agents](#running-agents) and [OpenAI's developer tools](#openai-tools-for-agent-development). I updated this post in December 2026.

## Files and documents

### Persistent files in Cloudflare Computer

[Cloudflare Computer](https://github.com/cloudflare/computer) gives an AI agent a place to keep its files and run programs on them. The files live in a **Durable Object**, a small Cloudflare service with its own storage. So a file stays when the program that wrote it stops, and another program can open it.

```mermaid
sequenceDiagram
    participant S as Shell
    participant W as Workspace
    participant J as JavaScript worker
    S->>W: Write rows.csv
    W-->>S: Confirm write
    Note over S: Shell exits
    J->>W: Read rows.csv
    W-->>J: Return saved bytes
```

Only saved files stay. A number that the shell kept in memory is gone. This is close to what I wrote about [keeping state](/chlog/blog/state-engineering/). The main package is now ready for production, but the part that runs Linux containers is still experimental.

### Document conversion with anydoc

[anydoc](https://github.com/firecrawl/anydoc), from Firecrawl, turns Word, PowerPoint, Excel, CSV, PDF and other documents into Markdown, plain text that AI models can read. I tried it on a small table of warehouses.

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

The first warehouse has zero items, and the second gave no number. Those are different facts, and anydoc kept them different. Try it on your own difficult files, such as tables with merged cells. It can't read scanned pages by itself. You can turn on Firecrawl's online service for those, but then the document leaves your computer.

## Tests and documentation

### Browser and API tests with TestSprite

[TestSprite](https://www.testsprite.com/) opens your web app, uses it like a real user and reports what broke. A coding agent can run it through the [command-line tool](https://github.com/TestSprite/testsprite-cli), then use the report to fix its own work. The command-line tool is open source, but the tests run on TestSprite's own cloud service.

Check which result TestSprite expects. If it learns the result from a page that already has a bug, the test can end up protecting that bug. So I'd write the expected result myself. Then I'd run the test on a broken version of the app, where it should fail.

### Documentation updates with OpenWiki

[OpenWiki](https://github.com/langchain-ai/openwiki), from LangChain, writes a wiki about your code and keeps it up to date. An agent reads the project and writes linked pages. When the code changes, it updates the pages that need it. You can run this on a schedule and review each update as a pull request.

I'd change one rule in a small project and check that the explanation and the example on its page both change. Then I'd measure how long the new page takes to reach readers. An update that waits a week for review leaves the wrong page online all week.

## Running agents

### Issue assignment and review in Multica

[Multica](https://github.com/multica-ai/multica) is a shared board for people and coding agents. You assign an issue to an agent such as Claude Code or Codex. The agent works on a computer you choose and posts its result in the same issue. You can also see what each run did and what it cost.

Agents can finish work faster than people can review it, so a second agent may only make the queue longer. I'd give similar issues to one agent and then to two, and compare the time until the work is accepted. A person still has to check it, which is [the seat that needs a watcher](/chlog/blog/the_seat_needs_a_watcher/). If you want to sell a service based on Multica, read its [license](https://github.com/multica-ai/multica/blob/main/LICENSE) first. It adds conditions to Apache 2.0, a common open-source license.

### Session state in Prime Agent

[Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent), from Prime Intellect, is an agent for coding and research. It works inside a Python session that stays open. It can keep a long log in a variable and search it with code, instead of putting the whole log into the conversation. It can also start helper agents from that code. The team calls this design a **recursive language model**.

After a run, the `/refine` command can save a lesson for later, and you can undo it. I'd test a new lesson on a different problem before keeping it. Prime Agent runs the code it writes with your permissions, so give it a separate environment with only the files it needs.

## OpenAI tools for agent development

### Permissions and approvals in [Codex](https://github.com/openai/codex)

Codex is OpenAI's coding agent. It runs in a terminal, a code editor or a desktop app. Two [permission settings](https://developers.openai.com/codex/agent-approvals-security/) work together. The **sandbox** sets what a command can touch, such as only reading files or only changing the project folder. The **approval policy** sets whether Codex can ask you for more.

The approval policy `never` is easy to misread. It means that Codex never asks, so a blocked command stays blocked. With `on-request`, it can ask you. I'd start with a read-only sandbox, ask Codex to fix a typo and see what happens with each value.

### Review coverage in [Codex Security](https://github.com/openai/codex-security)

Codex Security finds security problems in code, checks that they're real and helps fix them. It can also compare two saved scans.

Suppose today's report is shorter than yesterday's. Was the problem fixed, or did today's scan skip that file? The [comparison](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#matching-saved-scans) doesn't call a missing problem fixed. It says **not observed** or **unknown** until somebody has checked the fix. Before closing a ticket, I'd look at the original place in the code.

### Handoffs in [the Agents SDK](https://github.com/openai/openai-agents-python)

The Agents SDK is OpenAI's Python library for building apps with one or more AI agents. It also works with models from other companies.

It has [two ways](https://openai.github.io/openai-agents-python/agents/) to bring in a specialist agent. As a **tool**, the specialist gives its answer to the first agent, which then replies to the user. With a **handoff**, the specialist takes over the conversation. Suppose a customer asks why a package is late and whether the address can change. I'd use a tool, so one agent can answer both questions. I'd use a handoff when the specialist needs a longer talk with the customer.

### JSON token counts with [tiktoken](https://github.com/openai/tiktoken)

tiktoken counts the **tokens** in a text, the small pieces of text that a model reads and that you pay for. I used it to count the same hundred records in two layouts.

```python
import json
import tiktoken

rows = [{"id": i, "state": "ready"} for i in range(100)]
pretty = json.dumps(rows, indent=2)
compact = json.dumps(rows, separators=(",", ":"))

enc = tiktoken.get_encoding("o200k_base")
print(len(enc.encode(pretty)), len(enc.encode(compact)))
```

The layout with spaces and line breaks took **1,802 tokens**. The compact one took **803**, with the same data. So if you often send lists to a model, remove the extra spaces first. It's an easy way to [start at the cheap end](/chlog/blog/start_at_the_cheap_end/). Models can split text differently, so choose the encoding for yours.

## What I'd keep if I switched agents

I keep writing that the model is the rented part and the system around it is the job. So if I changed to another coding agent tomorrow, I'd keep everything except the model. That means the files, the lessons, the access rules, the tests and the review reports.

This week I'd give the same task to a second agent without showing it what the first one did. Whatever I have to explain again is the first thing I'd write down in the project.
