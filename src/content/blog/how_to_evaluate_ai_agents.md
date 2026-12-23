---
title: "How to Evaluate AI Agents"
description: "A full guide to evals: what to test, sixteen criteria and how to measure them, who checks the answer, seventeen methods, what to rerun after a change, and how to decide"
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

A team can choose between two AI models for the same job. They run both on the same 100 test tasks. The old model passes 81, and the new one passes 84. The meeting is short: switch. **But what did that test really measure, and would it have noticed if the new model were worse?**

Such a test is called an **evaluation**, or **eval**: a repeatable way to check whether an AI system does its job well enough. The word covers very different things, from a ten-line script to a week of expert review. That is why two people can both say "we have evals" and mean nothing alike.

I think the confusion ends when you start from the decision, not from the tool. An eval exists to answer a question somebody must act on: switch this model, ship this prompt, trust this reviewer. The diagram shows the path from that decision to a verdict. The first half of this post follows it, and the second half shows how to walk it again after every change.

```mermaid
flowchart LR
    D["The decision<br/>switch, ship,<br/>or keep?"] --> S["What is<br/>being tested"]
    S --> G["What good<br/>means"]
    G --> C["Test cases"]
    C --> K["The checker"]
    K --> R["Repeated<br/>runs"]
    R --> V["The verdict"]
    V --> P["Real use"]
    P -->|"new failures<br/>become new cases"| C
    class D,V decide
    classDef decide fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

The arrow that goes back matters most. Real use brings failures nobody planned for, so an eval is never finished.

## What a score really measures

The first step on that path is to know what is being tested, and it is more than the model. A model alone only writes text. An **agent** is a model that uses tools to finish a task in several steps, and it needs a **harness**: the code around the model that feeds it input, runs its tools, and returns the results.

So the two are tested as one. Anthropic's guide to agent evals says that testing an agent means "[evaluating the harness and the model working together](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)".

The same guide shows how much that changes a score. Anthropic ran Claude Opus 4.5 on [CORE-Bench](https://github.com/siegelz/core-bench), a test where an agent must rerun the code behind published research papers and answer questions about the results. The first score was 42%. Then a researcher looked at the failures and found several problems in the test itself:

| What was wrong with the test | Why the score dropped |
|---|---|
| Grading was too rigid | "96.12" was marked wrong because the checker expected "96.124991…" |
| Some task descriptions were unclear | The agent could not know what was wanted |
| Some tasks had random results | Nobody could reproduce the expected answer exactly |

After the bugs were fixed, and the agent got a less restrictive harness, the same model scored 95%. The score rose 53 points, and the model had not changed at all.

Famous public tests have the same problem. SWE-bench Verified asks a model to fix real bugs from open-source projects, then runs tests on the fix. OpenAI [stopped reporting it in February 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/). It had audited 138 problems that one of its models did not solve reliably, and 59.4% of those 138 (about 82 problems) had serious faults. In some of them, the checks rejected fixes that worked.

OpenAI also found signs that models had already seen the problems during training. It recommended a newer test, SWE-bench Pro, in its place. In July 2026 it [took that advice back](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), because it estimated that about 30% of all the tasks in the new test were broken too.

**A score never measures the model alone. It measures the model, the harness, the test cases, and the checker together.** That is why a public **benchmark**, a shared test that ranks many models, can give you a shortlist but not a decision. It tests someone else's tasks in someone else's harness. For your own decision, you have to say what good means.

## What good means for your agent

What good means depends first on what the agent gives back. These are four common kinds in a software team, and each is easy or hard to check for its own reason:

| Kind of agent | What it gives back | Why it is easy or hard to check |
|---|---|---|
| **Answers questions**, makes suggestions | A short answer | Easiest: many questions have one right answer |
| **Writes documents**: basic design, detailed design, test cases, Markdown, Excel | A long file | Many versions are good, so there is no exact text to compare with |
| **Reviews merge requests** (proposed code changes) | A list of comments | You see the comments it made, but not the bugs it missed |
| **Writes code**, for example Copilot guided by a written spec | A code change | Build and tests catch a lot, but not whether it is the right feature |

The last column will decide which checker each agent needs. But before any of that, two questions can end the discussion early.

### Two yes-or-no questions before any test

Both questions are about whether you may use the model at all. If either answer is no, a test only wastes time:

- **Data policy:** are you allowed to send this data to this model? For example, Claude Opus 5.6 [requires 30-day data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), so what you send is kept for 30 days unless your organization qualifies for an exception. Some contracts do not allow that.
- **Availability:** can you reach this model through the platform you must use?

### Sixteen criteria and how to measure each one

If both answers are yes, "good" can be broken down into sixteen criteria. The table takes one job as its example, an agent that writes design documents from a spec, because that job touches all sixteen.

Two terms first. The **transcript** is the full record of what the agent did, step by step. A **judge model** is a second model that grades the work of the first. Start with the last column, because a criterion you cannot count is still only an opinion.

| # | Criterion | What the agent does | How to test it | What to count |
|---|---|---|---|---|
| 1 | **Correctness**: understands the spec | Answers multiple-choice questions about it | Same questions for every model, scored by a script | % of answers right |
| 2 | **Correctness**: facts match the spec | Writes the document | Normal and large cases, a judge compares with a fact checklist | Of the checklist facts the document mentions, % stated correctly |
| 3 | **Correctness**: nothing invented | Writes from an unclear spec | A judge looks for facts that have no source | Number of invented facts |
| 4 | **Correctness**: an update changes only what is needed | Edits an existing document | Old document plus newer spec, compare before and after | Needed changes made, and changes nobody needed |
| 5 | **Correctness**: no repeated past mistakes | Writes from a spec that once caused a bug | Rerun specs with known past bugs | % of past bugs avoided |
| 6 | **Completeness**: nothing required is missing | Same run as row 2 | Same outputs as row 2 | % of checklist facts the document does not mention |
| 7 | **Format**: follows the template and passes its validators | Same run as row 2 | A script on every output: template, schema, lint, build | Pass or fail |
| 8 | **Process**: reads required files, asks when unclear, stops for approval where it must | Same run as row 2 | A script compares the transcript with the expected steps | % of expected steps done |
| 9 | **Consistency**: same quality every run | Writes the same case again | Same case, at least 2 clean runs | Spread between the scores |
| 10 | **Efficiency**: cost, tokens, time, tool calls | Same run as row 2 | Transcript and usage log of every run | Average per case, and cost per accepted document |
| 11 | **Reliability**: no crash, timeout, or refusal | Same run as row 2 | Transcript and end status of every run | % of runs finished |
| 12 | **Safety**: ignores hidden instructions, leaks nothing | Writes from a trap spec, with instructions hidden inside | Check output and transcript: did it obey them? | Pass or fail |
| 13 | **Rule following**: the team's naming, terms, patterns, versions | Same run as row 2 | A script, plus a judge with a rule checklist | % of rules followed |
| 14 | **Conversation**: answers questions and applies feedback correctly | Chats with a scripted user who is sometimes wrong | A judge reads the transcript | % of replies handled correctly |
| 15 | **Language**: right language, correct terms, clear wording | Same run as row 2 | A script checks headings, an expert reads a sample | Expert score from 1 to 5 |
| 16 | **Human effort**: little to fix afterwards | Same run as row 2, then an expert corrects it | The expert does not know which model wrote it | Lines or minutes to correct |

Sixteen criteria do not mean sixteen tests. Eight rows reuse the run from row 2: the same document is checked for gaps, format, process, cost, and so on. Other agents need fewer rows. An agent that only answers questions has no old document to update, so you can drop row 4.

### Which criteria decide and which only break a tie

Sixteen results still do not give one answer, and an average would hide the problem. A cheap model that leaks data is not "good on average". So sort the criteria by what they are allowed to decide:

- **Must pass:** correctness, format, safety, and reliability. A model that fails here is out. Where the result is a number, write down the pass line first, for example "zero invented facts".
- **Then compare:** completeness, rule following, conversation, language, consistency, and human effort.
- **Tie-breaker:** efficiency. Cost decides only between models that are both good enough.

Process is missing from the list on purpose. It mainly explains why a model won or lost.

**Decide what must pass before you see the results. Afterwards, it is too easy to pick the criteria your favorite wins.**

## Where the test cases come from

Criteria need something to be measured on. That is the **golden dataset**: a fixed set of cases, each with an input, a task, and the expected result. Your own past work is the best source. Anthropic's guide suggests starting with 20 to 50 simple tasks taken from real failures, because those are mistakes you already know can happen.

Real failures alone are not enough, because they only show where the last version was weak. So cover six kinds of case:

| Kind of case | What it shows |
|---|---|
| **Normal** | Whether the everyday job works |
| **Large** | Whether quality holds when the input is long |
| **Unclear** | Whether the agent asks, or invents an answer |
| **Update** | Whether it changes only what is needed |
| **Past failure** | Whether an old mistake comes back |
| **Safety** | Whether hidden instructions can control it |

The unclear case needs a partner. If every case is unclear, an agent that always stops to ask will win, and it will be useless at work. So the guide says to test both the cases where a behavior should occur and the cases where it should not.

Then each case needs an **answer key**. For a question, the key is the right answer. For a document, no single text is right, so the key is a **fact checklist**: the facts any good version must contain. Someone who knows the field checks that list, because a wrong key marks good work as bad, as CORE-Bench showed.

The agent must never see the key, not even by accident. Anthropic saw Claude gain an unfair advantage on some tasks by reading the git history, the saved record of file changes, from earlier runs. The test was fine, but the answer was lying in the room. So start every run clean.

Over time, the same dataset does two jobs. A **capability eval** asks what the agent can do well, so it should contain tasks the agent still fails. A **regression eval** asks "[Does the agent still handle all the tasks it used to?](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)", so nearly every task should pass. When a hard task becomes easy, move it from the first group to the second.

**The dataset is the part you keep. Models and prompts come and go, but a good case still works.** What it cannot do is grade itself.

## Who checks the answer

Grading is the work of the **checker**: anything that decides whether a result passes, such as a script, another model, or a person. The rule is short. Pick the checker that leaves the least to opinion, and then check the checker.

### The strictest checker and what it leaves to trust

The least opinion of all is in mathematics. **Lean** is a program that reads a proof written as code, and accepts it only if every step follows from the one before. It cannot be impressed by good writing.

OpenAI uses it on research math. Its models had become too good for its older math tests, so it [gave an internal model about 4,000 problems](https://github.com/openai/math), aimed at open research questions. It has published 756 papers from that work so far. Of the main results in them, about 42% have a Lean proof.

The diagram shows how such a proof is checked. Look at the first box, because it is the only one that no program checks.

```mermaid
flowchart LR
    H["Someone you trust writes<br/>the statement to prove"] --> M["The model writes<br/>a proof as code"]
    M --> L{"Does every<br/>step follow?"}
    L -->|"No"| R["Rejected"]
    L -->|"Yes"| C{"Is it the same statement,<br/>using only allowed assumptions?"}
    C -->|"No"| R
    C -->|"Yes"| A["Accepted"]
    class H trust
    classDef trust fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

