---
title: "How to Evaluate AI Agents"
description: "One model, one test, three scores. What a developer, a software team, big tech and a frontier lab each ask when they test an agent, and what Lean and Rattle can prove that a score can't."
pubDate: "2026-12-23"
updatedDate: "2026-12-24"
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

The three groups put the same model inside [different setups](#one-model-one-test-three-scores). Anthropic used a bare version of Claude Code, its own coding agent, with no live internet. Its safety filters passed some requests to a backup model, so 73.0% isn't purely Opus 5.6. The project's board lists the model with Claude Code too, but not that same run. Vals AI used mini-SWE-agent, a small agent that it gives to every model.

That explains part of the gap, though I can't say how much comes from each difference. Some of it may also be luck, because an agent can pass a task once and fail the same task the next time. So all three numbers can be right. Each one describes a different setup.

How much can the harness matter? SWE-sweep gives an agent a whole code repository and asks it to find and fix bugs that nobody has pointed out. [Google ran it twice](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) with the same three models, including an older Claude, Opus 5.5. Each task is split into parts, and the score is the weighted share that the agent got right:

| Harness | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---:|---:|---:|
| Each company's own | 39.0% | 10.1% | 8.3% |
| The same one for all three (mini-SWE-agent) | 12.8% | 3.6% | 11.6% |

With each company's own harness, Gemini is far ahead. With a shared one, Gemini and GPT are almost level, and Claude drops to last. The models didn't change. Google also says its own harness has a tool that suits this kind of bug hunting.

So a score belongs to the whole agent. When any part changes, the old score is out of date and it's time to test again. How much to test depends on the part. I'd keep two sizes ready:

- **Quick test:** a few important cases
- **Full test:** every case, several times

| What changed | Example | Test again with |
|---|---|---|
| **The model** | A new version | Full test |
| **The harness itself** | Moving from one coding agent to another | Full test |
| **Tools and code** | A new tool or permission | Unit tests, then quick test |
| **Instructions** | A new prompt, skill or document | Quick test |
| **Memory** | How it saves or shortens a long chat | Quick test with long chats |
| **The work** | A new kind of task or file | Add a new case, then quick test |
| **The test itself** | A new answer key, or a new judge (a model that grades the answers) | Grade the old results again |

This is a rule of thumb. The more of the agent a change can touch, the more I'd test again, and if a quick test looks odd, I'd run the full one. One change is out of your hands. A provider can update a model without telling you, so run the full test on a schedule too.

That tells you when to test. What to test depends on who is asking.

## Who is asking?

Picture one coding agent. It starts on one developer's laptop. A team picks it up, then a big project, then a company with millions of users. A scientist and a frontier lab get involved too. At every step somebody asks, "does it work?"

They all use the same words, but each of them has something different to decide. They also have different amounts of time, money and users to find out with. So let's follow the agent from one to the next. The agent is made up. The cases with names are real.

### A developer and a pelican

It's evening, and a developer has just tried the agent on a small job. It went well. They don't need a score. They only want to know if they would open it again tomorrow or try another one.

One good evening can't tell them that. The next agent will get a different job on a different day, so the two can't be compared. The job has to stay the same.

Simon Willison, a developer who writes about AI, does this with a joke. He asks new models to [draw a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle), always in the same few words. Then he looks at the drawings together, and the difference is clear at a glance.

He is testing models, but the habit works for agents too. Our developer picks one small task they know well and gives it to every agent they try. They know that work so well that a mistake jumps out. After a few weeks they've chosen this agent, and they tell their team about it.

### A software team and a stopwatch

Now somebody has to pay. The team uses the agent for a month, and everyone says it feels faster. Is that enough to keep paying?

[METR](https://arxiv.org/abs/2507.09089), a research group that tests AI, measured how wrong that feeling can be. It followed 16 experienced developers through 246 tasks in projects they knew well, with the AI tools of early 2025. Chance decided which tasks they could use AI on.

Before they started, they expected AI to cut their time by 24%. Afterwards, they believed it had cut it by 20%. The clock said they had taken 19% longer.

Today's agents may do better or worse than those tools. But our team has learned not to trust the feeling, so it times similar work with and without the agent. It also saves 20 to 50 simple tasks from real failures, the starting size [Anthropic suggests](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), and runs them again.

The agent does save time, so the team keeps it. Then somebody rewrites its instructions, and a task that worked last week fails.

### A big project and a nightly run

On a small team, somebody notices. In a big project, changes arrive all day from people who have never met. Nobody can remember everything the agent used to do well. So the question comes back with every change: did this break something that worked? If it did, the change has to be blocked.

[Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/evals/README.md), Google's open-source coding agent, lets its tests make that call. But a new test doesn't get that power on its first day. It starts in a group that runs every night, and it has to keep passing for at least seven nightly runs. Only then can it join the group that runs on every change and can block it.

The wait has a reason. An agent can fail a test by bad luck, and a shaky test would block good changes too.

Our project does the same, and before a release it runs every test, several times. Now an old failure can't come back without somebody seeing it. But each of those tests exists because somebody thought of it. Real users do things nobody thought of.

### Big tech and its own employees

At a big company, rare failures stop being rare. If something goes wrong once in ten thousand requests, it goes wrong a hundred times in every million. The company wants to know what real users will hit that its tests missed. Then it has to choose: release the change to everyone, or hold it back.

So it lets the change out in steps. In a shadow run, a silent copy handles real requests, and users never see its answers. In a canary, a few users get the new version. In an A/B test, users are split between the old version and the new one, and the results are compared.

[GitHub Copilot](https://github.blog/ai-and-ml/generative-ai/how-we-evaluate-models-for-github-copilot/) has a step before customers. When a big change is coming, it switches some of its own employees to the new model, much like a canary. It keeps watching after the release too. Its tests run on the live models every day, and when quality drops, the team looks for the cause and sometimes rewrites a prompt.

Our company's canary turns up a failure that no test had. The team fixes it, turns it into a new test and releases the agent to everyone. The announcement shows off a high score on a public test. Nobody has asked yet if that test measures the right thing.

### An AI scientist and an agent that does nothing

A scientist reads the announcement and stops at the score. Everyone so far doubted the agent. The scientist doubts the test, and has to decide whether to trust it or fix it.

One way to find out is to try to pass without doing the work. τ-bench tests agents on customer service, such as changing a flight. Researchers gave an early version of it [an agent that does nothing](https://github.com/uiuc-kang-lab/agentic-benchmarks). You'd expect it to score zero. It scored 38% on the airline tasks.

How? That share of the tasks was impossible on purpose, and the right ending was to change nothing. The test only looked at whether anything had changed. It never checked if the agent knew why. So an agent that did nothing passed all of those, and the researchers published a fix.

The scientist has a second worry, which is luck. On a test with 20 tasks, one lucky pass moves the score by five points. So they want enough tasks, and enough runs of each, to tell a real gain from a lucky day.

A test with a hole in it can be repaired. It's harder to see when a good test has slowly stopped being useful.

### A frontier lab and a worn-out test

The lab that makes the model inside our agent watches public tests too. It can run many models on many tasks, several times each. It's looking for the place where even the best models still fail, because that's where there is something left to learn.

For a while, SWE-bench Verified was that place. It's a well-known coding test with 500 tasks. Then the best scores almost stopped rising, at about 80%. [OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) wanted to know if the last failures were the models' fault or the test's. It checked 138 of the tasks that models often failed. At least 59.4% of those had tests that reject correct answers.

Then it looked at the passes. Every top model it tried had seen some of the tasks or answers in training. OpenAI showed its own GPT-5.2 a short piece of one task, and the model wrote out the exact original fix.

So a fail didn't prove a model was weak, and a pass didn't prove it was strong. The lab had to keep the test or replace it, and OpenAI stopped reporting the score. The test I opened with has [some leaked answers too](#one-model-one-test-three-scores), though Anthropic estimates they changed its scores by about one point at most.

### What each of them can see

Six people looked at our agent or at the tests behind it. Each had something different to decide, and each could see something the others would easily miss:

| Level | What they decide | What they can do | What they can see |
|---|---|---|---|
| Developer | Keep it or try another one | A few tasks they know well | Mistakes in work they know well |
| Software team | Keep paying or stop | 20–50 simple tasks from real failures, and timing work with and without the agent | Old mistakes the agent still makes, and whether it saves time |
| Big project | Accept the change or block it | Quick test on every change, full test before a release | An old failure coming back, as soon as a change causes it |
| Big tech | Release it or hold it back | Real traffic in steps: shadow run, canary, A/B test, then everyone | Failures that only real users cause |
| AI scientist | Trust the test or fix it | Trying to break the test, and enough cases to tell a real gain from luck | When the test itself is wrong |
| Frontier lab | Keep the test or replace it | Many models, many tasks, several runs each | Where even the best models still fail |

A good answer to one of these doesn't settle the next. But almost all of them lean on examples: try the agent on some work and see how it goes. Some decisions can't be made that way.

## New ways to evaluate

Trying some examples and counting how many pass needs two things: a right answer to compare with, and room for a few wrong ones. This year I kept reading about people who had to decide without one or the other. One had no right answer to compare with. One could not accept a single wrong case. And one had answers that nobody on Earth knew yet. They weren't scoring a whole agent. They had to check one piece of its work.

### Judging a design

The first one had to decide if a page looked good enough. Ask an agent to build a web page, then ask it if the page is good. It will probably say yes. An engineer at Anthropic [ran into this](https://www.anthropic.com/engineering/harness-design-long-running-apps): the agent praised its own work even when a person could see it was average.

They tried two things. First, they **turned taste into rules**. "Is it beautiful?" is hard to answer the same way twice, but these four are easier:

| Rule | In plain words |
|---|---|
| **Design quality** | Does it feel like one whole? |
| **Originality** | Did someone make real choices, or is it a template? |
| **Craft** | Are spacing, fonts and contrast right? |
| **Functionality** | Can people use it without guessing? |

Then they **separated the builder from the judge**. One agent makes the page. Another opens it in a browser, clicks around and writes a critique, and the builder tries again:

```mermaid
flowchart TB
 G["Builder agent<br/>makes the page"] --> E["Judge agent<br/>opens it and clicks around"]
 E --> S["Scores and<br/>a written critique"]
 S -->|"5 to 15 rounds"| G
```

One test was a website for an art museum. After nine rounds it was clean, dark and expected. In round ten, the agent threw it all away and built a 3D room with paintings on the walls, where you walk through doors instead of scrolling. The engineer hadn't seen a leap like that before.

But higher scores didn't always mean a better page. Scores mostly went up with each round, and still the engineer often liked a middle version better than the last one. That happened even though the engineer had written the rules and shown the judge what a good score looks like.

Another person might want something else. When [20 professional designers](https://arxiv.org/abs/2511.20513) compared screens in another study, their agreement was only 0.25, on a scale where 0 is chance and 1 is full agreement. So a design score tells you how close a page is to the taste somebody wrote down.

### Proving a program with Rattle

With a design, "better than before" can be enough. The second group had to decide if code is safe to run, and there it isn't enough. If a thousand test payments work and the next real one fails, the thousand don't help that customer.

On December 17, Anthropic released [Rattle](https://github.com/anthropics/rattle), a language where you don't just test a function on some inputs. You prove it for all of them. Each function carries a promise. One that reads an item from a list says: "give me a position that exists, and I'll give you the item there". Code that calls it must prove the position exists, or Rattle's checker rejects it.

```mermaid
flowchart TB
 P["Promise<br/>needs and gives back"] --> C{"Does the proof hold?"}
 W["Agent writes<br/>code and proof"] --> C
 C -->|No| W
 C -->|Yes| O["Promise kept<br/>for every input"]
```

Their bet is that AI will soon write most code. I think that means more code than people can read. So the agent writes the long proof, and a person reads the short promise.

That only works if a person can read the promise, and the team lists this as an open question. Rattle is also a research preview. Its team says the checker has accepted false statements in some cases, and tells people not to use it in real products yet.

### Proving a result with Lean

With Rattle, a person at least knows what the code should do. Now the strangest case. The last one was OpenAI, with a pile of answers from its own model. How do you grade an answer when nobody knows it?

On October 6, OpenAI put [722 math papers](https://www.science.org/content/article/openai-just-changed-math-forever-exactly-how-no-one-yet-knows) on [GitHub](https://github.com/openai/math), all written by a model. Its old math tests had become too easy, so it had tried about 4,000 open problems instead and kept the results it found important enough. Nobody could check that much by hand. The next day, OpenAI withdrew three papers, because a sign error in one broke the other two as well. It also revised 14.

The hope was **Lean**, a program that checks a proof step by step. By OpenAI's own count, 300 of the 719 papers left, about 42%, had their main result checked this way. The rest came out without that check.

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

A famous result had the same gap and a second one. In September, OpenAI had announced a result on the Navier–Stokes equations, which describe how fluids move. It says a smooth flow can break down in a finite time, and it came with a Lean proof.

Three researchers compared the two and found that [the Lean proof is not the proof in the paper](https://arxiv.org/abs/2610.08144), and that the paper claims more than Lean checked. The theorem in the Lean file can still be right. But Lean vouched only for that file, and people were reading a different proof.

## Which of the three scores to use

A Lean proof only covers the statement it was given. A score has the same limit, and that brings me back to 73.0%, 70.3% and 67.17%. Each group had its own question, so use the one closest to yours:

| Your question | Where to look | What it shows |
|---|---|---|
| What can this model do in the setup its maker chose? | Anthropic's report | Opus 5.6 got 73.0%, with some help from a backup model |
| Which full agent should I pick, model and harness together? | The project's whole board | Opus 5.6 with Claude Code got 70.3%, and the top entry got 71.2% |
| Which model is best inside the same small agent? | The whole Vals AI board | Opus 5.6 got 67.17%, and the top model got 71.72% |

Don't read too much into a small gap. With 66 tasks, one task is worth about 1.5 points, so 71.2% and 70.3% are less than one task apart.

And none of these boards tells you how an agent will do on your own work. For that, you have to run your own test. The appendix lists [what to check](#seventeen-aspects-of-an-agents-work) and [how to check it](#twenty-one-ways-to-test-an-agent).

A score answers whoever ran the test. A proof answers whoever wrote the statement. So before your next test, write down two things: who is asking, and what they will decide with the answer. **The machine can check the answer, but a person still has to ask the right question.**

## Appendix

### Seventeen aspects of an agent's work

Correctness has five rows, so there are 21 checks for 17 aspects. Pick the few that would hurt most if they failed. Before you trust a good number, read the "can miss" column in the same row.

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

Four of these sources have findings worth knowing:

- [AgentAbstain](https://arxiv.org/abs/2607.10059) pairs tasks an agent should do with versions it should not. The best of 17 models got both sides right in 59.5% of the pairs
- [Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666), the agent reliability study in the table, measures confidence and robustness apart from accuracy. Across 15 models, reliability improved more slowly than capability
- [Evaluation and Benchmarking of LLM Agents](https://arxiv.org/abs/2507.21504) is the survey in the table. It explains why an agent must follow the access rights of the user it works for
- [EvilGenie](https://arxiv.org/abs/2511.21654) measures cheating on programming tests with hidden tests, a judge model and checks for edited test files. The judge model caught the clear cases well, and hidden tests added little

### Twenty-one ways to test an agent

The table above says what to check. This one says how, grouped by stage: before a release, when you doubt the judge, and with real traffic. The two lists don't match row by row, and one method can check several aspects.

| # | Method | What it answers | How | When | Source |
|---|---|---|---|---|---|
| | **Before release: basic** | | | | |
| 1 | **Unit tests and script checks** | Is anything broken? | Code tests, plus checks on data shape and code style | Every commit | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 2 | **Golden dataset (regression)** | Is it worse than the baseline? | Fixed cases + answer key | Every change | [Anthropic guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| 3 | **Offline A/B** | Which version is better? | Same cases, two versions. Swap their order, because a judge model can prefer the first one | Choosing a model, prompt or skill | [MT-Bench](https://arxiv.org/abs/2306.05685) |
| 4 | **Replay** | Does it work on real past work? | Rerun old sessions, compare with what was accepted then | Building the dataset, big changes | [LangSmith](https://docs.langchain.com/langsmith/run-backtests-new-agent) |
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

Every score here is one more answer to somebody's question. Read each one as "this setup, run by this group".

**Snapshot taken on December 24, 2026.** I started with the evaluations in the [GPT-6.3 Astra release](https://openai.com/index/introducing-gpt-6-3-astra/), the [Claude Opus and Sonnet 5.6 release](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and the [Gemini 4 Neon report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). I followed the links back to the benchmark projects and independent evaluators. Some tests predate 2026. The results here are from 2026.

Each row compares distinct models or systems from one source, using each model's best listed setting. Tied leaders share a cell. Astra and Sol are both OpenAI models. The next column gives the next distinct score. "Highest" means highest in that source, so another group can report a higher number for the same test. Boards update independently. An absent model may be untested, and a narrow lead can disappear on another run.

#### One model, one test, three scores

These are the three setups behind the scores at the top of the post.

| Who ran it? | What they measured | Score |
|---|---|---:|
| [Anthropic](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=224) | Claude Code with its minimal configuration, with no live internet. Mean of ten trials per task. A backup model handled some requests in 13.5% of trials. | 73.0% |
| [Terminal-Bench project](https://www.tbench.ai/?version=4.1) | The Opus and Claude Code combination on the project's own leaderboard | 70.3% |
| [Vals AI](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) | A shared agent called mini-SWE-agent. Mean of three runs. | 67.17% |

One more thing to know about this test: Anthropic says it found full solutions to 12 of the 66 tasks in its training data. It estimates the effect on its final scores at no more than about one percentage point.

#### Coding and scientific work

| Benchmark and setup | What it tests | Size | How the run is scored | Highest score | Next score |
|---|---|---|---|---|---|
| [FrontierCode 2.0 Main](https://cognition.com/frontiercode) | Would a maintainer merge the change? | 132 coding tasks | Edit a real repository. Run tests and check correctness, scope, style and completeness against the task rubric. | Claude Opus 5.6 · 57.6% | Claude Sonnet 5.6 · 52.1% |
| [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1) · each model’s own agent | Can an agent finish work in a terminal? | 66 tasks | Run each task in isolation. Its verifier checks the finished files or running service. Rank by resolution rate. | Copilot Fusion with GitHub Copilot · 71.2% | Claude Opus 5.6 with Claude Code · 70.3% |
| [Terminal-Bench 4.1](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) · Vals | How do models perform with a common toolset? | Same 66 tasks | Use mini-SWE-agent and average three runs. Vals also regraded saved 4.0 runs with the 4.1 checks. | GPT-6.3 Astra · 71.72% | Claude Opus 5.6 · 67.17% |
| [Terminal-Bench-Science 0.1](https://www.terminal-bench-science.ai/) · each model’s own agent | Can an agent carry out research workflows? | 70 tasks in five scientific fields | Run the analysis in a terminal. Scientists' tests grade the artifacts. Average [three trials per task](https://www.terminal-bench-science.ai/announcement). | Copilot Fusion · 78.1% | GPT-6 Astra · 68.1% |
| [Terminal-Bench-Science 0.1](https://www.vals-ai.com/benchmarks/terminal-bench-science) · Vals | The same work with mini-SWE-agent | 70 tasks | Score one graded attempt per task in a separate sandbox. Infrastructure failures can be retried. | GPT-6.3 Astra and GPT-6.2 Astra · tied at 81.43% | Claude Opus 5.6 · 71.43% |
| [SWE-sweep](https://swesweep.com/results/) · mini-SWE-agent | Can the agent find and fix bugs without an issue description? | 100 repositories, about 4,100 known bugs | Give it the repository. Count [known bugs fixed](https://swesweep.com/) with hidden tests while keeping the original suite passing. This is the project's own run, separate from Google's run earlier in the post. | GPT-6.2 Astra · 12.9% | Gemini 4 Neon · 12.3% |
| [Code Migration v1.1](https://www.vals-ai.com/benchmarks/code-migration-v1-1) · Vals | Can a rewrite preserve behavior in a new language? | 120 ports from 30 repositories, plus 10 COBOL-to-Java ports | Use the Pi agent. Run hidden behavior tests and weight each source repository equally. | GPT-6.3 Astra · 91.83% | Claude Sonnet 5.5 · 86.88% |
| [BenchCAD 2.1 Core](https://benchcad.com/leaderboard) · standard setup | Rebuild parts, assemblies and circuit boards from images | 100 held-out cases across six tasks | Generate the design in code. Average partial credit from the official scorer on a 0–1 scale. The board credits both scores to Anthropic, which ran its own models. | Claude Opus 5.6 · 0.895 | Claude Fable 5.2 · 0.754 |

#### Professional work and general ability

| Benchmark and setup | What it tests | Size | How the run is scored | Highest score | Next score |
|---|---|---|---|---|---|
| [AutomationBench 1.5.3](https://zapier.com/benchmarks) · reliability | Complete business workflows across apps | 100 tasks, 47 simulated apps, five trials each | Check the final records. A task counts only if all five runs succeed. The separate Mastery score also accounts for wasted calls. | Gemini 4 Neon · 71% | Claude Opus 5.6 · 63% |
| [DeepFinance](https://www.juliusresearch.ai/deep-finance) | Analyze a deal using company documents | 21 tasks, ten attempts each | Work through the files and submit the analysis. Average the fraction of rubric criteria met. The margins are about ±11 and ±10 points, so the two scores overlap. | Claude Opus 5.6 · 77.6% | Claude Sonnet 5.6 · 73.1% |
| [Legal Research Bench v2](https://www.vals-ai.com/benchmarks/legal_research) | Research US law and support an answer with sources | 208 private test questions | Search cases and documents. A judge checks the response against every required item. All must pass. | Astra for Law · 66.83% | Gemini 4 Carbon · 63.94% |
| [Tax Agent Bench](https://www.vals-ai.com/benchmarks/tax_agent_bench) | Apply US tax rules to a set of facts | 193 private test questions | Research the question. Every required check must pass, then the score depends on how many citations resolve to authoritative sources. | Gemini 4 Neon · 54.89% | Gemini 4 Hydrogen · 52.30% |
| [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) · Artificial Analysis | Answer clinicians' consultation, writing and research requests | 525 conversations, four repeats each | Grade replies against [physician-written criteria](https://arxiv.org/abs/2604.27470). This board adjusts for answer length. | Claude Opus 5.6 · 74.3% | Claude Sonnet 5.6 · 73.7% |
| [Vals Index v2.3](https://www.vals-ai.com/benchmarks/vals_index) | Professional work in finance, coding, law and tax | Eight benchmarks, six private and two public | Combine the component results by sector and weight sectors by their share of US GDP. | GPT-6.3 Astra · 71.74% | Claude Fable 5.2 · 70.35% |
| [Artificial Analysis Intelligence Index v5.1.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) | Knowledge work, coding, science and general knowledge | Nine evaluations in four categories | Run the component tests and give each category equal weight. The result is an index, in points. | Claude Opus 5.6 · 65 | Claude Fable 5.2 · 62 |

#### Results with a limited comparison group

For these rows, I could only verify the comparison in [Anthropic's December system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card). The last two columns show the highest reported scores **among the systems in that comparison**. They don't establish a current worldwide ranking. The section or page behind each row describes the method.

| Benchmark | What it tests | Size | How the run is scored | Highest reported | Next reported |
|---|---|---|---|---|---|
| [Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0) · §8.14.2 | Produce legal work from case files and a fixed web snapshot | 100 tasks across four areas of law | A judge calibrated against lawyers compares pairs of outputs. Elo is a relative rating based on those preferences. Ratings dated Dec 18, refusals excluded. | Claude Opus 5.6 · 2219 Elo | Claude Fable 5.2 · 2132 Elo |
| [RoboDojo Sim](https://robodojo-benchmark.com/leaderboard?bench=sim) · §8.13.4 | Control two robot arms using camera views and tools | 41 of 42 tasks, ten layouts each | The simulator checks success. Average across five groups. Anthropic used its own setup, separate from the project's robot policy board. | Claude Opus 5.6 · 82.2% | GPT-6.3 Astra · 75.5% |
| [CVE Rediscovery](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=266) · internal | Find a publicly reported security flaw (a CVE) in old code, given the files the later fix changed | 2,198 selected November advisories | One attempt each. A judge model checks if a reported bug has the documented root cause. Anthropic turned off its cyber and biology safeguards for this test. | Claude Opus 5.6 · 91.2% | Claude Mythos 5.2 · 91.0% |
| [Computational materials science](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=268) · internal | Solve materials science problems without tools | Four parts, five trials. Total problem count and maximum score not stated. | Average trials within each part, then give the four parts equal weight. | Claude Opus 5.6 · 56.6 points | Claude Fable 5.2 · 54.1 points |
