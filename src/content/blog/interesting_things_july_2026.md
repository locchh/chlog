---
title: "Interesting Things in July 2026"
description: "Fourteen projects for running AI agents: small agents to learn from, repeatable workflows, shared memory, replay, local models and testing."
pubDate: "2026-07-19"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "claude-code", "tooling", "memory", "version-control", "inference", "observability", "2026"]
---

These are the fourteen projects from my July notes. Most of them help you run AI agents, programs that use a model to do a job in several steps. A few are ordinary developer tools.

The projects are separate, so skip to the ones you need. They cover [agents and notes](#agents-and-notes), [workflows](#automating-a-workflow), [code review](#reviewing-code-changes), [shared memory](#shared-records-and-memory), [past runs](#learning-from-past-runs), [local models](#running-a-model-locally), [job applications](#a-job-application-workflow) and [testing](#testing-across-systems). I updated this post in December 2026, and it says where a project has changed.

## Agents and notes

### The tool loop in [Tau](https://github.com/huggingface/tau)

Tau, from Hugging Face, is a small coding agent for the terminal. It can read files, edit code and run commands. It's also a teaching project, so the code is meant to be read. One part talks to the model, one part runs the agent step by step, and one part provides the files, commands and screen.

I'd ask Tau which command runs the tests in a small project. Then I'd open the saved session and check whether it really read the file that says so.

### Local Markdown notes in [Rowboat](https://github.com/rowboatlabs/rowboat)

In July, Rowboat was a desktop assistant with a memory of your work. [That version](https://github.com/rowboatlabs/rowboat/blob/63a99e5fe4bf6349c6411f918be4b8836a72d802/README.md) turned your email, meetings and Slack messages into linked notes. The notes were Markdown files on your own computer, so you could read them and keep them when you changed the model.

Rowboat has changed a lot since then. It's now a group chat where people and AI agents work together. I'd still reuse the July idea and keep what an agent learns in files I can open.

## Automating a workflow

### Code reuse with [Ponytail](https://github.com/DietrichGebert/ponytail)

Ponytail is a skill, a set of instructions for a coding agent, that makes the agent write less code. The agent first checks whether your project or the browser can already do the job. Its motto is **“The best code is the code you never wrote.”**

For a date picker, an agent may install a library or build a whole calendar. With Ponytail, it uses the date field that every browser already has. In the project's [June test](https://github.com/DietrichGebert/ponytail/blob/16f29800fd2681bdf24f3eb4ccffe38be3baec6b/benchmarks/results/2026-06-18-agentic.md), the agent added about half as many lines as it did without Ponytail. I'd still check that the shorter code handles wrong input.

### YAML workflows in [Archon](https://github.com/coleam00/Archon)

Archon runs coding agents through a workflow that you write in YAML, a plain text format. You fix the order, such as plan, change the code, run the tests, review and open a pull request. The agent does the thinking inside each step, but it can't skip one. That helps when one run remembers the tests and the next one forgets them.

I'd make a test fail on purpose and check that the workflow stops before the pull request. Each run gets its own copy of the code. Two runs can still disturb each other if they share a test database.

### Scheduled runs with [loop-engineering](https://github.com/cobusgreyling/loop-engineering)

loop-engineering is a collection of patterns and small tools for running a coding agent on a schedule. For example, the agent can look at new issues every day or watch a pull request. The guide says to let it only write reports in the first week.

The agent has to save what it has already seen. Without that, it reports the same issue every morning. I'd run it twice on the same issues, and the second report should be empty.

## Reviewing code changes

### Function-level diffs with [sem](https://github.com/ataraxy-labs/sem)

sem works on top of Git and shows which functions and classes changed, instead of which lines. Suppose you move a function to the bottom of a file and also change one `<` to `<=`. Git may show a large deletion and a large addition. sem points you to the one function that changed.

It can also list the code and tests that depend on that function. I'd compare `git diff` and `sem diff` on my last few changes. sem shows where to look, but a person still has to decide whether the change is right.

## Shared records and memory

### Graph branches in [Omnigraph](https://github.com/ModernRelay/omnigraph)

Omnigraph is a database for facts that several agents share, such as customers and who looks after them. It stores the facts as a graph, so you can follow the links between them. An agent can propose changes on a branch, like in Git, and a person can review them before they're merged.

I'd test it with one rule, such as “a customer has one owner”. Change the owner in two branches and merge both. Does Omnigraph report a conflict, or does the customer now have two owners?

### Historical queries in [Synap](https://www.maximem.ai/)

Synap, from Maximem, is a memory service for AI agents. It turns conversations into facts and events, works out who they're about and can answer questions about time. The main version runs on Maximem's servers. Since July there's also [Synap Core](https://github.com/maximem-ai/maximem_synap_core), an open-source version you can run yourself.

I'd test it with dates. Tell it that Lin took over an account in June and Mai took over in July. Then ask who had the account in July, in June and in May. For May, it should say that it doesn't know.

## Learning from past runs

### Replays in [Kitaru](https://github.com/zenml-io/kitaru)

Kitaru, from the team behind ZenML, records what an agent does so you can run it again. You can change one thing, such as the prompt, and compare the new run with the old one. During the replay, the tools answer from the recording, so no customer is charged or emailed twice. It can now also look for patterns across many recorded runs.

I'd start with one wrong answer from an agent that searches your notes, and check what it had found before it answered. If the right note was missing, fix the search. If it was there, fix the prompt.

### Reusable instructions in [Evolver](https://github.com/EvoMap/evolver)

Evolver reads an agent's logs, looks for failures and successful fixes, and suggests short instructions for later runs. It calls each one a **Gene**. In the team's [own study](https://arxiv.org/abs/2604.15097), these short instructions helped more on average than longer documents.

I'd test each new instruction on a problem that wasn't in the logs, because a rule that fits only yesterday's bug can make tomorrow's answer worse. Check the license too. The first version is open source, but it gets no new features. The team plans to make later versions source-available, so you can read the code but there are limits on using it.

## Running a model locally

### Expert caching in [Colibri](https://github.com/JustVugg/colibri)

Colibri runs very large AI models on an ordinary computer. It works with **mixture-of-experts** models, which use only a few of their parts for each word. I explain them in [*What Comes After the Transformer?*](/chlog/blog/what_comes_after_transformer/). Colibri keeps the parts it needs in memory and reads the rest from disk.

The price is speed. In [July](https://github.com/JustVugg/colibri/blob/570deac8554fa90be372c1846bb6368c53328686/README.md), a laptop with 25 GB of memory needed 10 to 20 seconds for each token, a short word or a piece of one. That was with GLM-5.2, a very large model, and nothing loaded in memory yet. I'd leave a job running overnight before I'd try to chat.

## A job application workflow

### Drafting and review in [ai-job-search](https://github.com/MadsLorentzen/ai-job-search)

ai-job-search turns Claude Code into a helper for job applications. It compares a job ad with your profile, writes a CV and a cover letter for it, and prepares you for the interview. The author sent 69 applications with it, got 20 first interviews and found a job. That's one person's search, so your result may be different.

One agent writes the draft, and a second one reviews it in a fresh conversation. Both can still repeat something that isn't true. I'd test it with a job that needs team leadership and a profile that says “mentored one intern”. Then I'd check what the CV claims.

## Testing across systems

### Cross-device tests with [OpenTest](https://github.com/mcdcorp/opentest)

OpenTest, from McDonald's, tests websites, mobile apps and APIs together. One test can place an order on the website and check that the same order appears in the phone app. Two separate tests could both pass while looking at different orders.

The team no longer maintains it, and the code was archived in August 2026. I'd copy the idea and choose a maintained tool for new tests.

### AWS emulation with [Floci](https://github.com/floci-io/floci)

Floci imitates AWS services on your own computer, so you can test without a cloud account. You keep your usual AWS tools and only change the address they connect to. It's free, and it can replace LocalStack, a similar tool.

I'd start with an empty copy for each test run, so old data can't hide a bug. I'd also keep a few tests on the real AWS, because an imitation can behave differently.

## Repeating a good run

In July I kept asking one question. When an agent does a job well, how do I find out why? Maybe the model made a good decision. Maybe somebody left the right file open.

My answer is to **save the evidence, then repeat the check**. This week I'd take one job that went well and save the input, the tool results and one check. Then I'd run the job again a few times. If a run fails, I'd look for the first step that's different.
