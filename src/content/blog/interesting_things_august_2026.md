---
title: "Infrastructure for coding agents — August 2026"
description: "Six finds this month — a computer made of state, a document intake, an agent-native QA, a self-updating wiki, a manager for agent fleets, and an agent that refines its own harness. Plus a late postscript: four tools from one vendor trying to staff the whole column at once. The theme: the org chart around the coding agent is filling in, seat by seat."
pubDate: "2026-08-06"
author: "locchh"
tags: ["ai-agents", "tooling", "sandbox", "testing", "documentation", "multi-agent", "security", "openai", "2026"]
draft: false
---

If you replaced your coding agent tomorrow, what would you have to rebuild?

[Last month](/chlog/blog/interesting_things_july_2026/) I was interested in how to repeat a good run. This month I'd like to try the same job with a different worker. Can the next one open the files, see why a test failed and pick up the work without asking me to tell the whole story again?

My August finds look a little like an org chart. There's a machine, an intake clerk, a tester, a technical writer, a manager and a colleague who remembers how we did it last time. Here are six projects I'd try in those roles, followed by four from OpenAI.

## Persistent files in Cloudflare Computer

Start with the machine. If a process spends an hour preparing a dataset and then crashes, I'd like to open its output from a fresh process. Renting the same machine for another hour just to keep a few files around feels like an expensive way to do that.

