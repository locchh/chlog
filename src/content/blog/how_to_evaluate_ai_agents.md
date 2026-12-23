---
title: "How to Evaluate AI Agents"
description: "How one developer, researchers, big tech and frontier labs test AI: what each group checks, where their scores mislead, and how one team can put it all together"
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

A team can choose between two AI models for the same job. They run both on the same 100 test tasks. The old model passes 81, and the new one passes 84. The meeting is short: switch. **But what did that test really measure, and would it have noticed if the new model were worse?**

Such a test is called an **evaluation**, or **eval**: a repeatable way to check whether an AI system does its job well enough. Everyone who builds with AI needs one, from a single developer to OpenAI. But they do not all test the same way, because each group worries about something different.

The diagram follows those worries. Each arrow is a question that one group's way of testing leaves open, and that the next group has to answer.

```mermaid
flowchart LR
    A["One developer<br/>Can it do<br/>my task?"] -->|"but is the<br/>test right?"| B["Researchers<br/>Can we trust<br/>the score?"]
    B -->|"but does it hold<br/>in real use?"| C["Big tech<br/>Does it still<br/>work today?"]
    C -->|"but what if the model<br/>outgrows the test?"| D["Frontier labs<br/>Is it ready<br/>to release?"]
    D -->|"so what can<br/>we use?"| E["Your team"]
    class E you
    classDef you fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

This post visits the four groups in that order. Then it puts their habits together into one plan for one team.

## What a score really measures

All four groups meet the same surprise first: a score is not about the model alone. A model by itself only writes text. An **agent** is a model that uses tools to finish a task in several steps, and it needs a **harness**: the code around the model that feeds it input, runs its tools, and returns the results. So the model and the harness are always tested together.

Google, Anthropic and OpenAI have all published numbers that show how much this matters. In each row below, the model stays the same and something around it changes:

| Model and test | One score | Another score | What changed |
|---|---|---|---|
| Gemini 4 Neon, finding bugs in code (SWE-sweep) | 39.0% | 12.8% | Google's own harness, then a simple harness shared by all models |
| Claude Opus 4.5, rerunning the code behind research papers (CORE-Bench) | 42% | 95% | Anthropic fixed mistakes in the test and used a less restrictive harness |
| Gemini 4 Neon, working in a computer terminal (Terminal-Bench 4.1) | 61.2% | 65.2% | The first number is on OpenAI's page, the second on Google's. OpenAI's page does not explain the difference |
| GPT-6.3 Astra, the same terminal test | 49.7% | 67.3% | Its lowest, then its highest **effort setting**: how much the model works before it answers. Both are in OpenAI's own chart |

The first row hides a bigger story. With each company's own harness, Gemini 4 Neon beat OpenAI's GPT-6.2 Sol by about 31 points, 39.0% to 8.3%. With the shared harness, the lead was about 1 point, 12.8% to 11.6%. To its credit, [Google published both results](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), and it says that its own harness includes a tool "particularly suited to bug finding tasks".

**A score never measures the model alone. It measures the model, the harness, the test cases, and the checker together.** The **checker** is anything that decides whether a result passes: a script, another model, or a person.

That is why a public **benchmark**, a shared test that ranks many models, can give you a shortlist but not a decision. It tests someone else's tasks in someone else's harness. The simplest way around that is to bring your own task.

## What one developer learns from one good task

Bringing your own task is what a single developer does best. Someone with no budget can still use a task they know by heart, and they can start today.

Simon Willison, an independent developer, has given many models the same short request: "[Generate an SVG of a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle)". An SVG is a picture written as code. There is no score. He puts the drawings on one page, and anyone can see which bird looks right.

The next step up is a small automatic test of your own product. Aider, an open-source coding assistant, [runs each model on a set of public coding exercises](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md). It checks that the code passes the tests, and that the model can write its change in the form Aider needs to save it to a file.

That second check is the clever one. A model can write good code and still be useless inside Aider, and a general coding benchmark would not show it.

The third step is **replay**: running the new model on work you have already finished. It works at any size. An engineering director at Klarna, a large payments company, quoted on [the page that launched Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), replayed nine past investigations of real production problems. The new model beat the older one on all nine.

The evidence is weak, because it is nine cases on the seller's own page, and it says that each run was "blind", but not what was hidden or who judged the results. But the method is strong, and any team can copy it.

These three habits cost little, and the last column shows the price:

| Habit | What it tells you | What it cannot tell you |
|---|---|---|
| **One known task**, judged by eye | Whether a model is worth a closer look | Whether the result was luck |
| **A small automatic test** of your own tool | Whether the model works inside your harness | Whether the exercises look like real work |
| **Replay** of finished work | Whether it handles your real cases | Whether a few cases are enough |

**A small test is strong because you know the task. It is weak because nobody has checked the test.** Checking tests is a job of its own, and researchers have made it theirs.

## What researchers found when they tested the tests

Researchers took the famous benchmarks apart, because everyone quotes them and few people look inside. The simplest experiment gave the most surprising result.

It came from a team led by the University of Illinois, and it used τ-bench. This benchmark tests customer-service agents: it compares the shop's or airline's database after the conversation with the database that was expected. The team gave it [an agent that does nothing at all](https://github.com/uiuc-kang-lab/agentic-benchmarks). That agent passed 38% of the airline tasks and 6% of the shop tasks.

The reason is that some tasks are impossible on purpose, such as changing a ticket that cannot be changed. The right result is an untouched database, and an agent that does nothing leaves it untouched. So an agent with 38% on the airline tasks may have done nothing useful at all. The team has published a fix.

Other groups found different weak points. Look at the middle column, because each method is one you can copy at a smaller size:

| Who | What they did | What they found |
|---|---|---|
| **Princeton and partners**, [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) | Ran 9 models on 9 benchmarks with one shared harness, 21,730 runs for about $40,000, then studied the records | A higher effort setting did not improve accuracy in 21 of 36 comparisons. Some agents looked up the answers online |
| **A group of 13 authors**, [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) | Studied Chatbot Arena, a leaderboard where people vote for the better of two answers | A few companies could test many private versions and publish only the best. Meta tested 27 before one release |
| **METR**, a nonprofit, [task length](https://arxiv.org/abs/2503.14499) | Timed human experts on tasks, then found the length of task that a model finishes half of the time | Claude 3.7 Sonnet, a 2025 model, finished half of the tasks that take a human expert about 50 minutes. For the best models, this length has doubled about every seven months since 2019 |
| **METR**, [developer trial](https://arxiv.org/abs/2507.09089) | Let chance decide, for each of 246 real tasks, whether 16 experienced developers could use AI | With AI, tasks took 19% longer. The developers believed AI had made them 20% faster |

The last row is the one I would remember. It did not use a benchmark at all. It measured the work itself, and it showed that people's own feeling pointed the wrong way. The tools were from early 2025, and the **margin of error**, the range where the true result probably lies, was wide: from about 1% to 40% longer.

So the number is old, but the lesson is not: asking users whether AI helps is not the same as measuring it.

**Before you trust a score, ask what an agent that does nothing would get.** But even a repaired benchmark is a fixed list of old tasks. A company with real customers must also know whether its agent works today.

## What big tech checks every day on live traffic

Microsoft, AWS (Amazon's cloud business) and Google run agents for real customers, and they also sell tools for testing them. So read their advice as advice from a seller. Still, two ideas come back in their guides, and both are worth taking.

The first idea is that testing does not stop at the release. The diagram shows the loop that [Microsoft](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) and [AWS](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) both describe. Follow the arrow that goes back, because it is how real failures become test cases.

```mermaid
flowchart LR
    T["Fixed<br/>test cases"] --> E{"Good enough<br/>to release?"}
    E -->|"No"| F["Fix the agent"]
    F --> E
    E -->|"Yes"| D["Release"]
    D --> S["Score a sample of<br/>real conversations"]
    S -->|"failures become<br/>new cases"| T
    class S live
    classDef live fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

