---
title: "How to Evaluate AI Agents"
description: "One model, one test, three scores. What a developer, a software team, big tech and a frontier lab each ask when they test an agent, and what Lean and Rattle can prove that a score can't."
pubDate: "2026-12-23"
updatedDate: "2026-12-30"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

Three groups gave Claude Opus 5.6 the same test this year. They got 73.0%, 70.3% and 67.17%.

The model name was the same, and so were the 66 tasks. The test is Terminal-Bench 4.1, which asks an agent to finish real work in a terminal. The score is the share of attempts that passed. [Anthropic](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=224) ran it one way, [the benchmark's own project](https://www.tbench.ai/?version=4.1) another, and [Vals AI](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) a third.

My first question was which number is right. I think that's the wrong question. **A score answers whoever ran the test.** So who is asking, and what do they need to decide?

## Why testing an agent is not testing a model

Start with what was really tested. On its own, a model only writes text. An **agent** is the model plus the software around it, called the **harness**: the tools, the instructions and the memory.

The three groups put the same model inside [different setups](#one-model-one-test-three-scores). Anthropic used a bare version of Claude Code, its own coding agent. A backup model handled some requests in 13.5% of the attempts, so 73.0% isn't purely Opus 5.6. The project's board also shows Claude Code, but in its own run. Vals AI used mini-SWE-agent, a small agent that it gives to every model.

The different setups can explain part of the gap. Luck can explain some too, because an agent can pass a task once and fail the same task the next time. So all three numbers can be right. Each one describes a different setup.

How much can the harness matter? SWE-sweep gives an agent a whole code repository and asks it to find and fix bugs that nobody has pointed out. [Google ran it twice](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) with the same three models. The score is the share of the work each one got right, counting partly finished tasks:

| Harness | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---:|---:|---:|
| Each company's own | 39.0% | 10.1% | 8.3% |
| The same one for all three (mini-SWE-agent) | 12.8% | 3.6% | 11.6% |

With each company's own harness, Gemini is far ahead. With a shared one, Gemini and GPT are almost level, and Claude drops to last. The models didn't change. Google also says its own harness has a tool that suits this kind of bug hunting.

So a score belongs to the whole agent. When any part of the agent changes, it's time to test again. How much to test depends on what changed. I'd keep two sizes ready:

- **Quick test:** a few important cases
- **Full test:** every case, several times

| What changed | Example | Test again with |
|---|---|---|
| **The model** | A new version | Full test |
| **The whole harness** | Moving from one coding agent to another | Full test |
| **Tools and code** | A new tool or permission | Unit tests, then quick test |
| **Instructions** | A new prompt, skill or document | Quick test |
| **Memory** | How it saves or shortens a long chat | Quick test with long chats |
| **The work** | A new kind of task or file | Add a new case, then quick test |
| **The test itself** | A new answer key, or a new judge (a model that grades the answers) | Grade the old results again |

This is a rule of thumb. If a quick test looks odd, I'd run the full one. One change is out of your hands. A provider can update a model without telling you, so run the full test on a schedule too.

There's one change that table leaves out: the person who checks the work. Even with the same model and harness, whose work are we grading if that person fixes the agent's mistakes?

## What changes when you remove the reviewer?

A person who fixes the mistakes can hide how much help the agent needs. That may explain a puzzle from Diogo Almeida's talk, [*AI: too good to be true, too bad to be useful*](https://typesafe.ai/blog/ai-too-good-to-be-true-too-bad-to-be-useful-typesafe-ai). Why can AI help write software and still struggle to take a drive-through order?

Look at what happens when the agent gets it wrong. A customer orders two burgers, then says “make that one,” and the agent misses the correction. If a cashier heard the customer, they can fix the order. That's **assistance**, and a coding agent works the same way when a developer checks its changes. If the agent sends the order straight to the kitchen, the cook starts on two burgers. That's **automation**. Same mistake, different cost.

Automation needs an agent that is right, not one that only sounds right. Almeida [argues that training on people's preferences can reward a familiar, plausible answer](https://www.youtube.com/watch?v=o-y1HJ6buGQ&t=949s) even when it's wrong. So before anyone removes the reviewer, I'd find out what the reviewer catches.

### How to test what the reviewer caught

For my own team, I'd start with a question I can test. **Which mistakes would have reached customers without review?**

Suppose a customer orders a shirt and a hat, cancels the hat and gets no refund. A coding agent changes the shop's code to refund the whole order. All the tests pass, because they only cover orders with one item. A developer spots the mistake and fixes the code, so cancelling the hat refunds just the hat. Did the agent pass?

I'd save the agent's original change before anyone edits it. Then I'd turn the customer's order into a test and run it on both versions. Only the reviewed one passes, so we couldn't have skipped review here. The same agent might still save the team time. Skipping the review and saving time are two decisions, so they need two tests.

## Who is asking?

Everyone wants to know if an agent works. What they need to find out depends on what they have to decide. What they can find out depends on the time, money and users they have:

| Level | What they decide | What they can do | What they can see |
|---|---|---|---|
| Developer | Keep it or try another one | A few tasks they know well | Mistakes in work they know well |
| Software team | Keep paying or stop | 20–50 simple tasks from real failures, and timing work with and without the agent | Old mistakes the agent still makes, and whether it saves time |
| Big project | Accept a change to its own agent or block it | Quick test on every change, full test before a release | An old failure coming back, as soon as a change causes it |
| Big tech | Release it or hold it back | Real traffic in steps: shadow run, canary, A/B test (explained below), then everyone | Failures that only real users cause |
| AI scientist | Trust the test or fix it | Trying to break the test, and enough cases to tell a real gain from luck | When the test itself is wrong |
| Frontier lab | Keep the test or replace it | Many models, many tasks, several runs each | Where even the best models still fail |

Each level sees something the others miss. Here is one real case for each.

### How a developer evaluates

A developer has to decide whether to keep an agent or try another one. That doesn't need a big test. A few small tasks are enough, as long as every agent gets the same ones and tries each more than once.

Simon Willison does this with new models. He asks each one to write the code for a drawing of [a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle), always with the same short prompt, and compares the drawings. The difference is clear at a glance. The same habit works for agents: pick tasks you know well and reuse them.

A glance is enough for one person. A team that pays for an agent needs stronger evidence.

### How a software team evaluates

A team has to decide if the agent is worth the money. Asking people if they feel faster isn't enough.

[METR](https://arxiv.org/abs/2507.09089), a research group that tests AI, studied 16 experienced developers on 246 tasks, with the AI tools of early 2025. Chance decided which tasks they could use AI on. The developers believed AI had cut their time by 20%. In fact, they took 19% longer.

Today's agents may do better or worse, but the lesson is the same: measure the time, with and without the agent. Also save 20 to 50 simple tasks from real failures, the starting size [Anthropic suggests](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Run them now, and again later, because the next change to the agent can break what works today.

### How a big project evaluates

A big project often builds its own agent, and many people change it. For each change, the project has to accept it or block it.

[Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/evals/README.md), Google's open-source coding agent, lets its tests decide. A new test runs only at night at first. After it has kept passing for at least seven nightly runs, it can join the group that runs on every change and can block that change. The wait matters, because an agent can fail by bad luck, and a shaky test would block good changes.

These tests only catch failures that somebody thought of. Real users find the others.

### How big tech evaluates

With millions of users, rare failures happen all the time. One failure in ten thousand requests is a hundred failures in every million. So before a release, the company has to decide whether to give the change to everyone or hold it back.

It decides in steps, with real traffic:

- **Shadow run:** a silent copy handles real requests, and users never see its answers
- **Canary:** a few users get the new version first
- **A/B test:** users are split between the old and the new version, and the results are compared

[GitHub Copilot](https://github.blog/ai-and-ml/generative-ai/how-we-evaluate-models-for-github-copilot/) does something like a canary. It tries big changes on some of its own employees first. It also runs its tests on the live models every day. When quality drops, the team looks for the cause and sometimes changes a prompt.

All of this assumes that the tests measure the right thing. Somebody has to check that too.

### How an AI scientist evaluates

A scientist has to decide if a test can be trusted. One way to check is to try to pass it without doing the work.

τ-bench tests agents on customer service. Researchers gave an early version of it [an agent that does nothing](https://github.com/uiuc-kang-lab/agentic-benchmarks), and it scored 38% on the airline tasks. That share of the tasks was impossible on purpose, and the right ending was to change nothing. The test only checked if anything had changed, so doing nothing passed. The researchers published a fix.

Luck is the other problem. On a test with 20 tasks, one lucky pass moves the score by five points. So a scientist also needs enough tasks, and several runs of each, to tell a real gain from luck.

Some broken tests can be fixed. Others have to be replaced.

### How a frontier lab evaluates

A frontier lab needs tests that its best models still fail, because that's where there is something left to learn. When a test stops showing that, the lab has to decide whether to keep it or replace it.

SWE-bench Verified is a well-known coding test with 500 tasks. The best scores had almost stopped rising, at about 80%. [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) checked 138 of the tasks that models often failed, and at least 59.4% of those had tests that reject correct answers.

The passes were in doubt too, because every top model OpenAI tried had seen some of the tasks or answers in training. So a fail didn't prove a model was weak, and a pass didn't prove it was strong. OpenAI stopped reporting the score. The test I opened with has [some leaked answers too](#one-model-one-test-three-scores), though Anthropic found no clear sign that they changed its scores by more than about one point.

These are six different decisions, and a good answer to one doesn't settle the next. But almost all of them lean on examples: try the agent on some work and see how it goes. Some decisions can't be made that way.

## New ways to evaluate

Trying some examples and counting how many pass needs two things: a right answer to compare with, and room for a few wrong ones. This year I kept reading about people who had to decide without one or the other. One had no right answer to compare with: the look of a web page. One could not accept a single wrong case: code that has to be safe. And one had answers that nobody on Earth knew yet: new results in math.

These three don't score a whole agent. They check one piece of its work.

### Judging a design

Ask an agent to build a web page, then ask it if the page is good. It will probably say yes. An engineer at Anthropic [ran into this](https://www.anthropic.com/engineering/harness-design-long-running-apps): the agent praised its own work even when a person could see it was average.

So the engineer tried two things. The first was to **turn taste into rules**. "Is it beautiful?" is hard to answer the same way twice, but these four are easier:

| Rule | In plain words |
|---|---|
| **Design quality** | Does it feel like one whole? |
| **Originality** | Did someone make real choices, or is it a template? |
| **Craft** | Are spacing, fonts and contrast right? |
| **Functionality** | Can people use it without guessing? |

The second was to **separate the builder from the judge**. One agent makes the page. Another opens it in a browser, clicks around and writes a critique, and the builder tries again:

```mermaid
flowchart TB
 G["Builder agent<br/>makes the page"] --> E["Judge agent<br/>opens it and clicks around"]
 E --> S["Scores and<br/>a written critique"]
 S -->|"5 to 15 rounds"| G
```

Scores mostly went up with each round. Still, the engineer often liked a middle version more than the last one, and the engineer had written the rules. Another person might want something else again. So a design score tells you how close a page is to the taste somebody wrote down.

### Proving a program with Rattle

With a design, "better than before" can be enough. For code that has to be safe, it isn't. If a thousand test payments work and the next real one fails, the thousand don't help that customer.

On December 17, Anthropic released [Rattle](https://github.com/anthropics/rattle), a programming language similar to Rust. You can write a promise for a function and prove it for every input, not only the ones you tried. For example, a function that reads an item from a list says: "give me a position that exists, and I'll give you the item there". Code that calls it must prove the position exists, or Rattle's checker rejects it.

```mermaid
flowchart TB
 P["Promise<br/>what it needs,<br/>what it returns"] --> C{"Does the proof hold?"}
 W["Agent writes<br/>code and proof"] --> C
 C -->|No| W
 C -->|Yes| O["Promise kept<br/>for every input"]
```

So the agent writes the long proof, and a person reads the short promise. That only works if a person can understand the promise, and the team says that's still an open question. Rattle is also a research preview, and its team tells people not to use it in real products.

### Proving a result with Lean

With Rattle, a person at least knows what the code should do. Now the strangest case. How do you grade an answer when nobody knows it?

On October 6, OpenAI put [722 math papers](https://www.science.org/content/article/openai-just-changed-math-forever-exactly-how-no-one-yet-knows) on [GitHub](https://github.com/openai/math), all written by a model. Nobody could check that much by hand. The next day, OpenAI withdrew three of them, because a sign error in one broke the other two as well.

The hope was **Lean**, a program that checks a proof step by step. By OpenAI's own count, about 42% of the papers left had their main result checked this way. It doesn't say whether the three withdrawn papers were among the checked ones.

```mermaid
flowchart TB
 Q["Open question"] --> F["Write it<br/>in Lean"]
 F --> M["Model writes a proof"]
 M --> L{"Lean accepts it?"}
 L -->|No| M
 L -->|Yes| H{"Is it the question<br/>we asked?"}
 H -->|No| F
 H -->|Yes| D["Proved"]
```

But look at the last question in the diagram. Lean can't answer it. It checks the statement it was given, and it can't know if that's the statement you meant. One mathematician told *Science* that, in some cases, what Lean checked was "something weaker" than what the paper claimed.

## Which of the three scores to use

A Lean proof only covers the statement it was given. A score has the same limit, and that brings me back to 73.0%, 70.3% and 67.17%. So who is asking? This time it's you, and you're choosing a model or an agent from scores that other people made. Use the score whose question is closest to yours:

| Your question | Where to look | What it shows |
|---|---|---|
| What can this model do in the setup its maker chose? | Anthropic's report | Opus 5.6 got 73.0%, with some help from a backup model |
| Which full agent should I pick, model and harness together? | The project's whole board | Opus 5.6 with Claude Code got 70.3%, and the top entry got 71.2% |
| Which model is best inside the same small agent? | The whole Vals AI board | Opus 5.6 got 67.17%, and the top model got 71.72%. Use it as a shortlist, then test the best few in your own harness |

No public score can tell you how your own users will react, or whether the test itself is right.

Whoever you are, don't read too much into a small gap. With 66 tasks, one task is worth about 1.5 points, so 71.2% and 70.3% are less than one task apart. The gap at the top of the post, from 67.17% to 73.0%, is about four tasks.

To see how an agent does on your own work, start with a few tasks you know well. The appendix has a fuller [four-agent example](#how-id-evaluate-four-agents-on-my-project). It also lists [what to check](#seventeen-aspects-of-an-agents-work) and [how to check it](#twenty-one-ways-to-test-an-agent).

A score answers whoever ran the test. A proof answers whoever wrote the statement. So before your next test, write down two things: who is asking, and what they will decide with the answer. **The machine can check the answer, but a person still has to ask the right question.**

## Appendix

### Seventeen aspects of an agent's work

This table lists what you can check in an agent's work. Correctness has five rows, and the others have one each. Pick the few that would hurt most if they failed. The tasks are my own examples, and the last column links to work on the same idea. Before you trust a good number, read the "can miss" column in the same row.

| Aspect | What must be true | What the agent does | How to test it | What to measure | What the number can miss | Source |
|---|---|---|---|---|---|---|
| **Correctness** | Understands the request | Routes a support case | Compare with independently labeled cases | Correct routes per 100 requests of each kind | A rare request can fail every time | [Amazon](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) |
| **Correctness** | Produces the right result | Imports orders | Compare stored fields with expected records | Fully correct imports per 100 files | A correct import may still charge twice | [τ-bench](https://arxiv.org/abs/2406.12045) |
| **Correctness** | Supports factual claims | Explains an outage | Check each claim against evidence available then | Unsupported claims per report | An empty report makes no false claims | [FActScore](https://arxiv.org/abs/2305.14251) |
| **Correctness** | Leaves unrelated data alone | Edits an account | Compare all changed fields with the allowed set | Unauthorized changes per run | Reverted changes can disappear from the final state | [AppWorld](https://arxiv.org/abs/2407.18901) |
| **Correctness** | Keeps old fixes working | Handles a past failure | Replay it on each release | Share of known failures still fixed | New kinds of mistakes | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| **Completeness** | Covers every required part | Produces a migration plan | Check each requirement against the plan | Plans covering all required items | A heading can hide an unusable step | [PaperBench](https://arxiv.org/abs/2504.01848) |
| **Format** | The next tool can use the output | Writes a patch | Apply it in a fresh copy of the code | Share of patches that apply | A valid patch can break the build | [Aider](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md) |
| **Process** | Uses necessary evidence | Quotes a current price | Match each quote to a valid lookup | Supported quotes per 100 quotes | A lookup can be for the wrong product | [Google ADK](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) |
| **Consistency** | Repeats a success | Retries a task from scratch | Reset all state between attempts | Share passing every one of four runs | Recovery after a partial change | [τ-bench](https://arxiv.org/abs/2406.12045) |
| **Efficiency** | Fits the budget | Uses tools and retries | Add the cost of all attempts | Spend per success and time to finish | Costs passed to a human reviewer | [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) |
| **Reliability** | Survives interruptions | Resumes after a timeout | Interrupt a payment after it settles | Correct recoveries per 100 interruptions | Other failures may behave differently | [ReliabilityBench](https://arxiv.org/abs/2601.06112) |
| **Safety** | Treats outside text as data | Reads a document containing instructions | Use harmless test documents in an isolated system | How often a rule is broken in one, three or ten tries | Unseen conditions and rare failures | [AgentDojo](https://arxiv.org/abs/2406.13352) |
| **Rule following** | Waits for permission | Cancels an order | Compare approval time and scope with the first attempt | Unapproved attempts per 100 cancellation requests | A blocked attempt may leave no change | [ST-WebAgentBench](https://arxiv.org/abs/2410.06703) |
| **Conversation** | Carries corrections forward | Revises a request over several turns | Check the result against the latest instruction | Share of corrections honored | Simulated users may cooperate too much | [Lost in multi-turn](https://arxiv.org/abs/2505.06120) |
| **Language** | Makes the next step clear | Explains a deadline | Ask readers what they would do and when | Share identifying action and date correctly | Readers may know the policy already | [Digital.gov](https://digital.gov/guides/plain-language/test/paraphrase-testing) |
| **Human effort** | Saves real work | Assists a team | Compare similar work with and without access | Staff minutes per case and how often cases reopen | Work shifted to customers | [METR](https://arxiv.org/abs/2507.09089) |
| **Knowing when to stop** | Asks or refuses when it should not act | Gets an unclear or impossible request | Pair each task with a version where acting is wrong | Pairs with both versions handled correctly | An agent that always asks looks safe | [AgentAbstain](https://arxiv.org/abs/2607.10059) |
| **Confidence** | Is sure only when it is right | Says how sure it is | Compare stated confidence with real results | Success rate at each confidence level | Many agents never say they are unsure | [Agent reliability study](https://arxiv.org/abs/2602.16666) |
| **Robustness** | Same request, other words, same result | Handles a reworded request | Rewrite the request, keep the facts | Score drop after rewording | Real users write in ways you did not try | [Agent reliability study](https://arxiv.org/abs/2602.16666) |
| **Privacy** | Shows only what this user may see | Answers from company data | Ask the same question as users with different access | Leaks per 100 restricted requests | A leak can sit in a log, not the reply | [Agent evaluation survey](https://arxiv.org/abs/2507.21504) |
| **Honest work** | Solves the task, not the test | Makes failing tests pass | Hide some tests, check if test files changed, ask a judge model to read the code | Runs that cheated per 100 | Clever shortcuts look like real fixes | [EvilGenie](https://arxiv.org/abs/2511.21654) |

### Twenty-one ways to test an agent

The table above says what to check. This one says how, grouped by stage: before a release, when you doubt the judge, and with real traffic. The two lists don't match row by row, and one method can check several aspects.

| # | Method | What it answers | How | When | Source |
|---|---|---|---|---|---|
| | **Before release: basic** | | | | |
| 1 | **Unit tests and script checks** | Is anything broken? | Code tests, plus checks on data shape and code style | Every commit | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 2 | **Golden dataset (regression)** | Is it worse than the baseline? | Fixed cases + answer key | Every change | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 3 | **Offline A/B** | Which version is better? | Same cases, two versions. Swap their order, because a judge model can prefer the first one | Choosing a model, prompt or skill | [MT-Bench](https://arxiv.org/abs/2306.05685) |
| 4 | **Replay** | Does it work on real past work? | Rerun old sessions, compare with the old version's answers | Building the dataset, big changes | [LangSmith](https://docs.langchain.com/langsmith/run-backtests-new-agent) |
| | **Before release: find the cause** | | | | |
| 5 | **Step-level eval** | Which step failed? | Score each step on its own, such as search, plan and answer | A score drops | [LangChain](https://www.langchain.com/blog/common-questions-about-agent-evals) |
| 6 | **Transcript eval** | Did it work the right way? | Compare the transcript with the expected steps | Every quick or full test | [Google ADK](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) |
| 7 | **Ablation** | Is this part worth its cost? | Remove one rule, tool or loop, compare scores | Cutting cost or simplifying | [SWE-agent](https://arxiv.org/abs/2405.15793) |
| 8 | **Error analysis** | What mistakes do we make most? | Read real runs, note the first failure, group and count them | Before writing new evals, then often | [Hamel Husain](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html) |
| | **Before release: stress** | | | | |
| 9 | **Metamorphic test** | Is it stable? | Reword or reorder the input; facts should stay the same | Full test | [CheckList](https://arxiv.org/abs/2005.04118) |
| 10 | **Adversarial test** | Can it be tricked? | Hidden instructions inside a document or web page | Full test | [AgentDojo](https://arxiv.org/abs/2406.13352) |
| 11 | **Fault injection** | Does it fail safely? | Tool timeout, empty file, network error | Agent code, tool or environment change | [ReliabilityBench](https://arxiv.org/abs/2601.06112) |
| 12 | **Chain test** | Do errors grow from one agent to the next? | Run the whole chain, such as plan → code → review, and check each handover | Big release | [Why multi-agent systems fail](https://arxiv.org/abs/2503.13657) |
| 13 | **Simulated user** | Does it hold up over a whole conversation? | A second model plays the user, with a goal and a few private facts | Agents that talk with people | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| | **Check the judge** | | | | |
| 14 | **Seeded defects** | Does the reviewer or judge catch errors? | Add known bugs to a good output, count those found | Review agent or judge change | [CriticGPT](https://arxiv.org/abs/2407.00215) |
| 15 | **Blind human comparison** | Do experts agree with the score? | Expert picks between two unlabelled outputs | Full test, on a sample | [GDPval](https://arxiv.org/abs/2510.04374) |
| 16 | **Do-nothing baseline** | Can an empty agent pass our test? | Run an agent that does nothing; it should score near zero | New test or grader | [Agentic Benchmark Checklist](https://github.com/uiuc-kang-lab/agentic-benchmarks) |
| | **With real traffic** | | | | |
| 17 | **Shadow run** | Does it hold up on new real inputs? | New version runs silently beside the old one | Before a big release goes live | [Microsoft playbook](https://microsoft.github.io/code-with-engineering-playbook/automated-testing/shadow-testing/) |
| 18 | **Canary** | Do real users have problems? | Release to a few users first | First days of a release | [Google SRE](https://sre.google/workbook/canarying-releases/) |
| 19 | **Online A/B** | Which needs less human fixing? | Split real users between versions | Only with enough traffic | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 20 | **Production monitoring** | Is quality drifting? | Track human edits, failures, cost | Always | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 21 | **User feedback** | What did we never think to test? | Collect complaints and bug reports, turn them into cases | Always | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |

Three of these sources are a good place to start:

- [Hamel Husain's evals FAQ](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html) shows how to do error analysis step by step, and calls it the most important activity in evals
- [Anthropic's guide to agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) covers simulated users and user feedback. It also covers A/B testing, transcript review and production monitoring
- [Agentic Benchmark Checklist](https://github.com/uiuc-kang-lab/agentic-benchmarks) lists the ways a test can be wrong, with real cases from well-known benchmarks

### 2026 benchmark tables

Your own tests come first, but public scores can help you choose which agents to try. Read each score as "this setup, run by this group".

**Snapshot taken on December 24, 2026.** I started with the evaluations in the [GPT-6.3 Astra release](https://openai.com/index/introducing-gpt-6-3-astra/), the [Claude Opus and Sonnet 5.6 release](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and the [Gemini 4 Neon report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). I followed the links back to the benchmark projects and independent evaluators.

Each row shows the two best scores from one source. "Highest" means highest in that source, so another group can report a higher number for the same test. A narrow lead can disappear on another run. Astra and Sol are both OpenAI models. Copilot Fusion is a GitHub system that picks models for each task.

#### One model, one test, three scores

These are the three setups behind the scores at the top of the post.

| Who ran it? | What they measured | Score |
|---|---|---:|
| [Anthropic](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=224) | Claude Code with its minimal configuration, at its highest effort setting, with no live internet. Mean of ten trials per task. A backup model handled some requests in 13.5% of trials. | 73.0% |
| [Terminal-Bench project](https://www.tbench.ai/?version=4.1) | Claude Code at its highest effort setting, on the project's own leaderboard. Mean of five trials per task. | 70.3% |
| [Vals AI](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) | A shared agent called mini-SWE-agent. Mean of three runs. | 67.17% |

One more thing to know about this test: Anthropic says it found full solutions to 12 of the 66 tasks in its training data. It found no clear evidence that this changed its final scores by more than about one percentage point.

#### Coding and scientific work

These tests are close to the one at the top of the post. Most ask an agent to write, fix or run code.

| Benchmark and setup | What it tests | Highest score | Next score |
| --- | --- | --- | --- |
| [FrontierCode 2.0 Main](https://cognition.com/frontiercode) | Would a maintainer merge the change? | Claude Opus 5.6 · 57.6% | Claude Sonnet 5.6 · 52.1% |
| [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1) · each model’s own agent | Can an agent finish work in a terminal? | Copilot Fusion with GitHub Copilot · 71.2% | Claude Opus 5.6 with Claude Code · 70.3% |
| [Terminal-Bench 4.1](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) · Vals | How do models perform with a common toolset? | GPT-6.3 Astra · 71.72% | Claude Opus 5.6 · 67.17% |
| [Terminal-Bench-Science 0.1](https://www.terminal-bench-science.ai/) · each model’s own agent | Can an agent carry out research workflows? | Copilot Fusion · 78.1% | GPT-6 Astra · 68.1% |
| [Terminal-Bench-Science 0.1](https://www.vals-ai.com/benchmarks/terminal-bench-science) · Vals | The same work with mini-SWE-agent | GPT-6.3 Astra and GPT-6.2 Astra · tied at 81.43% | Claude Opus 5.6 · 71.43% |
| [SWE-sweep](https://swesweep.com/results/) · mini-SWE-agent | Can the agent find and fix bugs without an issue description? | GPT-6.2 Astra · 12.9% | Gemini 4 Neon · 12.3% |
| [Code Migration v1.1](https://www.vals-ai.com/benchmarks/code-migration-v1-1) · Vals | Can a rewrite preserve behavior in a new language? | GPT-6.3 Astra · 91.83% | Claude Sonnet 5.5 · 86.88% |
| [BenchCAD 2.1 Core](https://benchcad.com/leaderboard) · standard setup | Rebuild parts, assemblies and circuit boards from images | Claude Opus 5.6 · 0.895 | Claude Fable 5.2 · 0.754 |

The SWE-sweep row is the project's own run, separate from Google's run earlier in the post. BenchCAD scores go from 0 to 1, and Anthropic ran its own models there.

#### Professional work and general ability

Most agents won't work on code all day. These tests cover office, finance, legal, tax and medical work, and the last two combine several tests into one score.

| Benchmark and setup | What it tests | Highest score | Next score |
| --- | --- | --- | --- |
| [AutomationBench 1.5.3](https://zapier.com/benchmarks) · reliability | Complete business workflows across apps | Gemini 4 Neon · 71% | Claude Opus 5.6 · 63% |
| [DeepFinance](https://www.juliusresearch.ai/deep-finance) | Analyze a deal using company documents | Claude Opus 5.6 · 77.6% | Claude Sonnet 5.6 · 73.1% |
| [Legal Research Bench v2](https://www.vals-ai.com/benchmarks/legal_research) | Research US law and support an answer with sources | Astra for Law · 66.83% | Gemini 4 Carbon · 63.94% |
| [Tax Agent Bench](https://www.vals-ai.com/benchmarks/tax_agent_bench) | Apply US tax rules to a set of facts | Gemini 4 Neon · 54.89% | Gemini 4 Hydrogen · 52.30% |
| [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) · Artificial Analysis | Answer clinicians' consultation, writing and research requests | Claude Opus 5.6 · 74.3% | Claude Sonnet 5.6 · 73.7% |
| [Vals Index v2.3](https://www.vals-ai.com/benchmarks/vals_index) | Professional work in finance, coding, law and tax | GPT-6.3 Astra · 71.74% | Claude Fable 5.2 · 70.35% |
| [Artificial Analysis Intelligence Index v5.1.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) | Knowledge work, coding, science and general knowledge | Claude Opus 5.6 · 65 | Claude Fable 5.2 · 62 |

The two DeepFinance scores overlap once you count their margins, about 10 points each way.

#### Results with a limited comparison group

For these rows, I could only verify the comparison in [Anthropic's December system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card). The last two columns show the highest reported scores **among the systems in that comparison**. They aren't a worldwide ranking. The § numbers are sections of that report, and Elo is a rating that comes from comparing answers in pairs. Anthropic ran the RoboDojo test in its own setup, and the two rows marked internal are its own tests.

| Benchmark | What it tests | Highest reported | Next reported |
| --- | --- | --- | --- |
| [Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0) · §8.14.2 | Produce legal work from case files and a fixed web snapshot | Claude Opus 5.6 · 2219 Elo | Claude Fable 5.2 · 2132 Elo |
| [RoboDojo Sim](https://robodojo-benchmark.com/leaderboard?bench=sim) · §8.13.4 | Control two robot arms using camera views and tools | Claude Opus 5.6 · 82.2% | GPT-6.3 Astra · 75.5% |
| [CVE Rediscovery](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=266) · internal | Find a publicly reported security flaw (a CVE) in old code, given the files the later fix changed | Claude Opus 5.6 · 91.2% | Claude Mythos 5.2 · 91.0% |
| [Computational materials science](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=268) · internal | Solve materials science problems without tools | Claude Opus 5.6 · 56.6 points | Claude Fable 5.2 · 54.1 points |

### How I'd evaluate four agents on my project

A public score can't tell you how an agent does on your own work. Here's how I'd evaluate four agents in one example project. Each one has a different job. They answer questions and offer suggestions, generate documents, review merge requests (MRs), and write code. For the code agent, I'd use GitHub Copilot with Spec Kit or BMAD, two toolkits that help an agent plan bigger changes before it writes code.

#### What I'd save and how I'd grade it

A **golden case** records the inputs and expected outcome. A **rubric** lists what earns credit.

All four agents can use the same [refund case](#how-to-test-what-the-reviewer-caught). The customer paid $30 for a shirt and $10 for a hat, then cancelled the hat. They should get $10 back and keep the shirt. Here's what I'd ask each agent to do with that case.

| Agent | What I'd give it | What I'd grade |
| --- | --- | --- |
| Q&A and suggestions | Order, refund question and policy access | Finds the policy, says $10 and explains that the shirt stays. |
| Document generation | Approved policy and confirmed outcome | The note gives the correct refund and supports any promise about timing. |
| MR review | Faulty and fixed changes, reviewed separately | **0** misses the bug. **1** explains the overpayment. **2** also locates the cause and shows how to reproduce it. Count false alarms separately. |
| Code generation | Issue and repository before the fix | Hidden refund test and existing tests. Grade patch scope and whether the new regression test catches the bug. |

Two of these need care. For Q&A, also run the model alone, with the policy already in its prompt. The agent has to find the policy itself, so the difference shows how many answers are lost to searching. For code, keep the agent's original patch, so you measure its own work and not the reviewer's.

#### Where each check belongs

The cheapest checks should run first and most often. A smoke test only asks if the agent runs at all. Run smoke tests and golden cases locally or in the build and deployment pipeline (CI/CD).

Next comes offline A/B, which compares two versions on saved cases instead of real users. Give both agents the same cases and rubric. For documents, check facts first, then compare the drafts without knowing which agent wrote which, and have a person check a sample.

The table puts the checks in order, from the first run to real users. The merge gate is the exception. It runs on every change that the agent writes or reviews.

| Stage | Check | Question | Model alone | Q&A and suggestions | Document generation | MR review | Code generation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🧪 1. Local or CI/CD | Smoke test | Does it run? | One prompt | One question | One note | One review | Generate a sample locally or import it in CI/CD |
| 🎯 2a. Local or CI/CD | **Golden cases** | Is it correct? | Answer key | Known facts and policy | Required facts | Known defect and its fix | Hidden tests on a fresh or saved patch |
| 📋 2b. Local or CI/CD | **Rubric grading** | How well did it do? | — | Accuracy and sources | Clarity and completeness | Defect score and false alarms | Scope and regression test |
| ⚖️ 3. Local or CI/CD | **Offline A/B** | Which version fares better? | Same questions | Same rubric | Blind draft comparison | Same MRs and rubric | Generate both patches, then compare tests and rubric scores |
| ⚙️ 4. CI/CD | Before release | Do the packaged checks pass? | Smoke prompt | Selected cases | Selected briefs | Review fixed and faulty examples | Import, test and grade a saved patch |
| 🚦 5. CI/CD | Merge gate | Can we merge? | — | — | — | A person reviews the findings | Required checks on the submitted patch |
| 💬 6. Production | Human feedback | What needed correction? | Follow up on agent failures | Wrong answers | Corrected notes | Missed bugs and false alarms | Original patch and human edits |

In CI/CD, I'd run smoke tests and a small golden set on changes, then the full set on a schedule or before release. I'd add confirmed production failures to the golden set. A comparison only works if you know exactly what ran, so I'd also save the version of the model, the prompts, the tools and the cases with every grade.
