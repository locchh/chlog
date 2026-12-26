---
title: "Agent workflows and testing — July 2026"
description: "Fourteen open-source projects, two months on — from the model runtime up to a finished application. The theme isn't new capability; it's learning to operate the agent stack we already have."
pubDate: "2026-07-19"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "version-control", "inference", "observability", "2026"]
---

Your agent fixed a bug yesterday. Give it a similar one tomorrow. How much of yesterday's work can you count on it to repeat?

[In May](/chlog/blog/trending_tools_may_2026/) the agent stack reminded me of the web stack around 2012. I was trying to figure out which pieces belonged together. By July I had a more annoying question. If a run goes well, how do I find out *why*? Maybe the model made a good call. Maybe somebody left the right file open.

These fourteen projects give me ways to investigate. I'll start inside one turn, follow the work across runs and finish with two tools that can check what the agent shipped without calling a model at all.

I've included two updates since July. Synap revised its benchmark and OpenTest was archived.

## Session history and project notes

If you ask me "what is an agent application?" I'd open two projects and ask what I get to keep when a run ends. One lets you follow a tool call all the way back to the model. The other lets you close the app, switch models and see what the next one knows.

### The tool loop in [Tau](https://github.com/huggingface/tau)

Hugging Face's Tau is a terminal coding agent small enough to study. It reads project instructions from `AGENTS.md`, offers file and shell tools and saves sessions on disk. It can talk to OpenAI, Anthropic, OpenRouter, Hugging Face or a compatible local endpoint.