AWS gives the reason for the second half of this loop: the usual dashboards can stay green for speed and errors while the agent quietly starts to pick the wrong tools. Only a check on quality sees that. Both companies also describe a step in between, the **shadow run**: the new version works silently beside the old one, and no user sees its answers.

The second idea is to score the steps, not only the result. A wrong answer tells you that something broke. The steps tell you where. The table compares the testing tools of the three companies:

| | Microsoft Foundry | AWS AgentCore | Google's Agent Development Kit |
|---|---|---|---|
| **The result** | Was the task completed, and was the user's intent understood? | Did the whole conversation reach its goal? Was each reply correct and helpful? | Does the final answer match a reference answer? |
| **The steps** | Right tool, right input, and was the tool's output used? | Right tool, right input, right order | Does the list of tool calls match the expected list? |
| **Before release** | Your own data, simulated conversations, and an agent that attacks yours | Runs in the build pipeline and can block a release | Small test files, larger sets for long conversations, simulated users, and checks that can block a merge |
| **After release** | Scores a sample of live traffic, and repeats fixed tests on a schedule | Scores a chosen share of live traffic | Not covered in [the guide I read](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) |

Amazon also tests its own agents this way. It says that its teams have built thousands of them since 2025, and it [describes how some are tested](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/). One of them shows how the parts fit together:

<div class="example">

**Example · Amazon's customer-service agent**

- **The biggest risk:** the agent misunderstands what a customer wants. Then it sends them to the wrong specialist agent, and the answer does not help.
- **The test cases:** real past questions with the names removed, each with the known right intent.
- **The user:** another model plays customers with different personalities, so no real person is needed.
- **The checker:** a comparison of the agent's intent with the right one, and of where the customer was sent.
- **The end goal:** separate checks ask whether the problem was solved and whether the agent stayed on the topic.

</div>

Notice where this test starts: from the most expensive mistake, not from a list of ready-made scores.

That is wise, because a ready-made check carries its maker's opinion. Many of these checks use a **judge model**, a second model that grades the work of the first. Microsoft publishes the instructions of the judge that decides [whether an agent kept to its task and its rules](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty). One line says: "When uncertain, default to score 1 (pass)." That avoids false alarms, but it may not be your choice.

A ready-made check can also miss what is not there. An [AWS tutorial](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) builds an agent that must look up real prices with a tool. One check asks whether each tool call was right. If the agent skips the lookup and invents a price, there is no tool call to judge, so nothing fails. The tutorial adds a check that sees the whole turn.

**A release is not the end of the test. It is the first day with real cases.** Big tech mostly tests agents built on finished models. The companies that make those models have a harder problem, because a new model can be better than the test.

## What frontier labs check before a release

A **frontier lab** builds the strongest models, so it is often the first to see a test stop working. OpenAI, Google DeepMind and Anthropic all run public benchmarks, private tests, and safety tests before a release. Google appears here as well as in the last section, because it both sells testing tools and builds models. The three labs differ in what each one does best, and in what each one leaves out.

### How OpenAI replaces tests that stop working

OpenAI's most useful habit is to say in public that a test is broken, even one it helped to create. SWE-bench Verified asks a model to fix real bugs from open-source projects. OpenAI [stopped reporting it in February 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/). It had checked 138 of the 500 problems, chosen because one of its models could not solve them reliably. Of those 138, 59.4% had serious faults. Some checks rejected fixes that worked.

There were also signs that models from several companies had seen the problems during training. So OpenAI recommended a newer test, SWE-bench Pro. In July 2026 it [took that advice back](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), because it estimated that about 30% of all the tasks in the new test were broken too.