[Cloudflare Computer](https://github.com/cloudflare/computer) puts the authoritative filesystem in SQLite inside a **Durable Object**, a Cloudflare service that gives a particular workspace an identity and persistent storage. Different execution environments can attach to that workspace. You choose one when calling `workspace.runtime.exec`.

Follow the two calls below. The file changes hands. The running process doesn't.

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

Start from the project's shell and JavaScript examples. Register both backends on the same workspace. Write a tiny CSV, finish the call, then use a fresh JavaScript worker on the same workspace to count the rows. Which results can the worker read without rerunning the shell? A count you kept in a shell variable won't travel with the file.

The shell runs a Bash implementation in an isolate, a lightweight execution environment. JavaScript can use the workspace's file API directly. If you need a Linux binary, the container backend mounts the files through FUSE, which makes a remote filesystem look local. That adds synchronization work. I'd time a thousand small writes against a single write of the same total bytes.

This is [the argument I made about keeping state](/chlog/blog/state-engineering/) turned into an API. The [August preview](https://github.com/cloudflare/computer/blob/a2343576fd98c1eebf13099955417235c39c8852/README.md) was for experiments only. The current README distinguishes the main package from experimental components including the container backend. I'd still use that backend for prototypes.

## Document conversion with anydoc

Recovering the bytes is the easy part. Could the next agent tell a blank stock count from a count of zero? I tried a small example with [anydoc](https://github.com/firecrawl/anydoc), Firecrawl's Rust document converter.

Install `firecrawl-anydoc` in a Python environment and try this with version 0.2.5. Each row represents one warehouse. The first region name contains a character Markdown uses to end a cell.

```python
import anydoc

data = b'id,region,stock\n1,North|West,0\n2,South,\n'
print(anydoc.to_markdown_bytes(data, "csv"))
```

Here's the Markdown I got. Look at the backslash in the first row and the empty last cell in the second.

```text
| id | region | stock |
| --- | --- | --- |
| 1 | North\|West | 0 |
| 2 | South |  |
```

The pipe stays inside the region name. The first warehouse reported zero. The second provided no number. I'd want that distinction to survive a spreadsheet import before asking a model which warehouses need restocking.

Here's why the architecture caught my attention. The readers for Word, PowerPoint, Excel, OpenDocument, RTF, EPUB and CSV feed a common document model. One serializer turns that structure into Markdown. Fix escaping there and several formats benefit. If a reader drops a footnote before that step, the shared writer has nothing to recover.

I'd build a small collection of tricky files with merged cells, nested lists, footnotes and speaker notes. Check those details after conversion. The library recognizes many formats from their bytes. CSV has no reliable signature, which is why the example supplies a format.

PDF takes a separate path. Text PDFs convert locally. Image-only pages need optical character recognition, and opting into hosted OCR sends the document out for processing. Encrypted files need handling before conversion.

The project reports a median of 4.4 milliseconds per document in a warm run across 100 documents in fourteen formats. That excludes process startup. I'd use a library binding for a batch importer and measure the whole job. The MIT-licensed project offers Rust, Python, Node and WebAssembly options, plus a skill for agents including Claude Code and Cursor.

## Browser and API tests with TestSprite

[July's OpenTest example](/chlog/blog/interesting_things_july_2026/) needed someone to design a test that followed one order across three systems. I kept thinking about the empty seat at the table. Who would work out which paths to try when a coding agent adds a new feature every afternoon?

[TestSprite](https://www.testsprite.com/) takes a requirement and a running app. It can explore the interface, plan tests, drive a browser or call an API. It keeps passing tests for future runs. The interesting question is where it gets the **expected answer**.

Imagine our importer turns every blank count into a zero. The inventory page shows the stored value. If a test generator learns the rule by looking at that page, it might faithfully preserve the bug. I'd give it two known records and the product decision up front. Zero should display as 0. A missing count should display as “unknown.”

With a preview deployment and a configured project, use the [TestSprite command-line interface (CLI)](https://github.com/TestSprite/testsprite-cli) to draft the steps with `testsprite plan "Check that North|West shows 0 and South shows unknown" --steps`. Read the assertions and save the test with `testsprite apply`. Run that same test on a deliberately broken preview and the corrected one. A test that passes on both needs work.

On failure, the service packages the failing steps, screenshots, snapshots of the browser's page structure, test source and a suggested repair. I'd show the coding agent that evidence, keep the original assertion and rerun it after the fix. That gives the next worker a way to disagree with the suggested repair.

The Apache 2.0 CLI connects to a hosted product with paid plans. There's also a web app, continuous integration support and a Model Context Protocol (MCP) server for Claude Code and Cursor. I'd start with test accounts and sample data on a preview URL the service can reach.

## Documentation updates with OpenWiki

Suppose the test passes but the import guide still says missing counts become zero. The next person to change the importer has a perfectly good reason to bring the bug back.

LangChain's [OpenWiki](https://github.com/langchain-ai/openwiki) reads a codebase and writes linked Markdown pages. Its update job looks at what changed since the last successful run. You can schedule it in continuous integration and have it open a documentation pull request for review.

Start with a copy of the buggy importer and no existing wiki. Before applying the fix, run `openwiki --init` and check that the guide describes the old rule.

Apply the fix and its test, commit them, then run `openwiki --update`. Does the proposed edit change both the field description and the example a customer might copy? Search the resulting pages for the old rule.

Now leave the documentation request waiting for a week. The generator can run every hour and readers will still see the wrong example. **Measure the time from a code change to a corrected published page.** I'd also check how many proposed edits a maintainer has to reject. A noisy job can slow down the very queue it feeds.

The [August guide](https://github.com/langchain-ai/openwiki/blob/58a1358e1f7d5b883db7405f56dcbdac3c4d7fe5/README.md) describes a personal wiki with connectors for Notion, Slack and Gmail, plus a graph viewer that needs internet access to load libraries from third-party servers. The project uses the MIT license. I like that it checks Mermaid diagrams too. That's a chore I still do for this blog.

One detail matters for [a knowledge base that reorganizes in the background](/chlog/blog/how_to_build_knowledgebase/). With `.openwikiignore` you can keep a path out of the agent's reads. If a public test names the private feature, the agent can still infer the topic. Review the generated pages before making them public.

## Issue assignment and review in Multica

If a documentation request has sat for a week, who can pick it up? That's the question I'd take to [Multica](https://github.com/multica-ai/multica).

Assign an issue to a coding agent. A background process on your laptop or server starts an agent CLI you've already signed into. The workspace connects the issue, the run, its commands and tool calls, the reported cost and the pull request. A reviewer can follow the work without finding the right terminal window.

The [August project guide](https://github.com/multica-ai/multica/blob/fe592621882055b0204e0d89c4db1a187c154652/README.md) listed 26 agent CLIs and Git hosts including GitHub and GitLab. A squad can mix people and agents. A solution worth repeating can become a shared playbook. I'd start with an issue that needs a change and an independent review, with a person deciding whether to merge.

Try two equal batches of similar issues. Use one worker on the first and two on the second, with the same reviewer. Record assignment, patch and acceptance times. If both batches finish, compare elapsed time from assignment to the last acceptance. Did the second worker just move the wait to review?

For **reported agent cost per accepted change**, divide the cost of all runs, including abandoned attempts, by the number of accepted changes. One expensive retry can disappear in a dashboard full of cheap runs.

The board and the machine also control different things. An assignment says who should do the work. The local process has whatever access you gave it. I'd test with a disposable checkout and inspect which code snippets reach the run log. That's [the seat that needs a watcher](/chlog/blog/the_seat_needs_a_watcher/).

Multica has web, desktop and iOS clients. You can self-host with PostgreSQL using Docker Compose or Helm on Kubernetes. Read the [license](https://github.com/multica-ai/multica/blob/main/LICENSE) before planning a hosted or commercial offering. It includes Apache 2.0 text with additional terms.

## Session state in Prime Agent

An issue history can tell me that an agent spent an hour sorting test failures. Can I keep the sorted results? And can I keep the method it learned for next time?

[Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) from Prime Intellect has a different answer for each. The first uses a **recursive language model** (RLM). An agent works in a persistent Python environment. It can put a long log into a variable, split it up in code and call other agents through `rlm(...)`. Their answers come back as values the parent can process.

Imagine a thousand failures from five test suites. I'd group them by error message in Python, ask a helper for one explanation per group and keep the IDs of all the original failures. Those IDs let me drill back into a group without pasting a thousand traces into the conversation.

Try adding a timeout from a second service with the same message. If the helper now blames the wrong service, change the grouping key to include the service name. That's an improvement I might want again tomorrow.

The second idea is the **continual harness**. The harness is the code and instructions around the model. Prime Agent's `/refine` reviews a run and can save a lesson in supplemental prompts, memories or skills. It keeps snapshots so you can undo an update. In the August version those changes stay local to the session by default.

July's Evolver suggests instructions from old runs, too. I'd test the proposed rule on a fresh log before adopting it. To hand the work to another agent I'd save the grouped IDs to a file. If the rule also helps on the second log, I'd copy it into the repo instructions. The IDs belong to one investigation. The grouping rule might travel.

A background process lets you detach and return to a running session. Autonomous mode has turn, token and time budgets. The [August README](https://github.com/PrimeIntellect-ai/prime-agent/blob/61eb64748eb077e2a084432db92d101a2a83e146/README.md) also warns that generated Python runs with your user's permissions. Staying alive after a disconnect gives a process more time to act. I'd give it a separate, restricted environment and only the files it needs.

## My notes on persistent state

I keep coming back to the machine and the colleague who remembers. Cloudflare Computer lets the files outlive the process. With Prime Agent I can choose which procedure to keep after the conversation. Those are two things a new worker can use on day one.

I keep writing that the model is the rented part and the system around it is the job. This month, the job got listings.

## OpenAI tools for agent development

I wrote the six entries above first. Then three more projects crossed my desk and I went back to a fourth. All four come from OpenAI. How much of the work can I still take with me if I get everything from one vendor? I'd start by writing down the worker's access rules and keeping the evidence from each review.

### Permissions and approvals in [Codex](https://github.com/openai/codex)

With a coding agent on my machine, "what is it allowed to do" is only half the question. What happens when the task needs something outside that boundary?

Codex runs in a terminal, an editor or a desktop app. Its [permissions guide](https://developers.openai.com/codex/agent-approvals-security/) separates the operating system's restrictions on commands from the policy for requesting exceptions. Read-only mode lets you inspect files. Workspace-write allows edits inside the workspace and normally restricts network access. Full access removes those sandbox restrictions.

Try `codex --sandbox read-only --ask-for-approval never` in a scratch repo. Ask it to correct a typo in the README. Check the diff. Repeat from a clean copy, changing only `read-only` to `workspace-write`. Can it fix the typo now?

The word **never** is easy to misread. It turns off approval requests. A command the sandbox blocks stays blocked. Try the read-only case again, changing only `never` to `on-request`. Now the agent can ask for an exception.

Older examples also show an `untrusted` approval policy, which the current guide lists as retired. I'd record both settings with a run before asking a colleague to reproduce it.

The client is Apache 2.0. Model access is separate, typically through a ChatGPT sign-in or API key.

### Review coverage in [Codex Security](https://github.com/openai/codex-security)

The reviewer has a different problem. Yesterday's report flagged an issue in a file. Today's report is shorter. Did the fix work, or did today's review skip that file?

Codex Security can collect findings, check the supporting evidence and propose repairs. Its CLI and TypeScript software development kit (SDK) support several model providers. Teams can share a folder of review notes across projects. In Deep mode, workers repeat the review and can stop after several rounds with no new findings or at a preset limit.

For a codebase I maintain, I'd compare two saved reports with `scans compare` and the two report IDs. It can match findings by root cause across revisions. The [August README](https://github.com/openai/codex-security/blob/fb37bc996777a79a123afdc3b8f88d1236e07995/README.md) lists new, persisting, reopened, resolved and unknown findings. It also says, "Missing findings remain unknown when coverage is incomplete or their original location was not reviewed."

The [current comparison guide](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#matching-saved-scans) also distinguishes a finding that wasn't observed from a verified fix. Before closing a ticket I'd check the original location, the revision reviewed and the evidence for the repair. That's the detail I'd want in a continuous integration report.

The project uses Apache 2.0. Some requests and protected results require approval through Trusted Access for Cyber.

### Handoffs in [the Agents SDK](https://github.com/openai/openai-agents-python)

Imagine a customer asks why a shipment is late and whether they can change the address. A delivery specialist has the tracking details. The first agent knows the address can change only before dispatch. Who should write back?

In OpenAI's Python SDK, an agent combines a model, instructions and tools. The [delegation guide](https://openai.github.io/openai-agents-python/agents/) gives two ways to involve a specialist. With `as_tool()`, the specialist returns a result to the first agent. A **handoff** transfers control of the conversation to the specialist.

I'd run that two-part question both ways. With a tool call, the first agent can use the tracking result to answer both questions. For the handoff, pass the address policy along so the specialist can answer both. Check the trace for who answered and whether both requests survived. I'd prefer a handoff if the specialist then needs a long conversation with the customer.

Sessions carry history across runs. Guardrails can check inputs and outputs. The MIT-licensed SDK also supports sandbox agents working in containers, realtime and voice agents and more than a hundred other models. I'd keep the two-part question as a test when switching providers.

### JSON token counts with [tiktoken](https://github.com/openai/tiktoken)

Prime Agent lets me set a token budget. Multica shows me what a run cost. How much of the budget will I spend just telling the next agent which jobs are ready?

A token is a unit of text the model processes. I counted the tokens in the same hundred records in two layouts. With `tiktoken` 0.14.0 installed, this is the entire experiment.

```python
import json
import tiktoken

rows = [{"id": i, "state": "ready"} for i in range(100)]
pretty = json.dumps(rows, indent=2)
compact = json.dumps(rows, separators=(",", ":"))
assert json.loads(pretty) == json.loads(compact)

enc = tiktoken.get_encoding("o200k_base")
print(len(enc.encode(pretty)), len(enc.encode(compact)))
```

I got **1,802 tokens** for the indented text and **803** for the compact version. That's 999 fewer input tokens each time I include the list. The JSON parser sees identical data. I'd still ask the agent for all ready IDs above 89 in both layouts. Can it return exactly 90 through 99 each time?

Why such a gap? **Byte pair encoding** starts with bytes and merges common pairs into longer units. It can represent unfamiliar text and decode the result back to the original bytes. OpenAI's rule of thumb is about 4 bytes per token on average. Spaces, punctuation and repeated keys make an individual payload worth measuring.

The MIT-licensed library includes an educational module that shows the merges and a plugin mechanism for registering encodings. Use the encoding for your target model when sizing chunks. My numbers cover the strings alone. Tool definitions, message formatting and the answer all need room too.

That's why I went back to this one. [Starting at the cheap end](/chlog/blog/start_at_the_cheap_end/) is easier when I can turn "tokens" into a decision about what to send. For a list where every job is ready, could I send the state once and just the IDs?

## What I'd keep if I switched agents

I can see why one vendor would want to staff the whole org chart. I'd keep the access rules, the review evidence, the two-part customer question and the original JSON. With a different worker I'd check the permissions again, replay the question and count the input with the new model's encoding.

This week I'd give a second worker the same buggy checkout, the sample CSV, the rule about missing counts and access to run the saved test. Leave out the first agent's conversation. Can the new worker reproduce the problem and tell me when it's fixed? Whatever I have to explain again is the first thing I'd put in the repo.