Try asking `tau` which command runs the tests in a small repo. Follow one read of the README through the [three Python packages](https://github.com/huggingface/tau/blob/c057eb78bdd15afff9b4042d2a77c00aa4a0b181/README.md). `tau_coding` provides the file tool and the terminal interface. `tau_agent` runs the loop and keeps the messages. `tau_ai` translates between those messages and a provider's stream of responses.

Open the saved session under `~/.tau/sessions/` and compare it with the answer on screen. Did the agent actually read the test instructions? If I were building a web client, that's the first thing I'd want to see. The terminal displays events. Another interface can listen to those events without implementing its own tool loop.

### Local Markdown notes in [Rowboat](https://github.com/rowboatlabs/rowboat)

A useful answer on Monday can get buried by Friday. Rowboat's desktop "AI coworker" builds a **Brain** from email, meetings, Slack and assistant conversations. It's a local collection of Markdown notes with links between people, projects and decisions. You can inspect those links outside the chat.

Try it with a sample meeting and a follow-up email that moves a deadline. Find the note for the project and follow its links. Then switch from a hosted model to a local one through Ollama or LM Studio. Can it explain both dates and identify the later decision?

The [desktop design](https://github.com/rowboatlabs/rowboat/blob/63a99e5fe4bf6349c6411f918be4b8836a72d802/README.md) lets you keep the notes when you change the model. That's a useful separation. If the email never made it into a note, changing models won't put it there. And a local vault still leaves you a choice about which excerpts a hosted model gets to read.

**My pick** is Tau to learn how a turn works and Rowboat to keep a project history I can inspect.

## Automating a workflow

A transcript tells me what happened. To repeat a good outcome, I need to decide which part to make routine. Should the agent choose a smaller change, follow a known sequence, or wake up every morning and find the next job?

### Code reuse with [Ponytail](https://github.com/DietrichGebert/ponytail)

The pitch is to make an agent "think like the laziest senior dev in the room." Ponytail is a skill with a decision ladder. Can we skip the feature? Does the repo already have it? Check the standard library, the platform, existing dependencies and a one-line solution before writing anything larger.

Try asking for a date picker twice from the same commit, once with the skill enabled. A browser already has `<input type="date">`. Test keyboard access, allowed dates and the submitted value on the browsers you support. If the product needs a range that crosses two months, ask both versions to handle that too.

In the [June benchmark](https://github.com/DietrichGebert/ponytail/blob/16f29800fd2681bdf24f3eb4ccffe38be3baec6b/benchmarks/results/2026-06-18-agentic.md), the team ran twelve feature tasks in a FastAPI and React repo, four times per task per setup. Claude Code with Haiku 4.5 and the skill averaged about 54% fewer added lines per task than the same setup without the skill. Deletions were excluded. The biggest cuts came when the platform already did the work.

**The best code is the code you never wrote.** I'd still run Ponytail's diff review and check what disappeared. Avoiding an unnecessary dependency is a win. A missing validation rule is a bug. The project offered different strictness settings and installation instructions for about twenty agents.

### YAML workflows in [Archon](https://github.com/coleam00/Archon)

If one run remembered to test the submitted date and the next one didn't, I'd try Archon. It's a "harness builder" for the steps surrounding a coding model. A YAML workflow can ask Claude Code to plan and implement a change, run a test command, request review and open a pull request.

Use `archon workflow list` to find a starting point. The [July guide](https://github.com/coleam00/Archon/blob/6be6e6fd40abf3f272a691d12759d2f6cf798332/README.md) listed 19 defaults, including issue fixes, refactors and reviews. Copy a small one. Make the test command return a failure and check that the workflow stops before the pull request. Limit the repair loop and put human approval before publishing.

The sequence is repeatable even if the patches differ. Each run gets a Git worktree, a separate checkout for its changes. Restore the real test command and try running two jobs at once. They can still collide if they reset the same test database.

Archon runs on TypeScript and Bun, with a CLI, a web dashboard and SQLite or PostgreSQL for state. If a job fails now, compare the run histories to see whether both jobs used the same database.

### Scheduled runs with [loop-engineering](https://github.com/cobusgreyling/loop-engineering)

I don't want to open an issue every morning asking an agent to review yesterday's new issues. I also don't want thirty identical comments on a ticket nobody has touched. That's the problem behind Peter Steinberger's suggestion, discussed in the [project guide](https://github.com/cobusgreyling/loop-engineering/blob/1a10ca76586a4a92c990963ef8e59e1acc2f33d9/README.md), to design the loop that prompts the agent.

The toolkit lists seven patterns, including daily triage, watching a pull request and checking failed builds. Each has a suggested schedule, level of independence and cost. In a scratch repo, use `npx` to try the daily triage template. Run `npx @cobusgreyling/loop init . --pattern daily-triage --tool claude`. Inspect the generated state and budget files before scheduling anything.

Start in report-only mode. Save the issue ID and last update time, then run twice on the same issues. The second report should be empty. Edit one issue and expect exactly one entry. A schedule keeps time. **Saved state is what keeps a schedule from becoming a very punctual spammer.**

**My pick** is Ponytail to shrink one task, Archon to repeat the checks in a run and loop-engineering to schedule runs. That's one more decision beyond the [spec-driven workflow I wrote about earlier](/chlog/blog/coding_today/). Who starts the next task?

## Reviewing code changes

Once jobs can run unattended, the review queue fills up. I'd like to know which behavior deserves attention before reading a few hundred changed lines.

### Function-level diffs with [sem](https://github.com/ataraxy-labs/sem)

Move a function called `eligible` to the bottom of a file and change one comparison inside it from `<` to `<=`. Git may show a large deletion and addition. The one character that changes the result is easy to miss.

The Rust CLI `sem` uses Tree-sitter to parse code into functions, classes and other named pieces. It compares those pieces across revisions on top of Git. The [July CLI guide](https://github.com/ataraxy-labs/sem/blob/488549b4f8ed13626814520a7fedefc824cfc095/README.md) describes support for more than two dozen languages and a server for the Model Context Protocol (MCP), so tools like Claude Code and Cursor can ask the same questions.

Compare `git diff` with `sem diff` on that move. Use `sem blame` on the file to find who last edited each function and `sem log eligible` for its history.

Two commands help with the review. For `sem impact`, try `sem impact eligible --tests` to find related tests. For `sem context`, try `sem context eligible --budget 4000` to limit how much code goes to the agent. See whether the 4,000-token budget includes the caller that passes the exact cutoff value.

I'd add one test right at the boundary. The structure tells me **where to look**. Only the requirement can tell me whether an equal value should pass.

## Changes to shared records

Git gives us a place to review two edits to the same function. What happens when two agents edit the same customer's history? One problem happens during the write. Another shows up weeks later when somebody asks a question.

### Graph branches in [Omnigraph](https://github.com/ModernRelay/omnigraph)

Omnigraph stores entities and their relationships in a graph. Its schema declares what kinds of records and links are allowed. A writer can work on a branch. A reviewer can compare the proposed version, the current main branch and their common starting point in a **three-way merge**.

Try the [local example](https://github.com/ModernRelay/omnigraph/blob/23e20e5ddbd8fd8a62d49b3c71c4e26585696314/README.md) with a customer linked to one account owner. Create two branches from the same version. On each branch, remove the old owner link and add a different replacement. Each branch now has exactly one owner.

In a test graph, merge the first branch into main. Now try to merge the second. Does it report a conflict? If both new links survive, the changes may satisfy the database and still break the rule that a customer has one current owner.

I'd check that rule before merging, then keep the commit history for whoever has to explain the change. That gets more valuable as more agents write to the graph.

The [July CLI was pre-1.0](https://github.com/ModernRelay/omnigraph/blob/23e20e5ddbd8fd8a62d49b3c71c4e26585696314/crates/omnigraph-cli/Cargo.toml). You can try an embedded graph on disk without a server. The shared setup runs a server and can store data in S3, R2 or MinIO. Clients can combine graph traversal, vector similarity and text search, including through MCP.

### Historical queries in [Synap](https://www.maximem.ai/)

Now suppose the changes were approved a month apart. Lin took over on June 1 and Mai took over on July 1. The records start in June. A search for “account owner” could find two excellent matches. A larger context window would give the model both names. Which one do you want?

Maximem's Synap takes conversations through an SDK, identifies entities and events and ranks the relevant facts for a given user. Try adding the two handovers in separate sessions for the same user. Ask who owned the account in July, in June and in May. The third answer should admit the dates don't go back far enough.

Maximem reported [92% on LongMemEval in June](https://www.maximem.ai/blog/synap-benchmark-results/), a benchmark for questions about earlier conversations. An October update on that page puts the score at 95.6% on all 500 questions.

I'd keep my three questions as a separate test. Two require different answers from the same history. The last one catches a system that always picks a name.

**My pick** is Omnigraph to review proposed writes and hosted Synap to try recall without running a database. Maximem now also offers Synap Core for self-hosting. Both projects bring me back to [the inference a real knowledge base needs](/chlog/blog/how_to_build_knowledgebase/). Keeping two records is easy. Knowing how they relate takes work.

## Replaying a failed run

Suppose the assistant still picked Mai for June. Did it retrieve the wrong handover, or did it get both notes and ignore a date? Asking again could change both the search results and the answer.

### Checkpoints in [Kitaru](https://github.com/zenml-io/kitaru)

ZenML's [July Python example](https://github.com/zenml-io/kitaru/blob/fc90cb8b00da647c0fa4ddb80bfdacf1e9cbe483/README.md) uses `@flow` around the job and `@checkpoint` around steps whose inputs and outputs you want to save. Give retrieval and answer generation separate checkpoints. The dashboard can now show which notes went into the answer. A crashed run can reuse completed work.

First replay the unchanged case. Then use the saved retrieval result to choose which step to change.

```mermaid
flowchart TD
    A[Inspect the recorded notes] --> B{Do the dates establish who owned the account in June?}
    B -->|Yes| C[Keep the notes and change the prompt]
    B -->|No| D[Change the search and keep the prompt]
    C --> E[Check the answers for June and May]
    D --> E
```

A prompt that asks for dates might help when both notes were present. The May question checks whether that change also taught the agent to guess when evidence is missing.

I'd use the self-hosted dashboard or MCP server to inspect the replay before turning on real tools. Replaying a recorded email receipt tells me how the next step handles it. Rerunning the send operation could mail the customer twice. The distinction matters as soon as an agent can change something outside its own process.

## Learning from past runs

A replay gives us a way to test an idea. Can we use a pile of failed runs to suggest which idea to try?

### Reusable instructions in [Evolver](https://github.com/EvoMap/evolver)

Evolver scans available session logs and memories for repeated failures and successful repairs. It looks for a matching **Gene** in its library. Each Gene pairs a small instruction with the conditions for using it. In the [July command-line workflow](https://github.com/EvoMap/evolver/blob/ea842c37feaec1bf11a9181b2d12b50e3896f3bd/README.md), it can propose a prompt for a host agent and write an event recording the attempt. What happens next depends on how the host is connected.

I'd try `--review` on a copy of the project before considering `--loop`. Pick a strategy like "repair-only" for a recurring failure and save "innovate" for a separate experiment. The project supports local use, integrations including Claude Code and Cursor and an optional hub for sharing.

Say several runs used today's owner for an older invoice. A proposed rule might ask the agent to compare the invoice date with the handover date. Keep one failed case out of the logs used to propose the rule. Replay it alongside a current invoice and a case with no handover date. A rule that always picks the older owner can fix yesterday's bug and make tomorrow's answer worse.

The [research team](https://arxiv.org/abs/2604.15097) compared ways to reuse experience across 45 scientific coding scenarios. Models solved more problems on average with compact Genes than with excerpts from skills at roughly 230 tokens apiece. A short warning about a past failure helped more than appending the whole failure.

That reminds me of [Arthur Samuel's 1959 checkers paper](https://www.cs.virginia.edu/~evans/greatworks/samuel1959.pdf), which put "machine learning" in its title. Samuel studied how a program could improve through play. Here the thing you can review and roll back in Git is an instruction.

I have one reservation about the word "open" here. The maintainers describe obfuscated core modules and [announced plans](https://github.com/EvoMap/evolver/blob/ea842c37feaec1bf11a9181b2d12b50e3896f3bd/README.md) to move future releases from GPL to source-available terms. I can inspect a proposed instruction more easily than I can inspect the code that chose it.

## Running a model locally

Repeated trials can get expensive. Running them locally sounds appealing until you see how much memory the model needs.

### Expert caching in [Colibri](https://github.com/JustVugg/colibri)

A **mixture-of-experts** model has groups of weights called experts. A router picks a few for each token. That distinction between total size and active work, which I explored in [*What Comes After the Transformer?*](/chlog/blog/what_comes_after_transformer/), gives Colibri a way to run GLM-5.2, a model with 744 billion parameters, without fitting every weight in graphics memory.

This C engine can stream experts from disk, cache frequently used ones in RAM and keep some in GPU memory. The CPU path has no external engine dependencies. CUDA and Apple's Metal add GPU options. You still need space for the weights. If each token needs different data from disk, you spend much of your time waiting for reads.

With the weights prepared, try `./coli chat` or `./coli serve` for an OpenAI-compatible endpoint. Time a cold start, then try several similar coding prompts. Switch to another language or subject. Watch disk reads, time to the first token and tokens per second after that. **A warm cache can flatter a benchmark if real users change subjects more often.**

The [July project notes](https://github.com/JustVugg/colibri/blob/570deac8554fa90be372c1846bb6368c53328686/README.md) report 0.05–0.1 tokens per second for GLM-5.2 cold on a laptop with 25 GB of RAM. At that speed I'd leave a batch overnight before I'd try to chat.

A [test of the same model on one host with six RTX 5090s](https://github.com/JustVugg/colibri/blob/570deac8554fa90be372c1846bb6368c53328686/docs/experiments/glm52-6x5090-2026-07-12.md) shows why placement matters. With the same prompt and output length, Colibri generated 2.30 tokens per second while some experts still had to load from disk. Keeping all the experts in RAM and GPU memory eliminated disk waits and raised that to 5.77. Both rates exclude loading the model and processing the prompt.

Back to the invoices. I'd time all three cases from a cold start and again with a warm cache. Would I run them after every prompt change at that speed?

## A job application workflow

Before paying for another model call, I'd ask what a second agent could catch and what ordinary software could check. This next project uses both.

### Drafting and review in [ai-job-search](https://github.com/MadsLorentzen/ai-job-search)

Fork the project and run `/setup` in Claude Code to build a profile from a CV or an interview. Use `/scrape` to find openings, then `/apply <url>` on a posting. The skills evaluate fit, draft a tailored CV and cover letter in LaTeX, compile the PDFs and check what an applicant tracking system can read.

The interesting part is the **drafter and reviewer**. One agent writes. Another starts with a fresh conversation, checks the employer and challenges the draft. The first revises. Both can still repeat an invention if the reviewer treats the draft as evidence.

I'd try a posting that asks for team leadership with a profile that says “mentored one intern.” Make the reviewer point to a source for every claim. If “managed a team” survives, a polished PDF just made the application worse.

Use `pdftotext` to extract the final PDF text too. An accurate claim in a column a parser skips won't help.

The [author's account](https://github.com/MadsLorentzen/ai-job-search/blob/7a753f3cd40ae8561cc13b2bbb5663fb06a121fb/README.md) reports 69 applications, 20 first interviews and a signed offer. That's one search with no control group. The job boards lean Danish and can be swapped. Files live locally, but the model may be remote. Instructions tell the agent to treat job ads as untrusted text and ignore embedded commands and links. I'd still review the application before sending it.

## Testing across systems

That PDF check is a good reminder. Some of the best feedback you can give an agent comes from running ordinary software. The last two projects cover a user journey and the services underneath it.

### Cross-device tests with [OpenTest](https://github.com/mcdcorp/opentest)

A shopper places an order on the web. The phone app should show it. A web test and a mobile test can both pass while looking at different orders.

OpenTest, from McDonald's, describes test steps as keywords in YAML. A synchronization server directs workers called actors. One can drive a browser with Selenium, another can drive a phone with Appium and a third can query an HTTP API.

I'd carry the order ID from the browser step to both other checks. Wait for that exact order to appear, with a timeout, and inspect which actor saw it first. A fixed sleep tells you much less when the test fails.

The [last GitHub release](https://github.com/mcdcorp/opentest/releases) dates to 2022. An update since July made the choice easier. The repository was archived in August 2026. When it shows up on an "agent" list, I'd borrow the way it coordinates tests across clients. I'd want a maintained runner for a new suite.

### AWS emulation with [Floci](https://github.com/floci-io/floci)

If the phone also shows yesterday's order in a brand-new test account, check the test environment too. Floci emulates AWS services locally. Point the AWS SDK, CLI or Terraform at `localhost:4566` with test credentials. The application can use familiar storage and queue APIs without sharing a cloud account.

I'd use the project's Docker Compose setup in a separate job for each test run. Create a queue, send an order ID, consume it and tear the environment down. Start fresh and verify the queue is gone. A persistent volume can quietly bring yesterday's state back.

The [July project notes](https://github.com/floci-io/floci/blob/024d74e5c4e9f30472298b1c5342b340b3db8704/README.md) describe an MIT-licensed alternative to LocalStack with a small native binary and Docker containers for services such as PostgreSQL. I'd use it for quick feedback in continuous integration and keep a small check against the real services for permissions and delivery behavior.

My answer to the question I started with is to **save the evidence, then repeat the check**. This week I'd save the input, the tool results and one check from a job that went well. Rerun the task a few times from the same clean checkout and apply the check to each result. If it fails, find the first place the runs differ. That's where I'd try one of these tools.

Then try a second bug with the same underlying requirement. That's the run that tells me whether I can reuse yesterday's fix or just reproduce yesterday's answer.
