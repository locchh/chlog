---
title: "Interesting Things in May 2026"
description: "Twelve projects for working with AI agents: model routing, agent frameworks, development workflows, code maps and memory."
pubDate: "2026-05-01"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "knowledge-graph", "2026"]
---

These are the twelve projects from my May notes. Most of them work with **coding agents**, AI programs that read your files, change code and run commands.

The projects are separate, so skip to the ones you need. They cover [model routing](#model-routing), [agent frameworks](#agent-frameworks), [development workflows](#development-workflows), [code and documents](#code-and-documentation) and [memory](#memory-across-sessions). For each one, I say who needs it and how to start. I updated this post in December 2026.

## Model routing

### Model selection by tier in [free-claude-code](https://github.com/Alishahryar1/free-claude-code)

free-claude-code is a **proxy**, a program that sits between a coding agent and the model. You keep Claude Code, Codex or another agent and change only the model behind it.

That's useful when you pay for a strong model even on small jobs, such as summarizing a test log. Claude has a large, a medium and a small model, called Opus, Sonnet and Haiku. You choose what replaces each one. In this example, only the Opus jobs stay with Claude.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 20}}}%%
flowchart TD
    A["Claude Code"] --> P["free-claude-code"]
    P -->|"Opus jobs"| O["Claude<br/>Opus"]
    P -->|"Sonnet jobs"| S["A cheaper<br/>model"]
    P -->|"Haiku jobs"| H["Your own<br/>computer"]
```

To set it up, run the installer from the project page, open the app and add a key for a model provider. It connects to more than 60 of them, and some have a free plan. A model that runs on your own computer works too. Install it only from the official page, because the project warns about copies.

### Account failover with [ccflare](https://github.com/snipeship/ccflare)

ccflare is a proxy for people with several Anthropic or OpenAI accounts. It sits between the coding agent and the model. When one account hits its limit in the middle of your work, ccflare tries another one from the same company. The model stays the same.

It runs on your own computer and needs [Bun](https://bun.sh/), a program that runs JavaScript. Download the code, then run `bun install` and `bun run start`. Add your accounts and watch the usage at `localhost:8080`. To connect Claude Code, set `ANTHROPIC_BASE_URL` as the project page shows.

ccflare keeps a history of every request, so a team should decide who can read it.

## Agent frameworks

### Delegating tasks with [deepagents](https://github.com/langchain-ai/deepagents)

Deep Agents is LangChain's ready-made agent. You use it as a library to build your own agent app. Planning, file tools and the handling of long conversations are already inside, so you don't have to write them yourself, and you can replace any part.

After `uv add deepagents`, the smallest version is one call to `create_deep_agent` with a model and a line about the job, such as “You are a research assistant.”

It can also give a task to a **sub-agent**, a helper with its own conversation. The long files stay with the helper, so the main conversation stays short.

```mermaid
sequenceDiagram
    participant M as Main agent
    participant H as Helper
    M->>H: Find why the test fails
    Note over H: Reads the long logs
    H-->>M: One short result
```

That result can leave out something important. I'd ask each helper for the file and line number, so the main agent can check.

### Reusable skills in [Hermes Agent](https://github.com/nousresearch/hermes-agent)

Hermes Agent, from Nous Research, is a personal agent that you talk to in a terminal, a desktop app or a chat app such as Telegram. You could ask it for a release report every Friday, for example.

With most agents, you explain the same steps again every week. After a complex job, Hermes can save the steps as a **skill**, a set of instructions it can use again and improve. A saved skill can also keep an old detail, such as last week's version number, so read it before you trust it.

Install the desktop app, or run the installer for the terminal and type `hermes`. It can also run on a small server, so it keeps working when your laptop is off.

## Development workflows

### Planning and testing with [Superpowers](https://github.com/obra/superpowers)

Superpowers gives a coding agent a full development process. It works with Claude Code, Codex, Cursor and several others.

Say you ask for “add CSV export”. Should the file have every row, or only the visible page? A coding agent often starts writing before anybody has answered that. With Superpowers, the code comes only after the questions, a design, a plan and a failing test.

```mermaid
flowchart TD
    A["Ask questions"] --> B["Show a design"]
    B --> C["Write a plan"]
    C --> D["Write a failing test"]
    D --> E["Write the code"]
    E --> F["Review the result"]
    F -->|"Next task"| D
```

In Claude Code, `/plugin install superpowers@claude-plugins-official` adds it. After that, it starts by itself when you ask for a feature. This is close to [spec-driven development](/chlog/blog/coding_today/), where you agree on what to build first. For a typo, all these steps are too much.

### Hooks and commands in [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

awesome-claude-code is a list of add-ons for Claude Code, such as saved instructions, commands and small programs that run by themselves, called **hooks**. Look here before you build one, because somebody may have already made it. People choose the entries by hand and describe each one, so you don't have to find the good ones on GitHub yourself.

The list has parts such as Security, Testing and Usage & Cost. One tool in it is `npx ccusage`, which shows what your sessions cost.

Read the code of a hook before you turn it on. A command waits until you ask for it, but a hook runs by itself on your computer.

## Code and documentation

### Finding callers with [GitNexus](https://github.com/abhigyanpatwari/GitNexus)

GitNexus turns a codebase into a map of its functions and the calls between them. So before you change a function, you can ask what else uses it. In this small made-up shop, a change to `getPrice` affects the two functions above it.

```mermaid
flowchart TD
    A["checkout"] -->|"calls"| C["getPrice"]
    B["showCart"] -->|"calls"| C
    C -->|"calls"| D["roundPrice"]
```

A text search for `getPrice` also finds the name in comments and unrelated code. GitNexus follows the real calls.

In your project, run `npx gitnexus analyze` and then `npx gitnexus setup`, which connects your coding agent. Then ask the agent “What would this change affect?”, or explore the map in a browser. The map can still miss a call. The [free license](https://github.com/abhigyanpatwari/GitNexus#license) is for noncommercial use, so check it before using GitNexus at work.

### Indexing code and documents with [graphify](https://github.com/safishamsi/graphify)

graphify maps a whole project, and not only the code. Documents, PDFs, images and videos go into the same map. An agent can then ask the map, and it doesn't have to read the same files again in every session.

In the [project's own test](https://github.com/Graphify-Labs/graphify/blob/3922235ebadb58afcd7436479ffb4bdae008133a/docs/how-it-works.md), reading all 52 files took about 70 times as many tokens, the pieces of text a model reads, as one question to the map. A small project saves almost nothing.

The name of the package has two y's. Run `uv tool install graphifyy` and then `graphify install`. Type `/graphify .` in your coding agent, and ask something like “Explain how the main components connect.” Each link in the map says whether it was written in the source or worked out by graphify, so you know which ones to check.

### Decision records in [Tolaria](https://github.com/refactoringhq/tolaria)

Tolaria is a free app for keeping notes as plain Markdown files in a Git folder. Most note apps keep your notes in their own format or online, where your coding agent may not be able to read them. With Tolaria, you write in an ordinary editor, and Claude Code, Codex or Gemini CLI can work in the same folder.

I'd use it for a team's decisions, with one note for each and a link to the note it replaces. You can see every old version. But Tolaria doesn't check whether a note is complete, so somebody still has to review them.

You can download the app, or run `brew install --cask tolaria` on a Mac. An app for iPhone and iPad is still in beta.

| | GitNexus | graphify | tolaria |
|---|---|---|---|
| Input | Code | Code, documents and media | Notes you write |
| Output | A map your agent can ask | A map and a report | Markdown files with history |
| Best for | “Understand this codebase” | “Understand this folder of stuff” | “Keep good notes for my agent” |

## Memory across sessions

I wrote about agent memory in more detail in [another post](/chlog/blog/coding_today/).

### Session history in [claude-mem](https://github.com/thedotmack/claude-mem)

claude-mem helps a coding agent remember earlier sessions. Normally a new session doesn't know what you did yesterday, so you explain it all again. With claude-mem, a second agent writes notes while you work, and the next session starts with a short list of them.

```mermaid
flowchart TD
    A["You work with<br/>your agent"] --> B["A second agent<br/>writes notes"]
    B --> C["The next session loads<br/>a short list of notes"]
    C --> D["It opens a note when<br/>it needs the details"]
```

Run `npx claude-mem install` once and work as usual. In the next session, you could ask “Why did we drop the first fix?” It works with Claude Code, Codex, Cursor and others. The code may have changed since a note was written, so test an old answer before you rely on it.

### Per-user preferences in [mem0](https://github.com/mem0ai/mem0)

Mem0 adds memory to an AI app that you build. You send it each conversation with the user's ID, and later you search with the same ID. It picks out the facts for you and finds them again by meaning, not only by exact words. To start, you need `pip install mem0ai` and a key for a model.

Say one user wants dates in local time and another wants UTC. If the app forgets them when the chat ends, both have to repeat it next time. You could send the whole chat history to the model each time, but that gets longer with every chat.

When a user changes a preference, Mem0 keeps the old fact next to the new one. Check that the new one comes back first.

### Relationships between records in [Cognee](https://github.com/topoteretes/cognee)

Cognee is a memory for agents that stores facts as a **graph**, a map of people and things and how they're connected. That helps when one note isn't enough. Take the question “Who owned this account on the day the change was approved?” In this made-up case, the answer is Lin, and you reach it by following the links.

```mermaid
flowchart TD
    A["The change"] -->|"approved on"| B["3 June"]
    A -->|"belongs to"| C["The account"]
    C -->|"owner until 30 June"| D["Lin"]
    C -->|"owner from 1 July"| E["Mai"]
```

A search by meaning would find similar notes, but not how they fit together.

Run `uv pip install cognee` and add a key for a model. Then there are two calls to learn. `remember` saves a note, and `recall` asks a question.

Two people with the same name can get mixed up, so give them clear IDs.

| Tool | How it finds a memory | Works with | Best for |
|---|---|---|---|
| claude-mem | A short index, then the details | Coding agents | Continuing yesterday's work |
| mem0 | Meaning, keywords and names | Your own app | Each user's preferences |
| cognee | Meaning and links | Your own app or agent | Facts that belong together |

## How the layers fit together

This map shows where each kind of tool sits around an agent. You don't need all of them, and not every tool works with every agent. I left out awesome-claude-code, because it's a list you read before you start.

<div align="center">

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 20}}}%%
flowchart TD
    You["You"] --> WF["Workflow<br/>superpowers"]
    WF --> Agent["Your agent<br/>Claude Code,<br/>hermes-agent or one<br/>built with deepagents"]
    Agent --> Route["Routing<br/>free-claude-code<br/>ccflare"]
    Agent --> Mem["Memory<br/>claude-mem<br/>mem0<br/>cognee"]
    Route --> LLM["LLM providers"]
    Mem ~~~ KG["Maps and notes<br/>GitNexus<br/>graphify<br/>tolaria"]
    Agent --> KG
```

</div>

I'd add one tool at a time, and only when I can name the problem it solves.

## My open questions

Working with agents reminds me of the web stack around 2012. I could understand each tool on its own long before I could explain where the work went. I'm still asking four questions.

- **Indexing.** How often can an agent use a code map before the next change makes it out of date?
- **Memory.** When is it worth keeping track of how facts are connected?
- **Routing.** Will teams want cheaper models and several accounts in the same product?
- **Workflow.** Superpowers, Spec Kit and BMAD turn development advice into something you can install. Which habits still help on the tenth small change?

This week I'd take one bug that needed three tries and run it again from the same commit, with one change to the setup. Then I'd compare the time, the cost and the number of tries.