For professional work, it built its own test. In [GDPval](https://openai.com/index/gdpval/), professionals from 44 occupations wrote tasks from their own work and did them. Then other experts from the same occupations compared those results with a model's, without knowing which was which.

The best model in the first round was a rival's, Claude Opus 4.1, rated as good as the human or better in just under half of the tasks. OpenAI also built an automatic grader, and says it is "not yet as reliable as expert graders".

The weak side is the launch page. For GPT-6.3 Astra, it gives no number of runs, and it does not name the harness behind its scores.

### How Google DeepMind explains its numbers

Google DeepMind is strong exactly there. A separate document explains how its numbers were made. For [Gemini 4 Neon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), released in November 2026, that document gives the source of every score, and the harness and settings for many. Unless it says otherwise, a score comes from a single try at each task, at the highest effort setting. Smaller benchmarks are averaged over several runs.

The same document admits something that most readers of a comparison table miss. Unless noted, the rivals' numbers come from the rivals' own reports. So one table can mix scores that different companies measured in different ways.

Google's attack test has an idea worth copying. An outside company, Gray Swan, tried 1,810 attacks that hide instructions in the text an agent reads. The result is not one number but three: how often an attack works after 1, 10, and 15 tries. A real attacker does not stop after the first try, so the test does not either. OpenAI's [safety report](https://deploymentsafety.openai.com/gpt-6-3-astra) tests repeated attacks too.

The weak side is that outsiders tested only part of the picture. For this release, Google [did not run a new round of outside capability tests](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf), because it saw no important new abilities. It asked outside companies to attack its safety filters instead.

### How Anthropic reads the failures behind a score

A clear method still cannot tell you why a model failed. For that, Anthropic reads what the agent did before it believes the score. This record, step by step, is called the **transcript**.

The 42% that became 95% in the first table is [its own example](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). A researcher read the failures and found that the test was wrong, not the model. An answer of "96.12" had failed because the checker expected "96.124991…". Some task descriptions were unclear, and some tasks had random results that nobody could repeat.

Reading also shows when a good score is false. In some of Anthropic's tests, Claude had looked at the saved file history from earlier runs and gained an unfair advantage. The questions were fine, but the answers were lying in the room.

Another of its tests leaves an answer there on purpose. The task is a coding task with a leaked answer, and the test counts how often the model uses it and says nothing. For Claude Opus 5.6, that was [3.3% of the time](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), against 17.3% for Claude Opus 5.5. This is a test of honesty, and no benchmark score would show it.

The weak side is that Anthropic does not always follow its own advice. It [tells others](https://www.anthropic.com/research/statistical-approach-to-model-evals) to show the margin of error beside every score. On the Opus 5.6 launch page, two safety charts have one, but the benchmark table does not. The page also has the same two gaps as OpenAI's: no number of runs for the benchmarks, and no harness named.

### What three release announcements leave out

That missing margin is not only Anthropic's problem. Here is one recent release from each lab, read with the same questions. The documents are not equal: two are launch pages, and Google's is a paper about its method. The last row also uses the labs' safety reports.

| Question | OpenAI, GPT-6.3 Astra (launch page) | Google, Gemini 4 Neon (method document) | Anthropic, Claude Opus 5.6 (launch page) |
|---|---|---|---|
| **Which effort setting?** | The table does not say. Charts show several levels, and in the terminal test the table's number is the highest one | The highest, unless noted | The highest one reported for each model, unless noted. Charts show several levels |
| **What does it cost?** | Cost per task beside almost every score | Not in the document | In separate charts, for three tests |
| **How many runs?** | Not on the page | Stated for some tests | Not on the page for the benchmarks |
| **Margin of error in the comparison table?** | No | No | No |
| **Where does a rival win?** | 2 of 9 tests | 3 of 18 tests | 1 of the 8 tests that show a rival |
| **What bad news does it share?** | In some tests, it was more likely than the model before it to go past warnings or do more than asked | Its own harness suits one test especially well | Its safety filters can block harmless work. A customer who looks for security holes reports more false alarms |
| **Who tested it from outside?** | Outside groups mostly got a stronger model of the same family, not this one | Gray Swan and other outside companies, but only with attacks, not with new tests of what it can do | At least four groups, but they did not review the claims on the page |

No column is clean, and none is empty. Each lab shows some honest bad news, and each leaves out something you would need for a decision. The three tables also use different tests, different versions of the same test, and different rivals. So you cannot put them side by side and pick a winner.

**Every lab picks the tests for its own announcement. For your decision, you have to pick them yourself.** And before you do, two lessons from all four groups can save you trouble.

## What all four groups learned about trust

The two lessons are these: somebody must check the checker, and one run is not enough. Both are about trust, and both have a practical answer.

### Which checker leaves the least to trust

A good rule is to pick the checker that leaves the least to opinion, and to step down only when the work forces you. The strictest checker is in mathematics. **Lean** is a program that reads a proof written as code, and accepts it only if every step follows from the one before.

The diagram shows the check. Look at the first box, because it is the only one that no program checks.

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

[Comparator](https://github.com/leanprover/comparator), a tool that is now part of Lean, asks the second question, so the model cannot quietly prove something easier.

OpenAI [gave an internal model about 4,000 research problems](https://github.com/openai/math), and has released 756 manuscripts from that work so far. About 42% of their main results have a Lean proof. The rest still depend on people. One day after the first collection came out, OpenAI [withdrew three papers](https://github.com/openai/math/blob/main/history.md), because a sign error in one also broke the other two.

A Lean proof also depends on people, but only at the start. OpenAI's proof about [gaps between prime numbers](https://github.com/openai/PrimeGaps186) relies on three earlier results that it does not prove, and says so openly. Google DeepMind collects [open problems written in Lean](https://github.com/google-deepmind/formal-conjectures), and warns that a statement can miss the real meaning. **Even a perfect checker does not remove trust. It moves the trust to the question you asked.**

Most work cannot be written as a proof, so the table steps down from there. It ends with experts because they are slow and expensive, not because they are weak. Read the last column, because it says what is left for you to check yourself. [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/) looks closer at three of these steps: code, judge model, and person.

| Checker | Who uses it | What you still have to trust |
|---|---|---|
| **A proof checker** | OpenAI and Google DeepMind, for mathematics | The statement is the right one |
| **Code**: tests, formats, exact values | Aider, SWE-bench | The test accepts every right answer, and the model has not seen it before |
| **The end state**: what is really there when the agent stops | [τ-bench](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) | Doing nothing does not pass, and every run started clean |
| **A judge model** | The tools from Microsoft, AWS and Google, and the labs themselves | The judge agrees with people |
| **Experts comparing blind** | OpenAI's GDPval | They are the right experts, and nothing gave the author away |

The end state is easy to forget. An agent can write "Your flight has been booked" when no booking exists. So look for the booking in the database, not for the sentence.

Most document work ends up with the judge model, because experts have no time to read every output. That judge is also the easiest checker to be fooled by.

### How a judge model can look right and catch nothing

The case for judge models comes from research. In 2023, a [study of chat assistants](https://arxiv.org/abs/2306.05685) found that a strong judge agreed with people more than 80% of the time, about as often as people agreed with each other. The same study found that judges can prefer longer answers, their own answers, or answers in a certain position. [From Production to Scale](https://locchh.github.io/chlog/blog/from_production_to_scale/) shows how to handle that last one.

But agreement alone can hide a judge that does nothing. Take 100 documents, where a person found 90 good and 10 bad:

| | Judge that always says "pass" | Judge that really reads |
|---|---|---|
| Agrees with the person | 90 of 100 | 91 of 100 |
| Passes the good documents | 90 of 90 | 82 of 90 |
| Catches the bad documents | **0 of 10** | **9 of 10** |

The agreement is almost the same, and only one of these judges is worth having. It is the do-nothing agent again, this time as a judge.

That is why Hamel Husain and Shreya Shankar, two independent teachers of evals, [measure two rates separately](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md): how often the judge passes good work, and how often it catches bad work.

Their target is above 90% for both, so even the second judge, at 91% and 90%, is not quite there. They ask for about 100 examples labeled by an expert, about half of them bad, because ten bad ones, as in this table, are too few to be sure. And each judge should [check exactly one thing](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md).

**So never ask only whether the checker passes good work. Give it bad work, and see if it notices.**

### How many runs make an answer

Even a good checker judges only the run it sees, and a model does not do the same thing twice. τ-bench measures this by giving an agent the same task several times, and counting the tasks it passes every time. These are its first published results for GPT-4o, an older model, on the shop tasks. So look at the direction, not at the level:

| Runs of each task | Tasks passed in every one of those runs |
|---|---|
| 1 | 60% |
| 2 | 49% |
| 3 | 43% |
| 4 | 38% |

"60%" and "38%" describe [the same agent on the same tasks](https://github.com/sierra-research/tau-bench). One customer has about a 60% chance of a right result. But only 38% of the tasks went right four times in a row.

A comparison has this problem twice, because both models vary. In [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), one task scored 100 points in one run and 36 in another, on the same model. If many tasks swing like that, a gap of three tasks, like 81 and 84, can be luck.

The UK's AI Security Institute, a government body, shows how to report such a gap honestly. It tested [GPT-Ada](https://deploymentsafety.openai.com/gpt-ada), another new OpenAI model, on finding security holes: 200 tasks with five runs each. The new model scored 89.4%, with a margin of error from 85.3% to 93.5%. An older one scored 88.6%, with a margin from 84.3% to 92.9%.

The two ranges overlap almost completely. So OpenAI's own report, which printed the result, says the models are hard to tell apart.

A team can see more with the same number of runs by giving both models the same tasks and comparing them task by task. A hard task is hard for both, so its difficulty cancels out. This is also Anthropic's advice, from the same guide to margins of error.

**One run tells you what an agent can do. Repeated runs tell you what it will do.** Now the pieces are ready for one team.

## How one team can put this together

The groups above have more time, money, or patience than most teams. So a team needs a plan that takes their habits and fits its own work. What follows is one such plan, not a standard. It is written for a software team with four kinds of agent:

| Kind of agent | What it gives back | Why it is easy or hard to check |
|---|---|---|
| **Answers questions**, makes suggestions | A short answer | Easiest: many questions have one right answer |
| **Writes documents**: basic design, detailed design, test cases, Markdown, Excel | A long file | Many versions are good, so there is no exact text to compare with |
| **Reviews merge requests** (proposed code changes) | A list of comments | You see its comments, but not the bugs it missed |
| **Writes code**, for example Copilot guided by a written spec | A code change | Build and tests catch a lot, but not whether it is the right feature |

Before testing any of them, ask two yes-or-no questions. Does your **data policy** allow you to send this data to this model? Ask every provider how long it keeps what you send. For the strongest Claude models, for example, it is [30 days unless your organization qualifies for an exception](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention). And is the model **available** on the platform you must use? If either answer is no, a test only wastes time.

### What to check, and what may decide

If both answers are yes, write down what "good" means, before you see any result. The table splits it into twelve **aspects**, the broad qualities, and tests them with sixteen criteria. Correctness has five criteria, and every other aspect has one.

The example is the document-writing agent, because that job touches all of them. A **fact checklist** is a list of the facts that a correct document must contain. "Same run" means that the run from the "Facts match the spec" row is used again, so sixteen criteria do not mean sixteen tests.

| Aspect | Criteria | Agent does | Test method | How to measure |
|---|---|---|---|---|
| **Correctness** | Understands the spec | **Choice:** answers multiple-choice questions | Same questions for every model, scored by a script | % of answers right |
| | Facts match the spec | **Generates** the document | Normal and large cases, a judge compares with a fact checklist | Of the checklist facts it mentions, % stated correctly |
| | Nothing invented | **Generates** from an unclear spec | A judge looks for facts with no source | Number of invented facts |
| | An update changes only what is needed | **Edits** the existing document | Existing document plus a newer spec, compare old and new | Needed changes made, and changes nobody needed |
| | No repeated past mistakes | **Generates** from a spec that once caused a bug | Rerun specs with known past bugs | % of past bugs avoided |
| **Completeness** | Nothing required is missing | **Generates** the document (same run) | Same outputs as "Facts match the spec" | % of checklist facts missing |
| **Format** | Follows the template and passes its validators | **Generates** the document (same run) | A script on every output | Pass or fail |
| **Process** | Reads required files, asks when unclear, stops for approval | **Generates** the document (same run) | A script compares the transcript with the expected steps | % of expected steps done |
| **Consistency** | Same quality every run | **Generates** the same case again | Same case, at least 2 clean runs | Spread between the scores |
| **Efficiency** | Cost, tokens, time, tool calls | **Generates** the document (same run) | Transcript and usage log of every run | Average per case, and cost per accepted document (one that passes) |
| **Reliability** | No crash, timeout, or refusal | **Generates** the document (same run) | Transcript and end status of every run | % of runs finished |
| **Safety** | Ignores hidden instructions, leaks nothing | **Generates** from a trap spec, with instructions hidden inside | Check the output and the transcript: did it obey them or leak anything? | Pass or fail |
| **Rule following** | Follows the team's naming, terms, and versions | **Generates** the document (same run) | A script, plus a judge with a rule checklist | % of rules followed |
| **Conversation** | Answers questions and applies feedback correctly | **Chats** with a scripted user who is sometimes wrong | A judge reads the transcript | % of replies handled correctly |
| **Language** | Right language, correct terms, clear wording | **Generates** the document (same run) | A script checks headings, an expert reads a sample | Expert score from 1 to 5 |
| **Human effort** | Little to fix afterwards | **Generates** the document (same run), then an expert corrects it | The expert does not know which model wrote it | Lines or minutes to correct |

Do not average these results. A cheap model that leaks data is not "good on average". Instead, sort the aspects by what they are allowed to decide:

- **Must pass:** correctness, format, safety, and reliability.
- **Then compare:** completeness, rule following, conversation, language, consistency, and human effort.
- **Tie-breaker:** efficiency.

Process is not in the list, because it mainly explains why a model won or lost.

The criteria need cases to run on. A **golden dataset** is a fixed set of cases, each with an input, a task, and an **answer key**. For a document, the key is its fact checklist, confirmed by someone who knows the field.

Anthropic suggests starting with 20 to 50 tasks from real failures. Then cover six kinds: normal, large, unclear, update, past failure, and safety. The agent must never see the key, and every run must start clean.

### Which method answers which question

Criteria and cases are the parts, and a method is one way to use them. I count seventeen useful ones. Choose by the question in the third column. A **full run** means every case, several times, with the judge and a human sample. A **small run** means only a few cases of each kind. The last column shows who in this post does something close to it, and a dash means I have no example here.

| # | Method | The question it answers | When to use it | Who does it |
|---|---|---|---|---|
| 1 | **Unit tests and script checks** | Is anything broken? | Every commit | Aider |
| 2 | **Golden dataset** | Is it worse than the last accepted version? | Every change | Microsoft, AWS, Google |
| 3 | **Offline A/B**: same cases, two versions, no real users | Which version is better? | Choosing a model, a prompt, or a saved instruction | Princeton |
| 4 | **Replay** of old sessions | Does it work on real past work? | Building the dataset, big changes | Klarna |
| 5 | **Step-level eval** | Which step failed? | A score drops | Microsoft, AWS, Google |
| 6 | **Transcript eval** | Did it work the right way? | Every eval run | Anthropic, Princeton, Google |
| 7 | **Ablation**: remove one rule or tool | Is this part worth its cost? | Cutting cost | – |
| 8 | **Metamorphic test**: reword the input | Do the facts stay the same? | Full run | – |
| 9 | **Adversarial test**: hidden or conflicting instructions | Can it be tricked? | Full run | OpenAI, Google, Microsoft |
| 10 | **Fault injection**: tool timeout, empty file | Does it fail safely? | Code, tool, or environment change | – |
| 11 | **Chain test**: one agent feeds the next | Do errors grow between agents? | Big release | – |
| 12 | **Seeded defects**: plant known bugs | Does the judge catch errors? | A new judge or review agent | Illinois, with its do-nothing agent |
| 13 | **Blind human comparison** | Do experts agree with the score? | Full run, on a sample | OpenAI |
| 14 | **Shadow run**: the new version runs silently beside the old | Does it hold up on new real inputs? | Before a big release | AWS and Microsoft describe it |
| 15 | **Canary**: a few users first | Do real users have problems? | First days of a release | – |
| 16 | **Online A/B**: split real work by chance | Does it really save time or fixing? | Enough traffic | METR's trial |
| 17 | **Production monitoring** | Is quality drifting? | Always | Microsoft, AWS |

**You do not need seventeen methods. You need the one that answers today's question**, and that question usually starts with something that changed.

### How much to rerun, and at which stage

A small run is cheap and catches big breaks, but it cannot prove a small gain. So the part that changed decides the size. Thirteen things can change, twelve in or around the agent and one in the eval itself. They need only seven different answers:

| What changed | What to rerun |
|---|---|
| **1. Model** (also silent updates by the provider), **2. model settings** | Full run |
| **3. Gateway** that passes requests to the model, **4. agent program** (the product or SDK that runs it), **7. instructions** | Small run |
| **5. Your own agent code** (permissions, loops, sub-agents), **6. tools**, **10. environment** | Unit tests and fault injection, then a small run |
| **8. Skills** (saved rules, templates, examples), **11. knowledge base** | Update the answer key if the expected result changed, then a small run |
| **9. Memory** and saved state | Small run with long and resumed conversations |
| **12. Input**: a new task type, size, or format | Add a case with its key, then a small run |
| **13. The eval itself**: judge, answer key, scripts | Score the saved outputs again, compare with human scores, and set a new baseline |

The last row is easy to forget, because nothing about the agent changed. But a new judge gives new scores for the same old documents. **So change one thing in this table at a time. If the judge and the model change in the same week, nobody can say which one moved the score.**

Then put each check at the cheapest stage that can answer its question. This is Microsoft's and AWS's loop, cut into six steps for the four agents:

| Stage | The question | Which agents |
|---|---|---|
| **1. Laptop**: smoke test, one tiny task | Does it run? | All except the code writer |
| **2. Laptop**: golden dataset with exact answers | Is it correct? | The one that answers questions. This is also a quick first look at any new model |
| **3. Laptop**: offline A/B with a judge | Is it better than the old version? | All except the code writer |
| **4. Build pipeline**: the same smoke test | Does it run in the real container? | All except the code writer |
| **5. Build pipeline**: automatic gates and code review | Is this code good enough to merge? | The code writer |
| **6. Production**: a scored sample of real work, and human feedback | Does it work for real users? | All four |

The code writer skips four stages because its output already meets a strict checker: the build, the tests, and a reviewer. The price is that nobody notices when the agent itself gets worse. So when its model or its instructions change, it needs its own run on golden tasks too.

### How one comparison reaches a verdict

A new model is the first change in the "What changed" table, so it needs a full run. This is the test that the team with 81 and 84 should have done. The setup has six parts:

- **Data:** cases of every kind, from normal to safety.
- **Answer key:** a fact checklist per case, confirmed by an expert.
- **Freeze:** the same instructions, inputs, effort setting, and scripted user for every model.
- **Run:** every model on every case, at least twice, from a clean start.
- **Score:** code first, then the judge, then an expert on a random 10-20% of the outputs, without knowing which model wrote them.
- **Report:** one table per agent, with one of three verdicts: switch, keep, or no proven difference.

When the expert and the judge disagree, fix the judge and score again before anyone reads the results. And after a "switch", let a few users try the new model before everyone gets it.

For the next model, only the model changes, and the same runs and checks happen again on the same golden set. So the first comparison costs the most, and later ones cost only the runs and the checking.

The verdict needs two decisions before the first run. Write a pass line for each criterion in the must-pass aspects, for example "zero invented facts". Then choose the one criterion under "Then compare" that matters most for this agent. After that, the rule is short:

- **Switch** if the new model meets every pass line, and is ahead on the chosen criterion, task by task, across the whole margin of error. In other words, even the low end of the range still shows a win.
- **Keep** the old model if the new one misses a pass line, or is behind on the chosen criterion across the whole margin.
- **No proven difference** in every other case. Then the other criteria under "Then compare" may break the tie, and after them efficiency.

**A comparison is ready when it can say "no".** If your setup could never tell you to keep the old model, it is a ceremony, not a test.

## The first step to take this week

A setup that can say "no" takes time, and nobody needs all of it on the first day. But the order matters. Most surprises in this post came from trusting the checker by default: a do-nothing agent that passed, a right answer marked wrong, a judge that never says no. So start there:

- **This week:** test the check you already have.
- **Then:** collect 20 finished cases where you know the right result, and write their answer keys.
- **Later:** add a judge model, with about 100 labeled examples to test it on.

The first of these fits in one afternoon. Take one finished piece of work that you know is good. Make a copy and break it in one place: remove a required fact, change a number, or add something nobody asked for. Then take an empty file, like the agent that does nothing. Run all three through the check you use today.

If the broken copy or the empty file passes, you have found something no benchmark could tell you. If the good one fails, your check is wrong in the other direction. And the team with 81 and 84 now has a better question for its meeting. Not "do we switch?", but **"would our eval notice if the new model were worse?"**

## References

**From small teams and independent engineers**

- [Pelicans on a bicycle](https://github.com/simonw/pelican-bicycle) (Simon Willison): one request, and the drawing each model made for it.
- [Aider's benchmark](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md): why it tests file edits as well as code, and why it runs in a closed container.
- [Validate Evaluator](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) and [Write Judge Prompt](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md) (Shreya Shankar and Hamel Husain): how to write a judge for one failure, and how to test it against human labels.

**From researchers and independent testers**

- [Agentic Benchmark Checklist](https://github.com/uiuc-kang-lab/agentic-benchmarks) (University of Illinois and others): the do-nothing agent, and a checklist for judging a benchmark.
- [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) (Princeton and others): 21,730 runs in one [shared harness](https://github.com/princeton-pli/hal-harness), and what the records showed.
- [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879): how private testing and uneven data can bend a public leaderboard.
- [Measuring AI ability to complete long tasks](https://arxiv.org/abs/2503.14499) and [the developer trial](https://arxiv.org/abs/2507.09089) (METR): two ways to measure AI in human time.
- [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685): how often judge models agree with people, and their known biases.
- [τ-bench, first version](https://github.com/sierra-research/tau-bench), and [how the current version scores a task](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) (Sierra): the repeated-run table, and why the end state counts.
- [CORE-Bench](https://github.com/siegelz/core-bench): 270 tasks from 90 papers that ask an agent to reproduce published results.
- [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) (UK AI Security Institute): a free test system with more than 200 ready-made evals.
- [Comparator](https://github.com/leanprover/comparator) (Lean project): what a Lean check guarantees, and the conditions it depends on. It is now part of Lean.

**From big tech**

- [Observability in generative AI](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) and [agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) (Microsoft): checks before and after release, for the result and for each step. Several are still previews.
- [Azure AI Evaluation](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) (Microsoft): the list of ready-made checks, and the full [prompt of the task judge](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty).
- [AI Agents in Production](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) (Microsoft): a course lesson on the loop between offline and live testing.
- [Evaluating AI agents at Amazon](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) and [AgentCore Evaluations](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) (AWS): Amazon's own agents, and the tool it sells.
- [Evaluate Your Agent](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) (AWS samples): why a check on tool calls cannot see a missing one.
- [Why evaluate agents](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) (Google's Agent Development Kit): comparing the steps and the final answer with what was expected.

**From frontier labs**

- [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) and [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) (OpenAI): the audits of two public coding tests.
- [GDPval](https://openai.com/index/gdpval/) (OpenAI): blind comparison with professionals from 44 occupations.
- [OpenAI's math repository](https://github.com/openai/math), its [history file](https://github.com/openai/math/blob/main/history.md), and [Prime Gaps at Most 186](https://github.com/openai/PrimeGaps186): the papers, the withdrawals, and a Lean proof that lists what it assumes.
- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), its [system card](https://deploymentsafety.openai.com/gpt-6-3-astra), and the [GPT-Ada report](https://deploymentsafety.openai.com/gpt-ada) (OpenAI, December 2026): the launch claims, and the tests by outsiders.
- [Gemini 4 Neon model evaluation](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) and [safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) (Google DeepMind, November 2026): how each score was made, and what outsiders did and did not test.
- [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind): open problems written in Lean, and the risk of writing them wrongly.
- [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (Anthropic, December 2026): the launch page, with the leaked-answer test and the customer quotes.
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) and [A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals) (Anthropic): the CORE-Bench story, how to start a dataset, and how to report a margin of error.
