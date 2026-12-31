---
title: "Interesting Things in July 2026"
description: "Fourteen projects, mostly for running AI agents: small agents to learn from, repeatable workflows, shared memory, replay, local models and testing."
pubDate: "2026-07-19"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "version-control", "inference", "observability", "2026"]
---

These are the fourteen projects from my July notes. Most of them help you run AI agents, programs that use a model to do a job in several steps. A few are ordinary developer tools.

The projects are separate, so skip to the ones you need. They cover [agents and notes](#agents-and-notes), [workflows](#automating-a-workflow), [code review](#reviewing-code-changes), [shared memory](#shared-records-and-memory), [past runs](#learning-from-past-runs), [local models](#running-a-model-locally), [job applications](#a-job-application-workflow) and [testing](#testing-across-systems). For most of them, I say who needs it and how to start. I updated this post in December 2026, and two of the projects have changed a lot or stopped since July.

## Agents and notes

### How a coding agent works in [Tau](https://github.com/huggingface/tau)

Tau, from Hugging Face, is a small coding agent for the terminal. Its code is short and meant to be read, while most coding agents are too big for that. So it suits anyone who uses an agent every day and wonders what happens inside. The main part is this loop.

```mermaid
flowchart TD
    A["Your request"] --> B["Ask the model"]
    B --> C{"Does it want<br/>to use a tool?"}
    C -->|"Yes"| D["Read a file, edit code<br/>or run a command"]
    D --> B
    C -->|"No"| E["Show the answer"]
```

Run `uv tool install tau`, go to one of your projects and type `tau`. Use `/login` to connect a model, then ask Tau to “explain what this project does”. After that, open Tau's own code and look for the loop in `tau_agent`.

### A group chat for agents in [Rowboat](https://github.com/rowboatlabs/rowboat)

Rowboat is now a group chat where people and AI agents work together. In July it was a desktop assistant that remembered your work.

If you use several agents today, you probably copy results from one to another by hand. In Rowboat, you add them to one chat and give them a shared goal. They can mention each other and hand over work, while you see every step and can stop them. Download the app and start an agent there, or connect one you already use, such as Claude Code.

I still like one idea from [the July version](https://github.com/rowboatlabs/rowboat/blob/63a99e5fe4bf6349c6411f918be4b8836a72d802/README.md). It kept what it learned as Markdown files on your own computer, so you could read them and keep them when you changed the model.

## Automating a workflow

### Code reuse with [Ponytail](https://github.com/DietrichGebert/ponytail)

Ponytail is a **skill**, a set of instructions for a coding agent, that makes the agent write less code. Its motto is **“The best code is the code you never wrote.”**

Ask for a date picker, and an agent may give you a new library or a whole calendar to maintain. With Ponytail, it first checks whether your project or the browser can already do the job. Every browser has a date field, so it uses that. In the project's [June test](https://github.com/DietrichGebert/ponytail/blob/16f29800fd2681bdf24f3eb4ccffe38be3baec6b/benchmarks/results/2026-06-18-agentic.md), the agent added about half as many lines as it did without Ponytail.

Two commands in Claude Code add it, and then you work as usual. The first is `/plugin marketplace add DietrichGebert/ponytail`, and the second is `/plugin install ponytail@ponytail`.

### YAML workflows in [Archon](https://github.com/coleam00/Archon)

Archon runs coding agents through a workflow that you write. You decide the order, such as plan, change the code, run the tests, review and open a pull request. The agent does the thinking inside each step, but it can't skip one.

An instruction file such as `AGENTS.md` can only ask. The same agent can remember the tests on Monday and forget them on Tuesday, so you have to watch every run.

To try Archon, run `brew install coleam00/archon/archon`, then `archon setup`. The steps go in your project's `.archon/workflows/` folder, in a plain text format called YAML, and `archon workflow run` starts them. A run has the same permissions as your own user account, so the project says not to put Archon on a server that's open to the internet.

### Scheduled runs with [loop-engineering](https://github.com/cobusgreyling/loop-engineering)

loop-engineering is a collection of patterns and small tools for running a coding agent again and again. It's for jobs that come back every day, such as reading new issues. A plain timer could start the agent too, but then it would report the same issue every morning. Here, the agent saves what it has already seen.

```mermaid
flowchart TD
    A["Read yesterday's notes"] --> B["Look at issues, tests<br/>and dependencies"]
    B --> C["Report what's new"]
    C --> D["Save today's notes"]
    D -->|"Next day"| A
```

In your project, `npx @cobusgreyling/loop init . --pattern daily-triage --tool claude` adds the files for this loop. To repeat it every day, the project suggests `/loop 1d` in Claude Code or a scheduled GitHub Action. It also says to let the agent only write reports in the first week, before it changes any code.

## Reviewing code changes

### Function-level diffs with [sem](https://github.com/ataraxy-labs/sem)

sem works on top of Git and shows which functions and classes changed, instead of which lines. Suppose you move a function to the bottom of a file and also change one `<` to `<=`. The second change is the one that matters, and it's hard to find in a long list of lines.

```mermaid
flowchart TD
    A["You move a function<br/>and change one sign"] --> B["Git: 40 lines removed<br/>and 40 lines added"]
    A --> C["sem: one function<br/>changed"]
```

The numbers are made up, but that's the difference. On a Mac, run `brew install sem-cli`. Other systems have their own installers. Then type `sem diff` in any Git project. `sem impact` also shows which other code depends on the function, and Git can't tell you that.

sem shows where to look, but a person still has to decide whether the change is right.

## Shared records and memory

### Graph branches in [Omnigraph](https://github.com/ModernRelay/omnigraph)

Omnigraph is a database for facts that several agents share, such as customers and who looks after them. It stores them as a graph, so you can follow the links between them. When many agents write to one database, a wrong fact from one of them reaches all the others. So Omnigraph gives each agent a branch, as Git does for code.

```mermaid
flowchart TD
    A["Shared facts"] --> B["An agent's own branch"]
    B --> C["The agent adds facts"]
    C --> D{"A person<br/>checks them"}
    D -->|"Right"| E["Merge into the<br/>shared facts"]
    D -->|"Wrong"| F["The shared facts<br/>stay the same"]
```

The [project page](https://github.com/ModernRelay/omnigraph#install) has a prompt to paste into your coding agent. It installs Omnigraph and builds a small first graph with you. After that, `omnigraph branch create --from main agent/ingest-42` starts a branch, and `omnigraph branch merge` makes its facts official.

### Facts that change in [Synap](https://www.maximem.ai/)

Synap, from Maximem, is a memory service for AI agents. You can sign up for the online version. Or run [Synap Core](https://github.com/maximem-ai/maximem_synap_core), the open-source one, on your own computer with Docker, a program that runs apps in containers. Its page has a setup prompt that you can paste into your coding agent.

Many memory tools only store pieces of text and search them. So when an account moves from Lin to Mai, a search may bring back both names, and the agent can't tell which one is right today. Synap turns each conversation into facts and replaces what's no longer true.

```mermaid
flowchart TD
    A["June chat: Lin looks<br/>after the account"] --> B["Synap saves Lin"]
    B --> C["July chat: Mai<br/>takes over"]
    C --> D["Synap replaces<br/>Lin with Mai"]
    D --> E["Who looks after it?<br/>Mai"]
```

## Learning from past runs

### Replays in [Kitaru](https://github.com/zenml-io/kitaru)

Kitaru, from the team behind ZenML, records what an agent does so you can run it again. Say your agent gave a bad answer, and you changed the prompt. Did that fix it, or did it break something else? Kitaru runs the old cases again with the new prompt.

```mermaid
flowchart TD
    A["Pick old runs:<br/>the failed ones and<br/>a few good ones"] --> B["Change the prompt"]
    B --> C["Run the agent again"]
    C --> D["Its tools answer<br/>from the recording"]
    D --> E["Compare the old and<br/>new answers"]
```

Since the tools answer from the recording, no customer is charged or emailed twice.

In your agent's project, run `curl -fsSL https://kitaru.ai/install | bash`. You can bring in the runs you already record with a tool such as Langfuse, or record new ones. Many of those tools show one run at a time, while Kitaru can also look for patterns across all of them.

### Reusable instructions in [Evolver](https://github.com/EvoMap/evolver)

Evolver reads an agent's logs, looks for failures and successful fixes, and turns them into short instructions for later runs. Without that, an agent can make the same mistake every week, because nobody turns the old logs into a rule.

Each instruction is called a **Gene**, and it's very short. In the team's [own study](https://arxiv.org/abs/2604.15097), Genes helped more on average than longer documents. But a rule that fits only yesterday's bug can make tomorrow's answer worse, so try each one on a new problem.

The older version 1 is the easiest to try. Run `npm install -g @evomap/evolver@^1.94.0`, then type `evolver` in a Git project. Put your agent's logs in the project's `memory` folder first. Evolver reads them and prints an instruction for you to paste into your agent. Version 2 connects to the agent directly, but it needs more setup.

Check the license too. The team plans to make later versions source-available, so you can read the code but there are limits on using it.

## Running a model locally

### Very large models in [Colibri](https://github.com/JustVugg/colibri)

Colibri runs very large AI models on an ordinary computer. The biggest open models don't fit in a normal computer's memory, so you'd normally use an online service, and your text would leave your computer.

Some models, called **mixture-of-experts**, use only a few of their parts for each word. Colibri keeps those parts in memory and reads others from the disk when the model asks for them. I explain these models in [*What Comes After the Transformer?*](/chlog/blog/what_comes_after_transformer/).

```mermaid
flowchart TD
    A["Disk: the whole model"] -->|"Only the parts it needs"| B["Memory: a few parts"]
    B --> C["The next word"]
    C -->|"May need other parts"| A
```

The price is speed. In [July](https://github.com/JustVugg/colibri/blob/570deac8554fa90be372c1846bb6368c53328686/README.md), a laptop with 25 GB of memory needed 10 to 20 seconds for each word or piece of a word with GLM-5.2, a very large model. That's fine for a job that runs overnight, but too slow for a chat. Smaller models answer faster.

The desktop app on the project page is the easy way to start. In a terminal, `colibri launch` tells you whether your computer has enough memory to run a model this way.

## A job application workflow

### Drafting and review in [ai-job-search](https://github.com/MadsLorentzen/ai-job-search)

ai-job-search turns Claude Code, a coding agent, into a helper for job applications. One agent writes a CV and a letter that fit the job, and a second one reviews them in a fresh conversation. The author built it for a real job search, sent 69 applications with it, got 20 first interviews and found a job.

It runs inside your own copy of the project. Make that copy private, as the project page explains. A fork on GitHub is always public, and this copy will hold your personal data. Then open Claude Code there and use `/setup` once to build your profile. For each job, type `/apply` with the link to the ad.

Both agents can repeat something that isn't true. Check that “mentored one intern” hasn't become “led a team”.

## Testing across systems

### Cross-device tests with [OpenTest](https://github.com/mcdcorp/opentest)

OpenTest, from McDonald's, tested websites, mobile apps and APIs together. The team no longer maintains it, and the code was archived in August 2026, so I wouldn't install it now.

The idea is still worth copying. One test placed an order on the website and checked that the same order appeared in the phone app. Two separate tests could both pass while looking at different orders.

### AWS emulation with [Floci](https://github.com/floci-io/floci)

Floci imitates AWS, Amazon's cloud, on your own computer. You can test your code there without an account, without a bill and without changing real data.

```bash
brew install floci-io/floci/floci
floci start
eval $(floci env)
```

After the last line, your usual AWS tools talk to Floci instead of the cloud. It needs Docker, a program that runs apps in containers.

Many people used LocalStack for this. According to Floci, LocalStack now asks for an account. Floci doesn't, and it says that it also starts faster and uses less memory. An imitation can behave differently, so keep a few tests on the real AWS.

## Repeating a good run

In July I kept asking one question. When an agent does a job well, how do I find out why? Maybe the model made a good decision. Maybe somebody left the right file open.

My answer is to **save the evidence, then repeat the check**. This week I'd take one job that went well and save the input, the tool results and one test that shows the answer is right. Then I'd run the job again a few times. If a run fails, I'd look for the first step that's different.
