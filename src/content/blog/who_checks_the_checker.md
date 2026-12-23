---
title: "Who Checks the Checker?"
description: "How AI labs, cloud companies, researchers, and independent engineers test models and agents, and why you should test your checker before you test a model"
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
---

A team can choose between two AI models for the same job. They run both on the same set of test tasks. The old model passes 81 of 100 tasks, and the new one passes 84. The meeting is short: switch. **But what gave those scores, and who checked that it was right?**

Three more tasks can come from a better model. They can also come from a test that marks right answers as wrong, or from one lucky run. The score alone does not say which.

This post looks at how AI labs, cloud companies, researchers, and independent engineers test models and **agents** (models that use tools to finish a task in several steps). Their budgets are very different, but the careful ones share one habit. They pick the **checker** that leaves the least to opinion, and then they check the checker. A checker here is anything that decides whether a result passes: a script, another model, or a person.

So "which model is better?" is the second question. The first one is "what checked it?"

## The same model can score 42 and then 95

The checker comes first because a score can move a long way while the model stays the same. Anthropic [tells this story about its own model](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). It ran Claude Opus 4.5 on [CORE-Bench](https://github.com/siegelz/core-bench), a test where an agent must rerun the code behind published research papers and answer questions about the results. The first score was 42%.

Then a researcher looked at the failures and found several problems in the test itself:

| What was wrong with the test | Why the score dropped |
|---|---|
| Grading was too rigid | "96.12" was marked wrong because the checker expected "96.124991…" |
| Some task descriptions were unclear | The agent could not know what was wanted |
| Some tasks had random results | Nobody could reproduce the expected answer exactly |

After the bugs were fixed, and the agent got a less restrictive setup to work in, the same model scored 95%. So the first score was 53 points too low, and the model was not the reason. The test and the setup around it were.

Famous public tests have the same problem. SWE-bench Verified asks a model to fix real bugs from open-source projects, then runs tests on the fix. OpenAI [stopped reporting it in February 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).

It had audited 138 problems that one of its models did not solve reliably, and 59.4% of those 138 (about 82 problems) had serious faults. That is the share among the hard cases it picked, not in the whole test. In some of them, the checks rejected fixes that worked. OpenAI also found signs that models had already seen the problems during training.

It recommended a newer test, SWE-bench Pro, in its place. In July 2026 it [took that advice back](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), because it estimated that about 30% of all the tasks in the new test were broken too.

**A score never measures the model alone. It measures the model, the setup, and the checker together.** So before trusting a score, you need to know how far you can trust the checker. The best place to start is the checker with the least room for opinion.

## The best checker still leaves something to trust

That checker lives in mathematics. **Lean** is a program that reads a proof written as code, and accepts it only if every step follows from the one before. It has no opinion, and it cannot be impressed by good writing.

OpenAI uses it on research math. Its models had become too good for its older math tests, so it [gave an internal model about 4,000 problems](https://github.com/openai/math), aimed at open research questions. It then published 756 papers. Of the main results in them, about 42% have a Lean proof so far.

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

The second question in the diagram matters as much as the first. A tool called [Comparator](https://github.com/leanprover/comparator), now part of Lean itself, asks it. It confirms that the model proved the exact statement it was given, and used only the assumptions it was allowed.

The papers without a Lean proof still depend on people finding the mistakes. OpenAI itself warns that "some of the unformalized results could have issues" (unformalized means without a Lean proof). The risk is real. It released the collection on 6 October 2026, and an [update dated the next day](https://github.com/openai/math/blob/main/history.md) withdrew three papers, because a sign error in one of them also broke the other two. Catching a step that does not follow is exactly Lean's job.

But Lean proves only what the statement says. If the statement is wrong or too weak, the proof is perfect and useless. Assumptions matter in the same way. OpenAI's Lean proof about [gaps between prime numbers](https://github.com/openai/PrimeGaps186) takes three inputs as given instead of proving them in Lean, and its README says so openly.

**Even a perfect checker does not remove trust. It moves the trust to the question you asked.** And most work has no perfect checker at all.

## Below a proof, every checker leaves more to trust

A design document, a support reply, or a market report cannot be written as a proof. So the checker has to be something weaker, and the rule is to step down only as far as the work forces you. [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/) describes three of these steps: code, then a judge model, then a person.

The table below adds two more, and orders them from fixed rules at the top to human opinion at the bottom. Read the last column. It says what is left for you to check yourself.

| Checker | Who uses it | What you still have to trust |
|---|---|---|
| **A proof checker** | OpenAI, for research math | The statement is the right one |
| **Code**: tests, formats, exact values | CORE-Bench and SWE-bench | The test accepts every right answer, and the model has not seen it before |
| **The end state**: what is really there when the agent stops | [τ-bench](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md), which tests customer-service agents and compares the database afterwards with the expected one | Every run started clean |
| **A judge model**: a second model that grades the first | Many teams, and cloud tools such as AWS's AgentCore Evaluations | The judge agrees with people |
| **Experts comparing blind**: they do not know who made which piece | OpenAI's [GDPval](https://openai.com/index/gdpval/), where professionals compare AI work with human work from their own occupation | They are the right experts, and nothing gave the author away |

The end-state row is easy to skip. An agent can write "Your flight has been booked" when no booking exists. So the check should look for the booking in the database, not for the sentence.

The end state also means little if the start was not clean. Anthropic saw Claude gain an unfair advantage on some tasks by reading the git history, the saved record of file changes, from earlier runs. The checker was fine, but the answer was lying in the room.

The bottom row is last because it depends on opinion, and it is slow and expensive. But it is not the weakest: the judge model above it is measured against people like these. That judge is where most teams end up, and it is also the easiest checker to be fooled by.

## A judge that always says yes looks 90% right

A judge model fools people because the usual way to test it is one number: how often it agrees with a person. When most of the work is good, that number can look high while the judge does nothing.

Take 100 documents, where a person found 90 good and 10 bad. The table compares a judge that says "pass" to everything with one that really reads.

| | Judge that always says "pass" | Judge that really reads |
|---|---|---|
| Agrees with the person | 90 of 100 | 91 of 100 |
| Passes the good documents | 90 of 90 | 82 of 90 |
| Catches the bad documents | **0 of 10** | **9 of 10** |

The agreement is almost the same, and only one of these judges is worth having. That is why Hamel Husain and Shreya Shankar, who teach teams how to build these tests, [say to measure two rates separately](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md): how often the judge passes good work, and how often it catches bad work.

Their target is above 90% for both rates, and 80% is the lowest they accept. The second judge is close to that target: it passes 91% of the good documents (82 of 90) and catches 90% of the bad ones (9 of 10).

To measure the rates, they ask for about 100 examples labeled by someone who knows the field. About half of them should be bad work, because ten bad examples, as in the table, are too few to measure the second rate.

The same trap also hides in silence. An [AWS tutorial](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) builds an agent that estimates costs, and it must look up real prices with a tool. One of the ready-made checks asks whether each tool call was the right one. If the agent skips the lookup and invents a price, there is no tool call to judge, so the check passes.

The tutorial's fix is a check that sees the agent's whole turn, tool calls included, and asks whether the lookup happened at all.

Judges have two more problems, a preference for the first answer shown and a change of behavior over time, and [From Production to Scale](https://locchh.github.io/chlog/blog/from_production_to_scale/) covers both.

**So never ask only whether the checker passes good work. Give it bad work, and see if it notices.**

## Passing once is not passing every time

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

**One run tells you what an agent can do. Repeated runs tell you what it will do.**

## A launch page answers only some questions about its scores

So there are now four questions to ask about any score. What checked it? What is left to trust? Does the checker catch bad work? How many runs were there? The place where most people meet a score is the page that announces a new model, so that is a fair place to try them:

<div class="example">

**Example · Reading one launch page**

On 21 December 2026, Anthropic released Claude Opus 5.6 with [a page of results](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) against its older models and its rivals.

- **What checked it?** The page names each benchmark, but mostly does not explain how it is graded. A longer technical report, the system card, is linked for that.
- **What is left to trust?** The setting, for one. Unless noted otherwise, each score uses the highest effort setting reported for that model. Effort controls how much a model works before it answers. More effort usually costs more, so this may not be the setting you will pay for.
- **Does the checker catch bad work?** For the benchmarks, the page does not say.
- **How many runs were there?** The benchmark table does not say, and it shows no margin of error. Two safety charts on the same page do show one.

The page does show some bad news, which is a good sign. On a test of business workflows, a Google model scores 71.0% and Opus 5.6 scores 63.0%.

One customer also reports the bad side with the good. Wakefield, which uses these models to find security holes in code, says Opus 5.6 found 75.4% of the holes already known to be there, against 46% for Opus 5.5, the model before it. It says Opus 5.6 raised more false alarms too.

</div>

So the page is useful, but it leaves the reader with homework. That is normal for a launch page, and it is why a table of benchmarks cannot make the decision for you.

The line most worth copying is not in the table. An engineering director at Klarna replayed nine past investigations with Opus 5.6, all of them about real production systems. The director says each run was blind, but not what was hidden. Opus 5.6 beat Opus 5.5 on all nine.

This is weak evidence: nine cases, quoted on the seller's own page, with no word on who judged. But the method is strong, because the cases were the team's own work, and any team can do the same.

## Test the checker before you test the model

Replaying your own work needs no lab and no large budget. It does need the right order, because most of the failures above start the same way: people test the model first and trust the checker by default. The diagram turns that around.

```mermaid
flowchart TD
    A["Collect 20 finished cases<br/>where you know the right result"] --> B["Give the checker good work,<br/>and work broken on purpose"]
    B --> C{"Does it pass the good<br/>and fail the broken?"}
    C -->|"No"| D["Fix the checker"]
    D --> B
    C -->|"Yes"| E["Run both models on the same cases,<br/>several times, each from a clean start"]
    E --> F["Compare case by case,<br/>and read the runs where they differ"]
    F --> G{"Does the gap hold<br/>across repeated runs?"}
    G -->|"Yes"| H["Choose the better model"]
    G -->|"No"| I["No proven difference:<br/>keep what you have"]
    class C,G check
    classDef check fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

Two parts of it are easy to skip. The first is reading the runs. Anthropic's guide to testing agents, the source of the CORE-Bench story, says you will not know whether your graders work unless you read the transcripts, the full records of what the agent did. The "96.12" mistake is the kind you find by reading. The second is the last box. "No proven difference" is a real result, and it saves you a migration.

Twenty cases are enough to begin, and the same guide suggests 20 to 50 simple tasks taken from real failures. Two things need more. A judge model needs about 100 labeled examples, as above. And a small gap needs more cases: with 20 of them, one case is already five points.

The first step is smaller still, and it fits in one afternoon this week. Take one finished piece of work that you know is good. Make a copy and break it in one place: remove a required fact, change a number, or add something nobody asked for. Then run both through the check you use today.

If the broken copy passes, you have found something no benchmark table could tell you. And the team with 81 and 84 passes now has a better question for its meeting. Not "do we switch?", but **"would our checker notice if the new model were worse?"**

## References

**From the labs and cloud companies**

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (Anthropic, January 2026): the CORE-Bench story, the flight-booking example, the git history problem, and the advice to start with 20 to 50 tasks.
- [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals) (Anthropic, November 2024): five habits for honest scores, including margins of error and comparing models question by question.
- [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (Anthropic, December 2026): the launch page read in the example, including the Wakefield and Klarna quotes.
- [OpenAI's math repository](https://github.com/openai/math): how the 4,000 problems were run, how much is formalized in Lean, and a [history file](https://github.com/openai/math/blob/main/history.md) that records the withdrawn papers.
- [Prime Gaps at Most 186](https://github.com/openai/PrimeGaps186) (OpenAI): a Lean proof that lists the three inputs it assumes.
- [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) and [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) (OpenAI, February and July 2026): the audits of two public coding tests.
- [GDPval](https://openai.com/index/gdpval/) (OpenAI): experts from 44 occupations compare AI work and human work without knowing which is which.
- [Evaluate Your Agent](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) (AWS samples): the cost-estimating agent, and why a check on tool calls cannot see a missing one.

**From researchers and independent engineers**

- [Comparator](https://github.com/leanprover/comparator) (Lean project): what a Lean check guarantees, and the conditions it depends on.
- [CORE-Bench](https://github.com/siegelz/core-bench): 270 tasks from 90 papers that ask an agent to reproduce published results.
- [τ-bench, first version](https://github.com/sierra-research/tau-bench), and [how the current version scores a task](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) (Sierra): the repeated-run table, and why any path to the right end state counts.
- [Validate Evaluator](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) (Shreya Shankar and Hamel Husain): a step-by-step way to test a judge model against human labels.
