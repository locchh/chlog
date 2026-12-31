---
title: "Interesting Things in May 2026"
description: "Twelve projects for working with AI agents: model routing, agent frameworks, development workflows, code maps and memory."
pubDate: "2026-05-01"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "knowledge-graph", "2026"]
---

These are the twelve projects from my May notes. Most of them work with **coding agents**, AI programs that read your files, change code and run commands.

The projects are separate, so skip to the ones you need. They cover [model routing](#model-routing), [agent frameworks](#agent-frameworks), [development workflows](#development-workflows), [code and documents](#code-and-documentation) and [memory](#memory-across-sessions). For each one, I say why you'd need it, how to start and what makes it special. I updated this post in December 2026.

## Model routing

### Model selection by tier in [free-claude-code](https://github.com/Alishahryar1/free-claude-code)

free-claude-code is a **proxy**, a program that sits between a coding agent and the model. It works with Claude Code, Codex and several others.

- **Why you need it:** you pay for a strong model even on small jobs, such as summarizing a test log. Or you want to use a model that runs on your own computer.
- **How to use it:** run the installer from the project page, open the app and add a key for a model provider. Then choose what replaces Opus, Sonnet and Haiku, Claude's large, medium and small models. For example, keep Opus for hard work and send Sonnet's jobs to a cheaper model.
- **What's special:** you keep the agent you know and change only the model behind it. It connects to more than 60 providers, and some of them have a free plan.

Install it only from the official page, because the project warns about copies.

### Account failover with [ccflare](https://github.com/snipeship/ccflare)

ccflare is a proxy, a program that sits between a coding agent and the model. It's for people with several Anthropic or OpenAI accounts.

- **Why you need it:** one account hits its limit in the middle of your work, while another still has room.
- **How to use it:** download the code, then run `bun install` and `bun run start`. This needs [Bun](https://bun.sh/), a program that runs JavaScript. Add your accounts and watch the usage at `localhost:8080`. To connect Claude Code, set `ANTHROPIC_BASE_URL` as the project page shows.
- **What's special:** it switches accounts for you and doesn't change the model. When one account hits its limit, it tries another one from the same company.

It keeps a history of every request, so a team should decide who can read it.

## Agent frameworks

### Delegating tasks with [deepagents](https://github.com/langchain-ai/deepagents)

Deep Agents is LangChain's ready-made agent. You use it as a library to build your own agent app.

- **Why you need it:** to build an agent from zero, you'd have to write the planning, the file tools and the handling of long conversations yourself.
- **How to use it:** run `uv add deepagents`. Then call `create_deep_agent` with a model and one line about the job, such as “You are a research assistant.”
- **What's special:** those parts are already inside, and you can replace any of them. It can also give a task to a **sub-agent**, a helper with its own conversation. The helper reads long files or logs and sends back only the result, so the main conversation stays short.

A helper's result can leave out something important. I'd ask each helper for the file and line number, so the main agent can check.

### Reusable skills in [Hermes Agent](https://github.com/nousresearch/hermes-agent)

Hermes Agent, from Nous Research, is a personal agent that you talk to in a terminal, a desktop app or a chat app such as Telegram.

- **Why you need it:** most agents don't remember how they did a job, so you explain the same steps every week.
- **How to use it:** install the desktop app, or run the installer for the terminal and type `hermes`. Then ask for something regular, such as a release report every Friday, sent to Telegram.
- **What's special:** after a complex job, it can save the steps as a **skill**, a set of instructions it can use again and improve. It can also run on a small server, so it keeps working when your laptop is off.

A saved skill can keep an old detail, such as last week's version number. Read it before you trust it.

## Development workflows

### Planning and testing with [Superpowers](https://github.com/obra/superpowers)

Superpowers gives a coding agent a full development process. It works with Claude Code, Codex, Cursor and several others.

- **Why you need it:** a coding agent often starts writing before it understands what you want. Take “add CSV export”. Should the file have every row, or only the visible page? It's cheaper to answer that before there's any code.
- **How to use it:** in Claude Code, run `/plugin install superpowers@claude-plugins-official`. Then ask for a feature as usual.
- **What's special:** it's a whole process, not one prompt, and it starts by itself. The agent asks questions, shows you a design, writes a plan, starts each task with a failing test and reviews the result.

This is close to [spec-driven development](/chlog/blog/coding_today/), where you agree on what to build first. For a typo, I'd skip Superpowers.

### Hooks and commands in [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

awesome-claude-code is a list of add-ons for Claude Code, such as skills, hooks, commands and status lines.

- **Why you need it:** there are too many add-ons to try them all, and somebody may have already built the one you want.
- **How to use it:** open the list and go to the part you need, such as Security, Testing or Usage & Cost. One tool there is `npx ccusage`, which shows what your sessions cost.
- **What's special:** people choose the entries by hand, and each one has a short description. If you only searched GitHub, you'd have to find the good ones yourself.

Read the code of a hook before you turn it on. A command waits until you ask for it, but a hook runs by itself on your computer.

## Code and documentation

### Finding callers with [GitNexus](https://github.com/abhigyanpatwari/GitNexus)

GitNexus turns a codebase into a map of its functions and the calls between them.

- **Why you need it:** before you change a function, you need to know what else uses it. A text search also finds the name in comments and unrelated code.
- **How to use it:** in your project, run `npx gitnexus analyze` and then `npx gitnexus setup`, which connects your coding agent. Then ask the agent “What would this change affect?”
- **What's special:** the answer comes from the real calls in the code, not from matching words. You can also explore the map in a browser.

The map can still miss a call. The [free license](https://github.com/abhigyanpatwari/GitNexus#license) is for noncommercial use, so check it before using GitNexus at work.

### Indexing code and documents with [graphify](https://github.com/safishamsi/graphify)

graphify maps a whole project, including code, documents, PDFs, images and videos.

- **Why you need it:** an agent reads the same files again in every session to understand your project. On a big project, that's slow and expensive.
- **How to use it:** run `uv tool install graphifyy`, with two y's, and then `graphify install`. Type `/graphify .` in your coding agent. After that, ask questions such as “Explain how the main components connect.”
- **What's special:** the map covers your documents as well as your code. Each link also says whether it was written in the source or worked out by graphify, so you know which ones to check.

In the [project's own test](https://github.com/Graphify-Labs/graphify/blob/3922235ebadb58afcd7436479ffb4bdae008133a/docs/how-it-works.md), reading all 52 files took about 70 times as many tokens, the pieces of text a model reads, as one question to the map. A small project saves almost nothing.

### Decision records in [Tolaria](https://github.com/refactoringhq/tolaria)

Tolaria is a free app for keeping notes as plain Markdown files.

- **Why you need it:** if your notes live in an online app, your coding agent may not be able to read them.
- **How to use it:** download the app, or run `brew install --cask tolaria` on a Mac. Then let Claude Code, Codex or Gemini CLI work in the same folder. I'd use it for a team's decisions, with one note for each and a link to the note it replaces.
- **What's special:** you get a comfortable editor, and an app for iPhone and iPad that's still in beta, but the notes stay ordinary files in a Git folder. Any other program can open them, and you can see every old version. Most note apps keep your notes in their own format or online.

Tolaria doesn't check whether a note is complete, so somebody still has to review them.

| | GitNexus | graphify | tolaria |
|---|---|---|---|
| Input | Code | Code, documents and media | Notes you write |
| Output | A map your agent can ask | A map and a report | Markdown files with history |
| Best for | “Understand this codebase” | “Understand this folder of stuff” | “Keep good notes for my agent” |

## Memory across sessions

I wrote about agent memory in more detail in [another post](/chlog/blog/coding_today/).

### Session history in [claude-mem](https://github.com/thedotmack/claude-mem)

claude-mem helps a coding agent remember earlier sessions. It works with Claude Code, Codex, Cursor and others.

- **Why you need it:** a new session doesn't know what you did yesterday, so you explain it all again.
- **How to use it:** run `npx claude-mem install` and work as usual. In the next session, ask “Why did we drop the first fix?”
- **What's special:** you don't write the notes yourself. A second agent writes them while you work. The next session loads only a short list and opens the details when it needs them.

The code may have changed since then, so test an old answer before you rely on it.

### Per-user preferences in [mem0](https://github.com/mem0ai/mem0)

Mem0 adds memory to an AI app that you build.

- **Why you need it:** your app forgets each user when the chat ends, so people have to repeat what they like.
- **How to use it:** run `pip install mem0ai`, add a key for a model and send each conversation with the user's ID. Then search with the same ID. For example, one user wants dates in local time and another wants UTC, and each gets their own answer.
- **What's special:** it picks the facts out of a conversation for you, and finds them again by meaning, not only by exact words. If you only kept the chat history, you'd have to send all of it to the model each time.

Mem0 keeps old facts next to new ones. When a user changes a preference, check that the new one comes back first.

### Relationships between records in [Cognee](https://github.com/topoteretes/cognee)

Cognee is a memory for agents that stores facts as a **graph**, a map of people and things and how they're connected.

- **Why you need it:** some answers need several notes at once. One example is “Who owned this account on the day the change was approved?” A search by meaning finds similar notes, but not how they fit together.
- **How to use it:** run `uv pip install cognee` and add a key for a model. Then use two calls, `remember` to save a note and `recall` to ask a question.
- **What's special:** it follows the links between facts as well as their meaning. You can also run it on your own computer.

Two people with the same name can get mixed up, so give them clear IDs.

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
