---
title: "Interesting Things in July 2026"
description: "Fourteen projects, mostly for running AI agents: small agents to learn from, repeatable workflows, shared memory, replay, local models and testing."
pubDate: "2026-07-19"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "version-control", "inference", "observability", "2026"]
---

These are the fourteen projects from my July notes. Most of them help you run AI agents, programs that use a model to do a job in several steps. A few are ordinary developer tools.

The projects are separate, so skip to the ones you need. They cover [agents and notes](#agents-and-notes), [workflows](#automating-a-workflow), [code review](#reviewing-code-changes), [shared memory](#shared-records-and-memory), [past runs](#learning-from-past-runs), [local models](#running-a-model-locally), [job applications](#a-job-application-workflow) and [testing](#testing-across-systems). For most of them, I say why you'd need it, how to start and what makes it special. I updated this post in December 2026, and two of the projects have changed a lot or stopped since July.

## Agents and notes

### How a coding agent works in [Tau](https://github.com/huggingface/tau)

Tau, from Hugging Face, is a small coding agent for the terminal. It can read files, edit code and run commands.

- **Why you need it:** you use a coding agent every day, but you don't know what happens inside it.
- **How to use it:** run `uv tool install tau`, go to one of your projects and type `tau`. Use `/login` to connect a model, then ask Tau to “explain what this project does”. After that, open Tau's own code and start with `tau_agent`, the part that runs the agent step by step.
- **What's special:** it's a working tool and a lesson at the same time. The code is short and meant to be read, while most coding agents are too big for that.

### A group chat for agents in [Rowboat](https://github.com/rowboatlabs/rowboat)

Rowboat is now a group chat where people and AI agents work together. In July it was a desktop assistant that remembered your work.

- **Why you need it:** you use several agents and copy results from one to another by hand.
- **How to use it:** download the app and start an agent, or connect one you already use, such as Claude Code. Then add your agents to a group chat and give them a shared goal.
- **What's special:** the agents can mention each other and hand over work. You see every step and can stop them.

I still like one idea from [the July version](https://github.com/rowboatlabs/rowboat/blob/63a99e5fe4bf6349c6411f918be4b8836a72d802/README.md). It kept what it learned as Markdown files on your own computer, so you could read them and keep them when you changed the model.

## Automating a workflow

### Code reuse with [Ponytail](https://github.com/DietrichGebert/ponytail)

Ponytail is a **skill**, a set of instructions for a coding agent, that makes the agent write less code.

- **Why you need it:** agents often write too much. Ask for a date picker, and you may get a new library or a whole calendar to maintain.
- **How to use it:** in Claude Code, run `/plugin marketplace add DietrichGebert/ponytail` and then `/plugin install ponytail@ponytail`. After that, work as usual.
- **What's special:** the agent first checks whether your project or the browser can already do the job. For the date picker, it uses the date field that every browser has. In the project's [June test](https://github.com/DietrichGebert/ponytail/blob/16f29800fd2681bdf24f3eb4ccffe38be3baec6b/benchmarks/results/2026-06-18-agentic.md), the agent added about half as many lines as it did without Ponytail.

Its motto is **“The best code is the code you never wrote.”**

### YAML workflows in [Archon](https://github.com/coleam00/Archon)

Archon runs coding agents through a workflow that you write.

- **Why you need it:** the same agent can remember to run the tests on Monday and forget on Tuesday, so you have to watch every run.
- **How to use it:** run `brew install coleam00/archon/archon`, then `archon setup`. In your project's `.archon/workflows/` folder, write the steps in YAML, a plain text format. For example: plan, change the code, run the tests, review and open a pull request. `archon workflow run` starts it.
- **What's special:** the order is fixed. The agent does the thinking inside each step, but it can't skip one. An instruction file such as `AGENTS.md` can only ask.

A run has the same permissions as your own user account, so the project says not to put Archon on a server that's open to the internet.

### Scheduled runs with [loop-engineering](https://github.com/cobusgreyling/loop-engineering)

loop-engineering is a collection of patterns and small tools for running a coding agent again and again.

- **Why you need it:** some jobs come back every day, such as reading new issues. Starting the agent by hand each time is easy to forget.
- **How to use it:** in your project, run `npx @cobusgreyling/loop init . --pattern daily-triage --tool claude`. This adds the files for a daily look at your issues, tests and dependencies. To repeat it every day, the project suggests `/loop 1d` in Claude Code or a scheduled GitHub Action.
- **What's special:** it's more than a timer. The agent saves what it has already seen, so it doesn't report the same issue every morning. The project also says to let it only write reports in the first week, before it changes any code.

## Reviewing code changes

### Function-level diffs with [sem](https://github.com/ataraxy-labs/sem)

sem works on top of Git and shows which functions and classes changed, instead of which lines.

- **Why you need it:** small changes hide in big diffs. Suppose you move a function to the bottom of a file and also change one `<` to `<=`. Git may show a large deletion and a large addition.
- **How to use it:** on a Mac, run `brew install sem-cli`. Other systems have their own installers. Then type `sem diff` in any Git project.
- **What's special:** it points you to the one function that changed. `sem impact` also shows which other code depends on it, and Git can't tell you that.

sem shows where to look, but a person still has to decide whether the change is right.

## Shared records and memory

### Graph branches in [Omnigraph](https://github.com/ModernRelay/omnigraph)

Omnigraph is a database for facts that several agents share, such as customers and who looks after them.

- **Why you need it:** when many agents write to one database, a wrong fact from one agent reaches all the others.
- **How to use it:** the [project page](https://github.com/ModernRelay/omnigraph#install) has a prompt to paste into your coding agent. It installs Omnigraph and builds a small first graph with you. Then give each agent its own branch with `omnigraph branch create --from main agent/ingest-42`. A person looks at the changes, and `omnigraph branch merge` makes them official.
- **What's special:** Git has branches for code, and Omnigraph has them for facts. An agent can only propose a change until somebody accepts it. The facts are stored as a graph, so you can also follow the links between them.

### Facts that change in [Synap](https://www.maximem.ai/)

Synap, from Maximem, is a memory service for AI agents.

- **Why you need it:** facts change. Lin looked after an account in June, and Mai took over in July. A simple memory may return both names, and the agent can't tell which one is right today.
- **How to use it:** sign up for the online service. Or run [Synap Core](https://github.com/maximem-ai/maximem_synap_core), the open-source version, on your own computer with Docker. Its page has a setup prompt that you can paste into your coding agent.
- **What's special:** many memory tools only store pieces of text and search them. Synap turns a conversation into facts and events, works out who they're about and replaces what's no longer true.

## Learning from past runs

### Replays in [Kitaru](https://github.com/zenml-io/kitaru)

Kitaru, from the team behind ZenML, records what an agent does so you can run it again.

- **Why you need it:** your agent gave a bad answer, so you changed the prompt. Did that fix it, or did it break something else?
- **How to use it:** in your agent's project, run `curl -fsSL https://kitaru.ai/install | bash`. Bring in the runs you already record with a tool such as Langfuse, or record new ones. Then replay the failed runs, and a few good ones, with the new prompt and compare.
- **What's special:** during a replay, the tools answer from the recording, so no customer is charged or emailed twice. Kitaru can also look for patterns across many runs, while many tools that record runs show one at a time.

### Reusable instructions in [Evolver](https://github.com/EvoMap/evolver)

Evolver reads an agent's logs, looks for failures and successful fixes, and turns them into short instructions for later runs.

- **Why you need it:** an agent can make the same mistake every week, because nobody turns the old logs into a rule.
- **How to use it:** the older version 1 is the easiest to try. Run `npm install -g @evomap/evolver@^1.94.0`, then type `evolver` in a Git project. It reads the logs in the project's `memory` folder, which it creates if you don't have one, and prints an instruction for you to paste into your agent. Version 2 connects to the agent directly, but it needs more setup.
- **What's special:** the instructions are very short. Evolver calls each one a **Gene**. In the team's [own study](https://arxiv.org/abs/2604.15097), they helped more on average than longer documents.

A rule that fits only yesterday's bug can make tomorrow's answer worse, so try each one on a new problem.

Check the license too. The team plans to make later versions source-available, so you can read the code but there are limits on using it.

## Running a model locally

### Very large models in [Colibri](https://github.com/JustVugg/colibri)

Colibri runs very large AI models on an ordinary computer.

- **Why you need it:** the biggest open models don't fit in a normal computer's memory, and with an online service your text leaves your computer.
- **How to use it:** download the desktop app and choose a model. If you prefer a terminal, `colibri launch` tells you whether your computer has enough memory for it.
- **What's special:** it keeps only the parts of the model it needs in memory and reads the rest from disk. This works with **mixture-of-experts** models, which use a few of their parts for each word. I explain them in [*What Comes After the Transformer?*](/chlog/blog/what_comes_after_transformer/).

The price is speed. In [July](https://github.com/JustVugg/colibri/blob/570deac8554fa90be372c1846bb6368c53328686/README.md), a laptop with 25 GB of memory needed 10 to 20 seconds for each word or piece of a word with GLM-5.2, a very large model. That's fine for a job that runs overnight, but too slow for a chat. Smaller models answer faster.

## A job application workflow

### Drafting and review in [ai-job-search](https://github.com/MadsLorentzen/ai-job-search)

ai-job-search turns Claude Code, a coding agent, into a helper for job applications.

- **Why you need it:** a good application needs a CV and a letter that fit the job. Writing them again for every job takes hours.
- **How to use it:** make a private copy of the project, as its page explains, and open Claude Code in it. Don't fork it on GitHub, because a fork is always public and this copy holds your personal data. Run `/setup` to build your profile, then `/apply` with the link to a job ad.
- **What's special:** one agent writes the draft, and a second one reviews it in a fresh conversation. The author built it for a real job search, sent 69 applications with it, got 20 first interviews and found a job.

Both agents can repeat something that isn't true. Check that “mentored one intern” hasn't become “led a team”.

## Testing across systems

### Cross-device tests with [OpenTest](https://github.com/mcdcorp/opentest)

OpenTest, from McDonald's, tested websites, mobile apps and APIs together. The team no longer maintains it, and the code was archived in August 2026, so I wouldn't install it now.

The idea is still worth copying. One test placed an order on the website and checked that the same order appeared in the phone app. Two separate tests could both pass while looking at different orders.

### AWS emulation with [Floci](https://github.com/floci-io/floci)

Floci imitates AWS services on your own computer.

- **Why you need it:** testing on the real AWS, Amazon's cloud, needs an account, can cost money and can change real data.
- **How to use it:** run `brew install floci-io/floci/floci`, then `floci start` and `eval $(floci env)`. It needs Docker, a program that runs apps in containers. After that, your usual AWS tools talk to Floci instead of the cloud.
- **What's special:** it's free and needs no account. According to Floci, LocalStack, the tool many people used for this, now asks for one. Floci also says that it starts faster and uses less memory than LocalStack.

An imitation can behave differently, so keep a few tests on the real AWS.

## Repeating a good run

In July I kept asking one question. When an agent does a job well, how do I find out why? Maybe the model made a good decision. Maybe somebody left the right file open.

My answer is to **save the evidence, then repeat the check**. This week I'd take one job that went well and save the input, the tool results and one test that shows the answer is right. Then I'd run the job again a few times. If a run fails, I'd look for the first step that's different.