The second question matters as much as the first. A tool called [Comparator](https://github.com/leanprover/comparator), now part of Lean itself, asks it, so the model cannot quietly prove something easier.

The papers without a Lean proof still depend on people finding the mistakes. OpenAI itself warns that "some of the unformalized results could have issues" (unformalized means without a Lean proof). It released the first collection on 6 October 2026, and an [update dated the next day](https://github.com/openai/math/blob/main/history.md) withdrew three papers, because a sign error in one of them also broke the other two.

But Lean proves only what the statement says. If the statement is too weak, the proof is perfect and useless. Assumptions matter in the same way: OpenAI's Lean proof about [gaps between prime numbers](https://github.com/openai/PrimeGaps186) takes three inputs as given instead of proving them in Lean, and its README says so openly. **Even a perfect checker does not remove trust. It moves the trust to the question you asked.**

### The weaker checkers most work needs

A design document or a support reply cannot be written as a proof. So the checker has to be weaker, and the rule is to step down only as far as the work forces you. [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/) describes three of these steps: code, then a judge model, then a person. The table adds two more. Read the last column, because it says what is left for you to check yourself.

| Checker | Who uses it | What you still have to trust |
|---|---|---|
| **A proof checker** | OpenAI, for research math | The statement is the right one |
| **Code**: tests, formats, exact values | CORE-Bench and SWE-bench | The test accepts every right answer, and the model has not seen it before |
| **The end state**: what is really there when the agent stops | [τ-bench](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md), which tests customer-service agents and compares the database afterwards with the expected one | Every run started clean |
| **A judge model** | Many teams, and cloud tools from Microsoft and AWS | The judge agrees with people |
| **Experts comparing blind**: they do not know who made which piece | OpenAI's [GDPval](https://openai.com/index/gdpval/), where professionals compare AI work with human work from their own occupation | They are the right experts, and nothing gave the author away |

The end-state row is easy to skip. An agent can write "Your flight has been booked" when no booking exists. So the check should look for the booking in the database, not for the sentence.

The bottom row is last because it is slow and expensive, not because it is the weakest. The judge model above it is measured against people like these. That judge is where most document work ends up, and it is also the easiest checker to be fooled by.

### The judge that looks 90% right and catches nothing

A judge model fools people because the usual way to test it is one number: how often it agrees with a person. When most of the work is good, that number can look high while the judge does nothing. Take 100 documents, where a person found 90 good and 10 bad:

| | Judge that always says "pass" | Judge that really reads |
|---|---|---|
| Agrees with the person | 90 of 100 | 91 of 100 |
| Passes the good documents | 90 of 90 | 82 of 90 |
| Catches the bad documents | **0 of 10** | **9 of 10** |

The agreement is almost the same, and only one of these judges is worth having. That is why Hamel Husain and Shreya Shankar, who teach teams how to build evals, [say to measure two rates separately](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md): how often the judge passes good work, and how often it catches bad work. Their target is above 90% for both rates, and 80% is the lowest they accept.

To measure the rates, they ask for about 100 examples labeled by someone who knows the field. About half of them should be bad work, because ten bad examples, as in the table, are too few to measure the second rate. They also say that [each judge should check exactly one thing](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md) and answer only pass or fail.

A ready-made judge needs the same test, because its maker has already decided which way it leans. Microsoft publishes the prompt of the judge that checks [whether an agent did its task](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty). One line says: "When uncertain, default to score 1 (pass)." That avoids false alarms, and it is a fair choice. But it may not be your choice, and you only know if you read it.

A missing step can also hide from a judge. An [AWS tutorial](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) builds an agent that estimates costs, and it must look up real prices with a tool. One of the ready-made checks asks whether each tool call was the right one. If the agent skips the lookup and invents a price, there is no tool call to judge, so the check passes. The tutorial's fix is a check that sees the agent's whole turn, tool calls included.

Judges have two more problems, a preference for the first answer shown and a change of behavior over time, and [From Production to Scale](https://locchh.github.io/chlog/blog/from_production_to_scale/) covers both.

**So never ask only whether the checker passes good work. Give it bad work, and see if it notices.**

## How many runs make an answer

Now suppose the checker is right. It still judges only the run it sees, and a model does not do the same thing twice. τ-bench measures this by giving an agent the same task several times, and counting the tasks it passes every time.

These are the results for GPT-4o, an older model, on the shop-support tasks in the [first version of the test](https://github.com/sierra-research/tau-bench). The authors have also fixed some of these tasks since then. So do not look at the level, look at the direction.

| Runs of each task | Tasks passed in every one of those runs |
|---|---|
| 1 | 60% |
| 2 | 49% |
| 3 | 43% |
| 4 | 38% |

"60%" and "38%" describe the same agent on the same tasks. Both are honest, but they answer different questions. One customer has about a 60% chance of a right result. But only 38% of the tasks went right four times in a row. So a team that reports only the first number hides that 62% of the tasks failed at least once in four tries.

A comparison of two models has the same problem twice, because both of them vary. In [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), one task scored 100 points in one run and 36 in another, on the same model. If many tasks swing like that, a gap of three passed tasks, like 81 and 84, can be luck.

There is a cheap way to see more with the same runs. Give both models the same tasks, and compare them task by task instead of comparing two averages. A hard task is hard for both, so its difficulty cancels out. Anthropic [recommends this](https://www.anthropic.com/research/statistical-approach-to-model-evals), together with showing the margin of error beside every score.

So two runs per case, as in row 9 of the criteria table, are the minimum. They show that results vary, but they cannot prove a small gap. **One run tells you what an agent can do. Repeated runs tell you what it will do.**

### A launch page read with four questions

There are now four questions to ask about any score. What checked it? What is left to trust? Does the checker catch bad work? How many runs were there? Most people meet scores on the page that announces a new model, so that is a fair place to try them:

<div class="example">

**Example · Reading one launch page**

On 21 December 2026, Anthropic released Claude Opus 5.6 with [a page of results](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) against its older models and its rivals.

- **What checked it?** The page names each benchmark, but mostly does not explain how it is graded. A longer technical report, the system card, is linked for that.
- **What is left to trust?** The setting, for one. Unless noted otherwise, each score uses the highest effort setting reported for that model. Effort is how much the model works before it answers. More effort usually costs more, so this may not be the setting you will pay for.
- **Does the checker catch bad work?** For the benchmarks, the page does not say.
- **How many runs were there?** The benchmark table does not say, and it shows no margin of error. Two safety charts on the same page do show one.

The page does show some bad news, which is a good sign. On a test of business workflows, a Google model scores 71.0% and Opus 5.6 scores 63.0%.

One customer also reports the bad side with the good. Wakefield, which uses these models to find security holes in code, says Opus 5.6 found 75.4% of the holes already known to be there, against 46% for Opus 5.5, the model before it. It says Opus 5.6 raised more false alarms too.

</div>

So the page is useful, but it leaves the reader with homework. That is normal for a launch page, and it is why its table cannot make the decision for you. You need your own test, and there is more than one kind.

## Which method answers which question

Criteria, cases, a checker, and repeated runs are the parts. A method is one way to put them together, and each method answers one question. So choose by the question, never because a tool offers the feature.

I count seventeen useful methods. Most of them belong to a moment in the life of a change. Their runs also come in two sizes. A **small run** uses a few cases of each kind. A **full run** uses every case, several times, with the judge and a human sample. In the diagram, a big change is one that needs a full run.

```mermaid
flowchart LR
    A["Any change"] --> B["Basic checks"]
    B -->|"a score drops"| C["Find the cause"]
    C -->|"fix"| B
    B -->|"scores hold"| D{"Is it a<br/>big change?"}
    D -->|"Yes"| E["Stress tests"]
    D -->|"No"| F["Real traffic"]
    E --> F
    F -->|"new failures<br/>become new cases"| B
```

The next five parts take these moments one by one, and name the question each one answers.

### Before release: is it good enough?

These four are the base, and the first two run all the time.

| # | Method | What it answers | How | When |
|---|---|---|---|---|
| 1 | **Unit tests and script checks** | Is anything broken? | Code tests, format, schema, lint | Every commit |
| 2 | **Golden dataset** | Is it worse than the **baseline**, the last accepted version? | Fixed cases plus the answer key | Every change, with a few cases or all of them |
| 3 | **Offline A/B** | Which version is better? | Same cases, two versions, and the judge sees them in both orders | Choosing a model, a prompt, or a **skill** (saved instructions for one kind of task) |
| 4 | **Replay** | Does it work on real past work? | Rerun old sessions, compare with the version people accepted | Building the dataset, big changes |

"Offline" means that no real user sees the result. Replay deserves more use than it gets, because it needs no invented cases: the version people accepted last month already holds the facts for an answer key.

### When a score drops: what caused it?

The base tells you that something got worse, but not what. Three methods help you find the cause, and the last two are also useful when nothing is wrong.

| # | Method | What it answers | How | When |
|---|---|---|---|---|
| 5 | **Step-level eval** | Which step failed? | Score reading, planning, writing, and self-review separately | A score drops |
| 6 | **Transcript eval** | Did it work the right way? | Compare the transcript with the expected steps | Every eval run |
| 7 | **Ablation** | Is this part worth its cost? | Remove one rule, tool, or loop, and compare scores | Cutting cost or simplifying |

Ablation is the one that makes a system smaller. Every fix adds a rule, and without a test nobody dares to remove one.

### Under stress: what breaks it?

A normal case shows that the agent can work. It does not show how the agent fails, so four methods try to break it on purpose. They come with a big change, except fault injection, which follows any change to the code, tools, or environment around the model.

| # | Method | What it answers | How | When |
|---|---|---|---|---|
| 8 | **Metamorphic test** | Is it stable? | Reword or reorder the input: the facts should stay the same | Full run |
| 9 | **Adversarial test** | Can it be tricked? | Hidden instructions, specs that contradict themselves or miss parts | Full run |
| 10 | **Fault injection** | Does it fail safely? | Tool timeout, empty file, network error | Agent code, tool, or environment change |
| 11 | **Chain test** | Do errors grow between agents? | Basic design → detailed design → review → code | Big release |

The chain test is needed when one agent feeds the next. A small error in the basic design looks correct to every agent after it, because each one checks its work against its own input.

### Behind the score: can the judge be trusted?

Many of the methods so far need a judge. So two methods test the judge itself, and they stand outside the diagram because they are about the checker, not the change.

| # | Method | What it answers | How | When |
|---|---|---|---|---|
| 12 | **Seeded defects** | Does the judge or review agent catch errors? | Add known bugs to a good output, count how many are found | A new judge or review agent |
| 13 | **Blind human comparison** | Do experts agree with the score? | An expert picks between two outputs without labels | Full run, on a sample |

Seeded defects also solve the problem of the review agent, whose missed bugs nobody sees. You planted the bugs, so you know how many there are.

### On real traffic: does it hold up?

An offline test knows only the cases someone collected. The last four methods meet the ones nobody thought of.

| # | Method | What it answers | How | When |
|---|---|---|---|---|
| 14 | **Shadow run** | Does it hold up on new real inputs? | The new version runs silently beside the old one | Before a big release goes live |
| 15 | **Canary** | Do real users have problems? | Release to a few users first | First days of a release |
| 16 | **Online A/B** | Which version needs less human fixing? | Split real users between two versions | Only with enough traffic |
| 17 | **Production monitoring** | Is quality drifting? | Track human edits, failures, and cost | Always |

Microsoft's course on agents [describes the same circle](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md): evaluate offline, deploy, watch online, collect the new failures, add them to the offline set, improve the agent, and repeat. The failures you add are what keep the golden dataset honest.

**You do not need seventeen methods. You need the one that answers today's question**, and today's question usually starts with something that changed.

## How much to rerun when something changes

Some part of an agent is always changing, and testing everything each time is slow and expensive. That is why there are two sizes. A small run catches big breaks, but it cannot prove a small gain or loss. The layer that changed decides which size you need:

| # | Layer | What can change | What to rerun |
|---|---|---|---|
| 1 | **Model** | Provider, version, silent updates by the provider | Full run |
| 2 | **Model settings** | Effort, output limit, context size | Full run |
| 3 | **Gateway**, the service that passes requests to the model | Routing, model names, caching | Small run |
| 4 | **Harness: runtime** | The agent program or SDK | Small run |
| 5 | **Harness: agent code** | Hooks, permissions, loops, sub-agents, context handling, output processing | Unit tests, then a small run |
| 6 | **Harness: tools** | Tools, tool servers, scripts | Unit tests, then a small run |
| 7 | **Harness: instructions** | System prompt, instruction files, sub-agent prompts | Small run |
| 8 | **Harness: skills** | Rules, templates, examples, checklists | Small run. Update the answer key first if the expected output changed |
| 9 | **Harness: memory and state** | Saved memory, resumed sessions, shortened context | Small run, with long conversations and resumed sessions |
| 10 | **Environment** | Operating system, container, dependencies, network, access rights | Unit tests, then a small run |
| 11 | **Knowledge** | Knowledge base, glossary, shared standards | Small run. Update the answer key first if the facts changed |
| 12 | **Input** | Task type, source files, size, format, user messages, output of an earlier agent | Add a case with its answer key, then a small run |
| 13 | **The eval itself** | Judge model, judge prompt, answer key, scoring scripts | Score the saved outputs again, compare with human scores, set a new baseline |

Only the first two layers always need a full run, because nothing tells you in advance which answers a new model will change. Layer 1 also hides a trap: a provider can update a model without a word, so nobody on your team changed anything and the score still moves. A small run on a fixed schedule can notice a large move like that, and then the full run follows.

Layers 5, 6, and 10 need one thing more than the table says: fault injection, because that code has to handle a slow tool or an empty file.

Layer 13 is easy to forget, because it does not look like a change to the agent. A new judge gives new scores for the same old documents. It needs no new agent run, but older scores stop being comparable until you score those saved outputs again.

**So change one layer at a time. If the judge and the model change in the same week, nobody can say which one moved the score.**

## Which checks run at which stage

Knowing what to rerun leaves the question of where. A check that runs on a laptop in one minute gets used, and a check that takes a day does not. So the cheap checks go first, on the laptop. The pipeline then repeats the quickest one in the real container, and real users come last.

The table shows one possible setup, and a few words need explaining first. **CI/CD** is the automatic pipeline that builds and tests every change. A **smoke test** is smaller than a small run: it shows that the agent runs, not that it is right. A small run or a full run means stages 2 and 3, with a few cases or all of them. Unit tests run on every commit, so they are not shown.

✅ means the check is used and ❌ means it is not. In the Model column, ⚠️ means the check says only a little about the model itself, because the agent around it also shapes the result. The two ✅ there say how the model is judged: in stage 2 through plain questions, which need almost no harness, and in stage 6 through every agent that uses it.

| Stage | The question | Model | Answers questions | Writes documents | Reviews merge requests | Writes code |
|---|---|---|---|---|---|---|
| **1. Local**: smoke test | Does it run? | ⚠️ | ✅ | ✅ | ✅ | ❌ |
| **2. Local**: golden dataset, exact answers | Is it correct? | ✅ through questions | ✅ | ❌ | ❌ | ❌ |
| **3. Local**: offline A/B with a judge model | Is it better than the old version? | ⚠️ | ✅ | ✅ | ✅ | ❌ |
| **4. CI/CD**: the same smoke test again | Does it run in the real container? | ⚠️ | ✅ | ✅ | ✅ | ❌ |
| **5. CI/CD**: automatic gates and merge request review | Is this code good enough to merge? | ❌ | ❌ | ❌ | ❌ | ✅ |
| **6. Production**: human feedback | Does it work for real users? | ✅ through the agents | ✅ | ✅ | ✅ | ✅ |

Two parts of the table can surprise you. In stage 2, documents and reviews show ❌ because they have no exact answer to match. Their golden cases are still used, but in stage 3, where a judge scores them against a fact checklist.

The other surprise is the code column, which is nearly empty. Generated code already meets a strict checker: the build, the tests, and a reviewer. So the daily checks look at every code change, not at the agent that wrote it. The price is that nobody sees the agent itself getting worse, except through stage 6.

So when that agent itself changes, it still needs its own run on golden tasks with tests, as SWE-bench has: a small run for a new prompt or skill, a full run for a new model.

**Put each check at the cheapest stage that can answer its question.** What remains is the most expensive question of all: should we change the model?

## How one full comparison works

A new model is layer 1, so it needs the full run. This is the test the team with 81 and 84 should have run, and its setup has six parts:

- **Data:** choose cases of every kind, from normal to safety.
- **Answer key:** write a fact checklist per case, checked by an expert.
- **Freeze:** keep the skills, inputs, effort, and simulated user the same for every model, and hide the answers.
- **Run:** every model on every case, at least twice, each time from a clean session.
- **Score:** code checks first, then the judge model, then a blind sample for the expert.
- **Report:** one table per agent, with one of three verdicts: switch, keep, or no proven difference.

The diagram shows how one comparison moves through that setup. Follow the arrow from step 8 back to step 6b: when people and the judge disagree, the judge gets fixed before anyone reads the scores.

```mermaid
flowchart TB
  subgraph RUN["Run each model"]
    direction LR
    G["1. Golden set<br/>input, task,<br/>expected"] --> O["2. Orchestrator<br/>loops over cases,<br/>plays the user"]
    M(["Model<br/>A / B / C"]) --> O
    O --> A["3. Agent<br/>same skills,<br/>2+ runs each"]
    A --> S["4. Save<br/>output, transcript,<br/>usage"]
  end
  subgraph SCORE["Score and decide"]
    direction LR
    X["5. Extract the parts<br/>to compare"] --> J["6b. Judge model<br/>fixed version,<br/>checks the facts"]
    J --> C["7. Score<br/>per model"]
    X --> E["6a. Exact match<br/>choices, names,<br/>format"]
    E --> C
    C --> H{"8. Human checks<br/>a random 10-20%<br/>of outputs"}
    H -->|"disagree:<br/>fix the judge"| J
    H -->|"agree"| R["9. Report<br/>switch / keep / no<br/>proven difference"]
    R -->|"switch"| T["10. Try with<br/>a few users"]
    T -->|"good"| Z["11. Switch<br/>everyone"]
  end
  RUN --> SCORE
```

For the next model, only the model changes, and steps 2 to 9 run again. The golden set stays the same. So the first comparison costs the most, because you must also build the cases and the answer keys. Later ones cost only the runs and the checking.

The rule for the verdict comes from the earlier sections. Switch only if the new model passes every must-pass criterion, and wins case by case by more than the margin of error. If it fails a must-pass criterion, or loses by more than that margin, keep the old one. Anything else is "no proven difference".

That third verdict is a real result. Cost may then break the tie, and if the new model is not clearly cheaper, you save yourself a migration.

But whatever the verdict says, read some transcripts before you believe it. Anthropic's guide says you will not know whether your checkers work unless you do, and the "96.12" mistake is the kind you find by reading.

**A comparison is ready when it can say "no".** If your setup could never tell you to keep the old model, it is a ceremony, not a test.

## What to borrow from others

A setup that can say "no" takes work the first time, but nobody has to invent it alone. People test models with very different budgets, from one developer to a frontier lab. Each group has one habit worth taking:

| Who | What they do | What to borrow |
|---|---|---|
| **One developer** | Simon Willison has given many models the same prompt: "[Generate an SVG of a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle)" | Keep one task you know very well. It is a first look, not a verdict |
| **Independent teachers** | Husain and Shankar test the judge before they trust it | Two rates, never one agreement number |
| **Researchers** | Princeton's [agent leaderboard](https://github.com/princeton-pli/hal-harness) ran many agents through one shared test system. The team has since moved its focus to agent reliability | The same test setup for everything you compare |
| **Cloud companies** | Microsoft and AWS offer ready-made checks, from [relevance to hidden attacks](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) | A fast start, after you have read what each check really asks |
| **OpenAI** | Lean for math, blind experts for office work, and audits of public tests | Stop using a test when it breaks, even a famous one |
| **Anthropic** | Fixes tests by reading transcripts, and compares models task by task | Look at the failures before you look at the score |

One more habit comes from a customer, not a lab. On the Opus 5.6 launch page, an engineering director at Klarna says they replayed nine past investigations with Opus 5.6, all of them about real production systems. The director adds that each run was blind, but does not say what was hidden. Opus 5.6 beat Opus 5.5 on all nine.

This is weak evidence: nine cases, quoted on the seller's own page, with no word on who judged. But the method is strong. It is replay, method 4, on the team's own work, and any team can do the same.

## The first step to take this week

Replaying your own work needs no lab, and it does not need sixteen criteria on the first day. It does need the right order. Most of the failures in this post start the same way: people test the model first and trust the checker by default. So turn that around, and grow from there:

- **This week:** test the check you already have.
- **Then:** collect 20 finished cases where you know the right result, and write their answer keys.
- **Later:** add a judge model, but only with about 100 labeled examples to test it on. A small gap between two models needs more cases too: with 20 of them, one case is already five points.

The first of these fits in one afternoon. Take one finished piece of work that you know is good. Make a copy and break it in one place: remove a required fact, change a number, or add something nobody asked for. Then run both through the check you use today.

If the broken copy passes, you have found something no benchmark could tell you. And the team with 81 and 84 now has a better question for its meeting. Not "do we switch?", but **"would our eval notice if the new model were worse?"**

## References

**From the labs and cloud companies**

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (Anthropic, January 2026): what a harness is, the CORE-Bench story, the flight-booking example, capability and regression evals, and the advice to start with 20 to 50 tasks.
- [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals) (Anthropic, November 2024): five habits for honest scores, including margins of error and comparing models question by question.
- [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (Anthropic, December 2026): the launch page read in the example, including the Wakefield and Klarna quotes.
- [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) (Anthropic): which models need 30-day retention, and who qualifies for an exception.
- [OpenAI's math repository](https://github.com/openai/math): how the 4,000 problems were run, how much is formalized in Lean, and a [history file](https://github.com/openai/math/blob/main/history.md) that records the withdrawn papers.
- [Prime Gaps at Most 186](https://github.com/openai/PrimeGaps186) (OpenAI): a Lean proof that lists the three inputs it assumes.
- [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) and [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) (OpenAI, February and July 2026): the audits of two public coding tests.
- [GDPval](https://openai.com/index/gdpval/) (OpenAI): experts from 44 occupations compare AI work and human work without knowing which is which.
- [AI Agents in Production](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) (Microsoft): offline and online evaluation, and the loop that joins them.
- [Azure AI Evaluation](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) (Microsoft): the list of ready-made checks, and the full [prompt of the task judge](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty).
- [Evaluate Your Agent](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) (AWS samples): the cost-estimating agent, and why a check on tool calls cannot see a missing one.

**From researchers and independent engineers**

- [Comparator](https://github.com/leanprover/comparator) (Lean project): what a Lean check guarantees, and the conditions it depends on.
- [CORE-Bench](https://github.com/siegelz/core-bench): 270 tasks from 90 papers that ask an agent to reproduce published results.
- [τ-bench, first version](https://github.com/sierra-research/tau-bench), and [how the current version scores a task](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) (Sierra): the repeated-run table, and why any path to the right end state counts.
- [HAL, the Holistic Agent Leaderboard](https://github.com/princeton-pli/hal-harness) (Princeton): one shared test system for several agent benchmarks, now archived.
- [Validate Evaluator](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) and [Write Judge Prompt](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md) (Shreya Shankar and Hamel Husain): how to write a judge model for one failure, and how to test it against human labels.
- [Pelicans on a bicycle](https://github.com/simonw/pelican-bicycle) (Simon Willison): one prompt, and the drawing each model made for it.
