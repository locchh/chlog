---
title: "Troubleshooting coding agents — May 2026"
description: "A tour through twelve open-source projects shaping how we build, route, and remember work with AI agents."
pubDate: "2026-05-01"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "knowledge-graph", "2026"]
---

A coding agent takes three tries to fix a bug. Would you pay for a better model, give it a map of the repo, or teach it to run the failing test first?

I'd open the transcript. Three rate limits, three edits to the wrong function and three sessions spent rediscovering the same workaround all look like a slow agent. Each calls for a different fix.

Here's how I'd try the twelve projects in my May notes. Follow a request from the model call to the next session, or jump to the place where yours went wrong.

## Model routing

Look at the first model call. Did you pay a premium for a routine summary, or did you spend most of the time waiting for quota? I'd try a different route for each. If the answer was quick and cheap and the edit was wrong, skip ahead to the tool calls.

### Model selection by tier in [free-claude-code](https://github.com/Alishahryar1/free-claude-code)

Suppose you like Claude Code's editor and tools, but you make hundreds of small requests to summarize test output. This FastAPI proxy accepts the Anthropic Messages format and lets you map the Haiku, Sonnet and Opus slots to different backends. Those names become routing choices. An Opus request can end up at a local model.

The [May setup](https://github.com/Alishahryar1/free-claude-code/blob/135c2511152ffc9a8409e6b1a64d5498dab6ad5c/README.md) includes NVIDIA NIM, OpenRouter, DeepSeek, LM Studio, llama.cpp and Ollama. Point the client at the proxy. Have it request Haiku for summaries and Sonnet for edits. Set only `MODEL_HAIKU` to the cheaper backend. The [model picker instructions](https://github.com/Alishahryar1/free-claude-code/discussions/299) cover opting into discovery through `/v1/models` in Claude Code 2.1.126+.

I'd replay ten failed builds. Can the cheaper model name the first failed assertion and keep the file and line number? If it drops the line, the coding model may have to read the entire log again. **Price the whole fix**, including retries and extra reads. That's how a free summary can cost money.

### Account failover with [ccflare](https://github.com/snipeship/ccflare)

A team with several authorized accounts can have spare capacity while one account is rate limited. ccflare keeps each provider's native request format. It routes `/v1/anthropic/*` and `/v1/openai/*` separately, balances accounts and can retry on another account when one hits its limit.

Point one test client at the matching prefix. Send an ordinary request, then check which account handled it in the dashboard. During the next busy period, compare the time spent waiting for a response with the retry history. Are the other accounts idle, or are they all slowing down together?

That distinction decides whether failover helps. Switching accounts can use spare quota. If every account relies on the same unavailable service, a retry adds another wait. I'd also decide who can see request history before routing a team's prompts through one machine.

Here's the choice I'd make with a failed request in hand.

| | free-claude-code | ccflare |
|---|---|---|
| Stack | Python / FastAPI | Bun / TypeScript |
| Model translation | Yes (NIM ↔ Anthropic) | No (native passthrough) |
| Main feature | Per-tier provider routing | Account failover + dashboard |
| Best for | Cost optimization, local models | Multi-account teams |

Both proxies can leave the interface looking familiar. Only the first experiment changes the model doing the work. If the model answers promptly and the agent still goes in circles, follow the tool calls.

## Agent frameworks

An agent has to decide when to read a file, delegate a search, run a test and stop. When a framework promises an agent that's "ready to run", I want to know which of those decisions I can reuse.

### Delegating tasks with [deepagents](https://github.com/langchain-ai/deepagents)

Ask one agent to investigate a failure across three services and its conversation can fill up with logs before it makes a single edit. LangChain's Deep Agents gives each helper its own conversation. The parent gets a result back and can keep working on the original problem.

Try the [terminal coding agent](https://github.com/langchain-ai/deepagents/blob/9dd15baddefab8a361c403f6f9f17fa91bae71e8/README.md) to see the loop, or build it into an app with the Python SDK. The agent can plan with `write_todos`, inspect and change files with `read_file`, `write_file` and `edit_file`, run shell commands and summarize long histories. LangGraph runs the steps as a graph and supports streaming and checkpoints for saving progress.

I'd send a helper to each service and ask for a failing test, a file and a line number. Ask the parent to reproduce one failure before editing. A short summary saves space by leaving things out. **A reference to the evidence lets the parent recover what the helper left out.** If the parent has to repeat all three searches, delegation bought very little.

### Reusable skills in [Hermes Agent](https://github.com/nousresearch/hermes-agent)

What if the same investigation comes back every release? Nous Research's Hermes can turn the steps it used into a **skill**, a set of instructions it can read and revise on a later run. It also keeps memories and can search past conversations. The [Agent Skills format](https://agentskills.io) makes the instructions portable across tools that understand it.

I'd use Hermes for a weekly release report. Start in the terminal, give it last week's tag and the current tag, then ask it to save a skill that accepts two tags. Does it use both inputs or hard-code last week's tag? Run it again on a different pair. A perfectly accurate first report can leave behind a broken procedure.

The [May README](https://github.com/nousresearch/hermes-agent/blob/51c68d4ab1a9e3c62fb1048fccb84144c409f0e7/README.md) listed six terminal backends, including local execution, Docker and SSH, and 200+ models through OpenRouter. A gateway connects Telegram, Discord, Slack, WhatsApp, Signal and email. I'd budget separately for the machine running Hermes and for the provider running the model.

Deep Agents lets a developer design the work inside a run. Hermes can carry a way of working from one run to another. Here's what I'd build with each.

| | deepagents | hermes-agent |
|---|---|---|
| Provenance | LangChain | Nous Research |
| Core stack | Python + LangGraph | Python + TypeScript |
| Differentiator | Compiled graph, sub-agent dispatch | Skill self-improvement, multi-platform |
| Best for | Building production agent apps | Always-on personal/research agent |

In either case, who checks that the procedure is worth repeating?

## Development workflows

Take a feature request like “add CSV export.” The agent could split it into tasks immediately. If nobody decided whether to export the visible page or every matching row, all those tasks share an expensive guess.

### Planning and testing with [Superpowers](https://github.com/obra/superpowers)

This is the failure I think of as "agent jumps straight to code, ships a mess." Superpowers describes itself as "a complete software development methodology for your coding agents." Its [May workflow](https://github.com/obra/superpowers/blob/f2cbfbefebbfef77321e4c9abc9e949826bea9d7/README.md) packages the process into skills that activate as the work progresses.

Watch where a wrong answer about pagination would first become visible.

1. **Brainstorming** asks which rows belong in the export and gets agreement on a design.
2. **Git worktrees** give the change its own working directory and branch.
3. **Planning** breaks the design into tasks the guide targets at 2–5 minutes each, with files and checks.
4. **Subagent-driven development** assigns a fresh agent to a task and reviews the result.
5. **Test-driven development** happens inside each task above. The helper starts with a failing test, makes it pass and cleans up the code.
6. **Code review** checks the combined change against the plan.
7. **Branch completion** offers ways to land the change and clean up the workspace.

Say the user wants all matching rows. Give the test three matches and a page size of two. An export of two rows should fail. The test can now communicate the decision to every helper, even if none of them saw the design discussion.

That's the part of [spec-driven development I wrote about earlier](/chlog/blog/coding_today/) I'd try first. The project has instructions for Claude Code, Codex, Cursor, Gemini CLI and GitHub Copilot. For a typo, I'd skip the ceremony.

### Hooks and commands in [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

Maybe your team already reviews designs. You just want to catch exports that fail on a comma inside a field. Before writing another `/review` command, look for a hook that runs tests in this curated list of skills, hooks, commands, plugins, integrations and orchestrators. Its [resource table](https://github.com/hesreallyhim/awesome-claude-code/blob/main/THE_RESOURCES_TABLE_NEW.csv) lets you inspect individual entries as the directory changes.

The distinction I'd look for is **when the code runs**. A command waits for someone to ask. A hook can run on every matching event. A useful two-minute check becomes painful if it runs on every file edit.

Once you find a hook, read its script. Try it in a disposable repo with a test for a field like `"Paris, France"`. Check a broken export and a clean one before enabling it for the team.

My May notes put Superpowers at 175k stars and the directory at 42k. Those counts told me where to look. The broken export tells me which check to keep.

## Code and documentation

The test says what the export should do. To change it safely, the agent still needs to know who calls the exporter, where the requirement came from and which version of that requirement is current. Those are three different searches.

### Finding callers with [GitNexus](https://github.com/abhigyanpatwari/GitNexus)

When you rename a shared method, a text search will find its name in comments and unrelated classes. GitNexus parses code with Tree-sitter, connects symbols and calls, then groups related code and scores the connections. You can explore a repo or ZIP in the browser via WebAssembly, or build a local index with the CLI.

The [May implementation](https://github.com/abhigyanpatwari/GitNexus/blob/66daf27910d2eb24c3c5050aa1d497b3b423729f/README.md) covered 14+ languages and described 16 tools for the Model Context Protocol (MCP), the interface an agent uses to query the index. LadybugDB stores links and vectors, lists of numbers used to find similar items. Sigma.js draws the graph. Editors and agents including Cursor, Claude Code, Codex and Windsurf can ask for callers directly.

Check the [GitNexus license](https://github.com/abhigyanpatwari/GitNexus#license) before using it at work. The repository lists PolyForm Noncommercial and offers commercial licensing separately.

Try the current CLI in a checkout with `npx gitnexus analyze --index-only`. Pick a symbol with a caller you already know. For a method called `exportRows`, run `npx gitnexus impact exportRows --direction upstream`. Check the first few callers against the source, then look for one reached through configuration. A missing edge there is a reason to run an integration test before renaming the method.

### Indexing code and documents with [graphify](https://github.com/safishamsi/graphify)

A call graph can tell you which code writes a CSV. Why does the first column have a strange name? The answer might be in a customer's sample file, a design note or a recorded meeting.

Graphify's [May pipeline](https://github.com/safishamsi/graphify/blob/3922235ebadb58afcd7436479ffb4bdae008133a/README.md) combined Tree-sitter parsing for 25 languages and a SQL parser with extraction from Markdown, PDFs and images. Whisper could transcribe audio and video locally. The Leiden algorithm groups closely connected items without needing a vector for every item. You get an interactive HTML graph, a `GRAPH_REPORT.md` highlighting the most connected concepts ("god nodes") and surprising links, and `graph.json` for later queries.

Try it on one module and its design notes. Follow an `INFERRED` connection back to the original paragraph before treating it like an `EXTRACTED` fact. Review `AMBIGUOUS` links with a human. The confidence score helps sort that queue. It can't tell you whether the customer still needs the old column.

The [published benchmark](https://github.com/Graphify-Labs/graphify/blob/3922235ebadb58afcd7436479ffb4bdae008133a/docs/how-it-works.md) gives a good reason to measure your own searches. Reading all 52 files, including code, five papers and four images, took **71.5x** the tokens of a graph query. The comparison excludes building the graph. On six synthetic files the ratio was about one to one.

Would your agent really read all 50+ files? Compare with its usual targeted search on questions it answers correctly. If indexing takes 50,000 tokens and each lookup saves 5,000, you break even after ten lookups. Rebuilding the index tomorrow could wipe out the gain.

### Decision records in [Tolaria](https://github.com/refactoringhq/tolaria)

If two documents disagree, a better search may just surface both more quickly. Tolaria is a local Tauri and React desktop app for keeping a Markdown vault in Git. Notes carry YAML metadata and the app commits changes on save. You can work offline and let Claude Code, Codex CLI or Gemini CLI read the same files.

Try keeping specs, project goals and architecture decisions together. Mark the old export spec as superseded, link to its replacement and inspect the Git diff. Ask a fresh agent which rule applies and have it cite the current note. Now you can review a change to the decision alongside a change to the tests.

Tolaria's types help you browse. They don't require a status field. If the agent relies on that field, add a check for it when reviewing a spec.

Here's what each tool can give the next person who opens the project.

| | GitNexus | graphify | tolaria |
|---|---|---|---|
| Input | Code repos | Code + docs + media | Hand-authored markdown |
| Output | Interactive graph + MCP tools | HTML graph + report + JSON | Vault of files + git history |
| Storage | LadybugDB (graph + vector) | NetworkX + JSON cache | Plain markdown files |
| Best for | "Understand this codebase" | "Understand this folder of stuff" | "Curate context for my agent" |

A durable decision belongs in that shared record. Yesterday's debugging detour or one user's preferred export format has a different audience. That's where memory gets interesting.

## Memory across sessions

I [wrote about agent memory](/chlog/blog/coding_today/) in more detail before. This time I'd try recovering three things in a new session. Can I get back a command I ran, a user's latest preference and the owner of an account at a particular time?

### Session history in [claude-mem](https://github.com/thedotmack/claude-mem)

Claude Code can lose the reason you ruled out a fix when its conversation ends. The [May version of claude-mem](https://github.com/thedotmack/claude-mem/blob/36b0929faef129157723682bafa3ab9e17b0695d/README.md) used hooks including `SessionStart`, `UserPromptSubmit` and `PostToolUse` to collect and retrieve compressed observations with SQLite and Chroma.

Try a second session after a failed migration. Search for the migration name, scan the compact index, open the timeline around the failed attempt and fetch the full detail for just that observation. This saves context when the useful clue is one command among hundreds.

Check the recorded output too. The plugin supports `<private>` tags to exclude material from automatic capture. I'd verify what was stored with a harmless marker before using it on real logs. A record of last week's failure is a clue to reproduce against today's code.

### Per-user preferences in [mem0](https://github.com/mem0ai/mem0)

An export assistant serves many shops. Here each shop has one shared account and one export preference. One shop wants dates in local time, another wants UTC. Both preferences look equally relevant to a search for “date format.” The application knows which customer is asking. Pass that identity into retrieval.

With the Python SDK, add a preference using `memory.add("Use UTC for exports", user_id="shop-a")`. Query with `memory.search("export time zone", filters={"user_id": "shop-a"})`. Take the ID from the signed-in session.

Give shop B a preference for Tokyo time. Now change A to Paris time. Check every result for a leak from the other shop. The April version can keep both the old and new preferences, so check which one ranks first. Does A still get UTC?

Mem0 supports user, session and agent memory. It combines semantic similarity, keyword ranking with BM25 and entity matches.

Its [April single-pass extraction results](https://github.com/mem0ai/mem0/blob/79793b0d2e14bb0d01a00c41d2744edc9b152f57/README.md) put [accuracy on LoCoMo conversation questions](https://mem0.ai/library/context-engineering/context-window-is-ram-not-storage-why-most-agent-failures-happen-how-to-fix-them-in-2026) at 91.6%, up from 71.4% for the earlier algorithm. The team reported about 7K tokens on average per retrieval and 0.88s median retrieval time. The two-shop test checks something the score can't settle.

### Relationships between records in [Cognee](https://github.com/topoteretes/cognee)

Who owned the account when the format change was approved? The most similar note might be today's account page. To answer correctly you need the earlier owner, the approval and their dates together.

Cognee links entities in a graph and can select between graph and vector search. Its API offers `remember`, `recall`, `forget` and `improve`. Try `await cognee.remember(...)` on two dated handover notes and an approval, then ask `await cognee.recall(...)` who owned the account on the approval date. Check the source notes.

Now add a second customer with the same display name. A mistaken link can make a convincing history out of two unrelated accounts. This is where defining entity types and stable IDs earns its keep. For a shared deployment I'd also check whether each customer sees only their own records and what the audit trail shows.

Here's how each May project finds a memory.

| Tool | How it retrieves | Works with | Strength |
|---|---|---|---|
| claude-mem | Index, timeline, details | Claude Code | Resume an investigation |
| mem0 | Vectors, BM25, entities | Multiple models | User preferences |
| cognee | Vector and graph search | Multiple models | Linked records |

Pick the smallest unit you need to recover. A command, a preference and a dated relationship need different tests for a correct answer.

## How the layers fit together

The storage box stands for all the places the tools keep data. They can use separate databases, and some combinations need integration work. I left awesome-claude-code out because you consult the directory before a run.

Trace one request through the diagram. The agent can ask for prior work, look up code or call a model. Each branch is a separate place to look for wasted work.

<div align="center">

```mermaid
graph TD
    User[Developer]
    User --> WF[Workflow layer<br/>superpowers]
    WF --> Agent[Agent framework<br/>deepagents / hermes-agent / Claude Code]
    Agent --> Mem[Memory layer<br/>claude-mem / mem0 / cognee]
    Agent --> KG[Codebase intelligence<br/>GitNexus / graphify / tolaria]
    Agent --> Route[Routing layer<br/>free-claude-code / ccflare]
    Route --> Models[(LLM providers)]
    Mem --> Storage[(Persistent store)]
    KG --> Storage
```

</div>

I'd start with one of two setups and add a piece only when a transcript gives me a reason.

- **Working in Claude Code?** Try Superpowers on a feature with an unclear spec. Add claude-mem for repeated investigations, GitNexus for callers or graphify for mixed documents. Try ccflare if you're waiting on one of several accounts.
- **Building an agent?** Start with Deep Agents. Test mem0 for preferences or Cognee for linked histories. Add graphify for recurring document searches and routing like free-claude-code's when a second provider can handle a particular task.

In both setups, save the original failure. You need it to see whether the next attempt got any better.

## My open questions

This reminds me of the web stack around 2012. I could understand each tool on its own long before I could explain where the work went. Four changes in particular have my attention.

- **Indexing.** How often can an agent reuse a graph before the next change makes it stale?
- **Memory.** When is following a relationship worth the effort of keeping identities and dates straight?
- **Routing.** Will teams want price comparisons and account failover in the same product?
- **Workflow.** Superpowers, Spec Kit and BMAD turn development advice into something you can install. Which habits still help on the tenth small change?

This week I'd take one bug that needed three tries and replay it from the same commit with one change to the setup. Did the test pass? Compare elapsed time, total cost and retries. If an extra check prevented two more attempts, I can point to the step in the transcript that earned its keep.
