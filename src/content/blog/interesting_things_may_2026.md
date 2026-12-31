---
title: "Interesting Things in May 2026"
description: "Twelve open-source projects for working with AI agents: model routing, agent frameworks, development workflows, code maps and memory."
pubDate: "2026-05-01"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "knowledge-graph", "2026"]
---

These are the twelve open-source projects from my May notes. Most of them work with **coding agents**, AI programs that read your files, change code and run commands.

The projects are separate, so skip to the ones you need. They cover [model routing](#model-routing), [agent frameworks](#agent-frameworks), [development workflows](#development-workflows), [code and documents](#code-and-documentation) and [memory](#memory-across-sessions). I updated this post in December 2026, and it says where a project has changed.

## Model routing

### Model selection by tier in [free-claude-code](https://github.com/Alishahryar1/free-claude-code)

free-claude-code is a proxy, a program that sits between Claude Code and the model. It lets you use Claude Code with models from other companies, or with one that runs on your own computer. You choose what to use in place of Opus, Sonnet and Haiku, Claude's large, medium and small models. It now works with other coding agents too, such as Codex.

I'd move only the small jobs to a cheaper model, such as summarizing test output. Then I'd compare the cost of fixing a whole bug. If a summary leaves out the line number, the main model may have to read the full log again.

### Account failover with [ccflare](https://github.com/snipeship/ccflare)

ccflare is a proxy for people with several Anthropic or OpenAI accounts. It spreads requests over the accounts. When one account hits its limit, it tries another account from the same company. A dashboard shows the request history and the usage.

This helps only if the other accounts still have room, so I'd check the dashboard during a busy hour first. For a team, I'd also decide who can read the request history.

| | free-claude-code | ccflare |
|---|---|---|
| Stack | Python / FastAPI | Bun / TypeScript |
| Changes the model | Yes | No |
| Main feature | A different model for each name | Several accounts and a dashboard |
| Best for | Lower cost, local models | Teams with several accounts |

## Agent frameworks

### Delegating tasks with [deepagents](https://github.com/langchain-ai/deepagents)

Deep Agents is LangChain's ready-made agent that you can build on. It can already plan, work with files, run commands and shorten a long conversation. You can change any part of it.

It can also give a task to a **sub-agent**, a helper with its own conversation. The helper reads the long logs and sends back only the result, so the main conversation stays short. The result can leave out something important, though. I'd ask each helper for the file and line number, so the main agent can check.

### Reusable skills in [Hermes Agent](https://github.com/nousresearch/hermes-agent)

Hermes Agent, from Nous Research, runs on your computer or a server. You can talk to it in the terminal or in a chat app such as Telegram or Slack. After a complex job, it can save the steps as a **skill**, a set of instructions it can use again and improve.

I'd use it for a weekly release report. The first report can be right while the saved skill still has last week's version number in it. So I'd run the skill on a second release before trusting it.

| | deepagents | hermes-agent |
|---|---|---|
| Made by | LangChain | Nous Research |
| Main language | Python | Python and TypeScript |
| Main feature | Helpers with their own conversations | Skills that improve with use |
| Best for | Building your own agent app | A personal agent that's always on |

## Development workflows

### Planning and testing with [Superpowers](https://github.com/obra/superpowers)

Superpowers gives a coding agent a full development process. The agent first asks what you want and shows you a design. Then it writes a plan, gives each task to a fresh agent, starts with a failing test and reviews the result. It works with Claude Code, Codex, Cursor and several others.

Take a request like “add CSV export”. Should the file contain only the visible page, or every matching row? It's cheaper to answer that before there's any code. That's also the part of [spec-driven development](/chlog/blog/coding_today/) I'd try first. For a typo, I'd skip the whole process.

### Hooks and commands in [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

awesome-claude-code is a hand-picked list of tools for Claude Code, such as skills, hooks, commands and status lines. I'd look there before writing my own.

Check **when** a tool runs. A command waits until you ask for it. A hook runs by itself, for example after every file edit. So a two-minute check is fine as a command, but painful as a hook. Read the code of a hook before you turn it on, because it runs on your computer.

## Code and documentation

### Finding callers with [GitNexus](https://github.com/abhigyanpatwari/GitNexus)

GitNexus turns a codebase into a map of its functions and the calls between them. A coding agent can ask it “What calls this function?” or “What would this change affect?”. You can also explore the map in a browser. A text search is less exact, because it also finds the name in comments and unrelated code.

The map can miss a call, though. I'd start with a function whose callers I already know and compare. The [free license](https://github.com/abhigyanpatwari/GitNexus#license) is for noncommercial use, so check it before using GitNexus at work.

### Indexing code and documents with [graphify](https://github.com/safishamsi/graphify)

graphify maps a whole project, including code, documents, PDFs, images and videos. Your agent can then ask the map instead of searching the files. Each link says whether it was written in the source or worked out by graphify. I'd check the second kind in the original document.

In the [project's own test](https://github.com/Graphify-Labs/graphify/blob/3922235ebadb58afcd7436479ffb4bdae008133a/docs/how-it-works.md), reading all 52 files took about 70 times as many tokens, the pieces of text a model reads, as one question to the map. Building the map costs something too, and a small project saves almost nothing. So it pays off when you ask many questions about many files.

### Decision records in [Tolaria](https://github.com/refactoringhq/tolaria)

Tolaria is a free app for keeping notes as plain Markdown files. It works offline and keeps the full history in Git. Claude Code, Codex and Gemini CLI can work with the same files.

I'd use it for a team's decisions. When a decision changes, mark the old note as replaced and link to the new one. Then ask a fresh agent which rule applies. Tolaria doesn't check whether a note is complete, so somebody still has to review them.

| | GitNexus | graphify | tolaria |
|---|---|---|---|
| Input | Code | Code, documents and media | Notes you write |
| Output | A map your agent can ask | A map and a report | Markdown files with history |
| Best for | “Understand this codebase” | “Understand this folder of stuff” | “Keep good notes for my agent” |

## Memory across sessions

I wrote about agent memory in more detail in [another post](/chlog/blog/coding_today/).

### Session history in [claude-mem](https://github.com/thedotmack/claude-mem)

claude-mem helps a coding agent remember earlier sessions. A second agent takes notes while the first one works. The next session starts with a short index and opens the details only when it needs them. It began with Claude Code and now works with Codex, Cursor and others.

I'd try it on a bug that takes more than one day. In the second session, ask why the first fix was dropped. The code may have changed since then, so test an old answer again before you rely on it.

### Per-user preferences in [mem0](https://github.com/mem0ai/mem0)

Mem0 adds memory to AI apps. It saves facts about each user and finds them again by meaning, keyword or name.

Suppose your app serves many shops. One shop wants dates in local time, and another wants UTC. Save each preference under that shop's ID, and search only with the ID of the shop that's signed in. Mem0 keeps old facts next to new ones. So I'd change a preference and check that the new one comes back first.

### Relationships between records in [Cognee](https://github.com/topoteretes/cognee)

Cognee is a memory for agents that stores facts as a graph, a map of people and things and how they're connected. That helps when the answer needs several notes at once. One example is “Who owned this account on the day the change was approved?”

I'd try that question on three short notes with dates. Then I'd add a second owner with the same name. If Cognee mixes them up, the data needs clear IDs first.

| Tool | How it finds a memory | Works with | Best for |
|---|---|---|---|
| claude-mem | A short index, then the details | Coding agents | Continuing yesterday's work |
| mem0 | Meaning, keywords and names | Your own app | Each user's preferences |
| cognee | Meaning and links | Your own app or agent | Facts that belong together |

## How the layers fit together

This map shows where each kind of tool sits around an agent. You don't need all of them. I left out awesome-claude-code, because it's a list you read before you start.

<div align="center">

```mermaid
graph TD
    User[Developer]
    User --> WF[Workflow layer<br/>superpowers]
    WF --> Agent[Agent framework<br/>deepagents / hermes-agent / Claude Code]
    Agent --> Mem[Memory layer<br/>claude-mem / mem0 / cognee]
    Agent --> KG[Code maps and notes<br/>GitNexus / graphify / tolaria]
    Agent --> Route[Routing layer<br/>free-claude-code / ccflare]
    Route --> Models[(LLM providers)]
    Mem --> Storage[(Persistent store)]
    KG --> Storage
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
