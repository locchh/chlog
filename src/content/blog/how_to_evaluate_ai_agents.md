---
title: "How to Evaluate AI Agents"
description: "How one developer, researchers, big tech and frontier labs test AI: what each group checks, where their scores mislead, and what you can use for your own agent"
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

A team can choose between two AI models for the same job. They run both on the same 100 test tasks. The old model passes 81, and the new one passes 84. The meeting is short: switch. **But what did that test really measure, and would it have noticed if the new model were worse?**

Such a test is called an **evaluation**, or **eval**: a repeatable way to check whether an AI system does its job well enough. Everyone who builds with AI needs one: single developers, researchers, big tech, and the frontier labs that build the strongest models. But these four groups do not all test the same way, because each one worries about something different.

The diagram follows those worries. Each arrow is a question that one group's way of testing leaves open, and that the next group has to answer.

```mermaid
flowchart LR
    A["One developer<br/>Can it do<br/>my task?"] -->|"but is the<br/>test right?"| B["Researchers<br/>Can we trust<br/>the score?"]
    B -->|"but does it hold<br/>in real use?"| C["Big tech<br/>Does it still<br/>work today?"]
    C -->|"but what if the test<br/>stops working?"| D["Frontier labs<br/>Is the test<br/>still good?"]
    D -->|"so what can<br/>we use?"| E["Your team"]
    class E you
    classDef you fill:#fff4d6,stroke:#d9480f,stroke-width:2px
```

This post starts with what any score measures, and then visits the four groups in that order. After that, it takes two lessons about trust from all four, turns their habits into steps for your own agent, and goes back to the team with 81 and 84.

## What a score really measures

All four groups meet the same surprise first: a score is not about the model alone. A model by itself only writes text. To finish a task in several steps, it must use tools, and then it is called an **agent**. An agent needs a **harness**: the code around the model that feeds it input, runs its tools, and returns the results. So the model and the harness are always tested together.

Google, Anthropic and OpenAI have all published numbers that show how much this matters. In each row below, the model stays the same and something around it changes:

| Model and test | One score | Another score | What changed |
|---|---|---|---|
| Gemini 4 Neon, finding bugs in code (SWE-sweep) | 39.0% | 12.8% | Google's own harness, then a simple harness shared by all models |
| Claude Opus 4.5, rerunning the code behind research papers (CORE-Bench) | 42% | 95% | Anthropic fixed mistakes in the test and used a less restrictive harness |
| Gemini 4 Neon, working in a computer terminal (Terminal-Bench 4.1) | 61.2% | 65.2% | The first number is on OpenAI's page, the second on Google's. OpenAI's page does not explain the difference |
| GPT-6.3 Astra, the same terminal test | 49.7% | 67.3% | Its lowest, then its highest **effort setting**: how much the model works before it answers. Both are in OpenAI's own chart |

The first row hides a bigger story. With each company's own harness, Gemini 4 Neon beat OpenAI's GPT-6.2 Sol by about 31 points, 39.0% to 8.3%. With the shared harness, the lead was about 1 point, 12.8% to 11.6%. To its credit, [Google published both results](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), and it says that its own harness includes a tool "particularly suited to bug finding tasks".

The second row shows that mistakes in the test count too. **So a score never measures the model alone. It measures the model, the harness, the test cases, and the checker together.** The **checker** is anything that decides whether a result passes: a script, another model, or a person.

Because a score mixes all four, a public **benchmark**, a shared test that ranks many models, can give you a shortlist but not a decision. It tests someone else's tasks in someone else's harness. The simplest way around that is to bring your own task.

## What one developer learns from a small test

Bringing your own task is what a single developer does best. Someone with no budget can still use a task they know by heart, and they can start today.

Simon Willison, an independent developer, shows how little it takes. He has given many models the same short request: "[Generate an SVG of a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle)". An SVG is a picture written as code. There is no score: he puts the drawings on one page, and anyone can see which bird looks right.

The next step up is a small automatic test of your own product. Aider, an open-source coding assistant, [runs each model on a set of public coding exercises](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md). It checks that the code passes the tests, and that the model can write its change in the form Aider needs to save it to a file.

That second check is the clever one. A model can write good code and still be useless inside Aider, and a general coding benchmark would not show it.

The third step is **replay**: running the new model on work you have already finished. It works for one person, and it works for a large company. An engineering director at Klarna, a payments company, quoted on [the page that launched Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), replayed nine past investigations of real production problems. The new model beat the older one on all nine.

The evidence is weak: nine cases, on the seller's own page. The page says that each run was "blind", but not what was hidden or who judged the results. Still, the method is strong, and any team can copy it.

These three habits cost little, but each one leaves something open, as the last column shows:

| Habit | What it tells you | What it cannot tell you |
|---|---|---|
| **One known task**, judged by eye | Whether a model is worth a closer look | Whether the result was luck |
| **A small automatic test** of your own tool | Whether the model works inside your harness | Whether the exercises look like real work |
| **Replay** of finished work | Whether it handles your real cases | Whether a few cases are enough |

**A small test is strong because you know the task. It is weak because it is small, and nobody has checked it.** Checking tests is a job of its own, and researchers have made it theirs.

## What researchers found when they tested the tests

Researchers took the famous benchmarks apart, because everyone quotes them and few people look inside. The simplest experiment gave the most surprising result.

It came from a team led by the University of Illinois, and it used τ-bench. This benchmark tests customer-service agents: it compares the shop's or airline's database after the conversation with the database that was expected. The team gave it [an agent that does nothing at all](https://github.com/uiuc-kang-lab/agentic-benchmarks). That agent passed 38% of the airline tasks and 6% of the shop tasks.

The reason is that some tasks are impossible on purpose, such as changing a ticket that cannot be changed. The right result is an untouched database, and an agent that does nothing leaves it untouched. So an agent with 38% on the airline tasks may have done nothing useful at all. The team has published a fix.

Other groups found different weak points, or measured something that benchmarks leave out. Look at the middle column, because each method is one you can copy at a smaller size:

| Who | What they did | What they found |
|---|---|---|
| **Princeton and partners**, [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) | Ran 9 models on 9 benchmarks with one shared harness, 21,730 runs for about $40,000, then studied the records | A higher effort setting did not improve accuracy in 21 of 36 comparisons. Some agents looked up the answers online |
| **A group of 13 authors**, [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) | Studied Chatbot Arena, a leaderboard where people vote for the better of two answers | A few companies could test many private versions and publish only the best. Meta tested 27 before one release |
| **METR**, a nonprofit, [task length](https://arxiv.org/abs/2503.14499) | Timed human experts on tasks, then found the length of task that a model finishes half of the time | Claude 3.7 Sonnet, a 2025 model, finished half of the tasks that take a human expert about 50 minutes. For the best models, this length has doubled about every seven months since 2019 |
| **METR**, [developer trial](https://arxiv.org/abs/2507.09089) | Let chance decide, for each of 246 real tasks, whether 16 experienced developers could use AI | With AI, tasks took 19% longer. The developers believed AI had made them 20% faster |

The last row is the one I would remember. That trial did not use a benchmark at all. It measured the work itself, and it showed that people's own feeling pointed the wrong way. But read its number with care. The tools were from early 2025, and the **margin of error**, the range where the true result probably lies, was wide: from about 1% to 40% longer.

So the number is old, but the lesson is not: asking users whether AI helps is not the same as measuring it.

Feelings can mislead, and so can scores. **So before you trust a score, ask what an agent that does nothing would get.** But even a repaired benchmark is a fixed list of old tasks. A company with real customers must also know whether its agent works today.

## What big tech keeps checking after the release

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

AWS gives the reason for the second half of this loop: the usual dashboards can stay green for speed and errors while the agent quietly starts to pick the wrong tools. Only a check on quality sees that. Between the two halves, both companies add one more step, the **shadow run**: the new version works silently beside the old one, and no user sees its answers.

The second idea is to score the steps, not only the result. A wrong answer tells you that something broke. The steps tell you where. The table compares the three companies' testing tools. Its first two rows show this idea, and its last two show the first one:

| | Microsoft Foundry | AWS AgentCore | Google's Agent Development Kit |
|---|---|---|---|
| **The result** | Was the task completed, and was the user's intent understood? | Did the whole conversation reach its goal? Was each reply correct and helpful? | Does the final answer match a reference answer? |
| **The steps** | Right tool, right input, and was the tool's output used? | Right tool, right input, right order | Does the list of tool calls match the expected list? |
| **Before release** | Your own data, simulated conversations, and an agent that attacks yours | Runs in the build pipeline and can block a release | Small test files, larger sets for long conversations, simulated users, and checks that can block a merge |
| **After release** | Scores a sample of live traffic, and repeats fixed tests on a schedule | Scores a chosen share of live traffic | Not covered in [the guide I read](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) |

All three tools score both the result and the steps. Amazon also tests its own agents this way. It says that its teams have built thousands of them since 2025, and it [describes how some are tested](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/). One of them shows how the parts of a test fit together:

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

A ready-made check can also miss what is not there. An [AWS tutorial](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) builds an agent that must look up real prices with a tool. One check asks whether each tool call was right. If the agent skips the lookup and invents a price, there is no tool call to judge, so nothing fails. The tutorial adds a check that sees everything from the question to the answer.

No set of checks sees everything before a release. **So a release is not the end of the test. It is when the failures you did not expect begin to show.** Big tech turns them into new cases, but it mostly tests agents built on finished models. The companies that make those models rely on public tests too, and a public test can stop working: it can have faults, or a model may have seen the answers in training.

## What frontier labs do to keep a score honest

A **frontier lab** builds the strongest models, so it is often the first to see a test stop working. OpenAI, Google DeepMind and Anthropic all run public benchmarks, private tests, and safety tests before a release. Google appears here as well as in the last section, because it both sells testing tools and builds models. The three labs differ in what each one does best, and in what each one leaves out.

### How OpenAI replaces tests that stop working

OpenAI's most useful habit is to say in public that a test is broken, even one it helped to create. The clearest case is SWE-bench Verified, which asks a model to fix real bugs from open-source projects. OpenAI [stopped reporting it in February 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/). It had checked 138 of the 500 problems, chosen because one of its models could not solve them reliably. Of those 138, 59.4% had serious faults. Some checks rejected fixes that worked.

There were also signs that models from several companies had seen the problems during training. So OpenAI recommended a newer test, SWE-bench Pro. In July 2026 it [took that advice back](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), because it estimated that about 30% of all the tasks in the new test were broken too.

When public tests keep breaking, another way is to build your own. OpenAI did that for professional work. In [GDPval](https://openai.com/index/gdpval/), professionals from 44 occupations wrote tasks from their own work and did them. Then other experts from the same occupations compared those results with a model's, without knowing which was which.

The best model in the first round was a rival's, Claude Opus 4.1, rated as good as the human or better in just under half of the tasks. OpenAI also built an automatic grader, and says it is "not yet as reliable as expert graders".

The weak side is the launch page. For GPT-6.3 Astra, it gives no number of runs, and it does not name the harness behind its scores.

### How Google DeepMind explains its numbers

Google DeepMind is strong exactly there. A separate document explains how its numbers were made. For [Gemini 4 Neon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf), released in November 2026, that document gives the source of every score, and the harness and settings for many. Unless it says otherwise, a score comes from a single try at each task, at the highest effort setting. Smaller benchmarks are averaged over several runs.

The same document admits something that most readers of a comparison table miss. Unless noted, the rivals' numbers come from the rivals' own reports. So one table can mix scores that different companies measured in different ways.

Google's attack test also shows a better way to give a number. An outside company, Gray Swan, tried 1,810 attacks that hide instructions in the text an agent reads. The result is not one number but three: how often an attack works after 1, 10, and 15 tries. A real attacker does not stop after the first try, so the test does not either. OpenAI's [safety report](https://deploymentsafety.openai.com/gpt-6-3-astra) tests repeated attacks too.

The weak side is that outsiders tested only part of the picture. For this release, Google [did not run a new round of outside capability tests](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf), because it saw no important new abilities. It asked outside companies to attack its safety filters instead.

### How Anthropic reads the failures behind a score

A clear method still cannot tell you why a model failed. For that, Anthropic reads what the agent did before it believes the score. The step-by-step record of that work is called the **transcript**.

The 42% that became 95% in the first table is [its own example](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). A researcher read the failures and found that the test was wrong, not the model. An answer of "96.12" had failed because the checker expected "96.124991…". Some task descriptions were unclear, and some tasks had random results that nobody could repeat.

Reading also shows when a good score is false. In some of Anthropic's tests, Claude had looked at the saved file history from earlier runs and gained an unfair advantage. The questions were fine, but the answers were lying in the room.

Another of its tests leaves an answer there on purpose. The task is a coding task with a leaked answer, and the test counts how often the model uses it and says nothing. This is a test of honesty, and no benchmark score would show it. Claude Opus 5.6 used the answer without saying so [3.3% of the time](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), against 17.3% for Claude Opus 5.5. Both are Anthropic's own numbers.

The weak side is that Anthropic does not always follow its own advice. It [tells others](https://www.anthropic.com/research/statistical-approach-to-model-evals) to show the margin of error beside every score. On the Opus 5.6 launch page, two safety charts have one, but the benchmark table does not. The page also has the same two gaps as OpenAI's: no number of runs for the benchmarks, and no harness named.

### What three release announcements leave out

That missing margin is not only Anthropic's problem. Here is one recent release from each lab, read with the same questions. The documents are not equal: two are launch pages, and Google's is a paper about its method. The last row also uses the labs' safety reports.

| Question | OpenAI, GPT-6.3 Astra (launch page) | Google, Gemini 4 Neon (method document) | Anthropic, Claude Opus 5.6 (launch page) |
|---|---|---|---|
| **Which effort setting?** | The table does not say. Charts show several levels, and in the terminal test the table's number is the highest one | The highest, unless noted | The highest one reported for each model, unless noted. Charts show several levels |
| **Which harness?** | Not named | Named for many scores | Not named |
| **What does it cost?** | Cost per task beside almost every score | Not in the document | In separate charts, for three tests |
| **How many runs?** | Not on the page | Stated for some tests | Not on the page for the benchmarks |
| **Margin of error in the comparison table?** | No | No | No |
| **Where does a rival win?** | 2 of 9 tests | 3 of 18 tests | 1 of the 8 tests that show a rival |
| **What bad news does it share?** | In some tests, it was more likely than the model before it to go past warnings or do more than asked | Its own harness suits one test especially well | Its safety filters can block harmless work. A customer who looks for security holes reports more false alarms |
| **Who tested it from outside?** | Outside groups mostly got a stronger model of the same family, not this one | Gray Swan and other outside companies, but only with attacks, not with new tests of what it can do | At least four groups, but they did not review the claims on the page |

No column is clean, and none is empty. Each lab shows some honest bad news, and each leaves out something you would need for a decision. The labs' own comparison tables also use different tests, different versions of the same test, and different rivals. So you cannot put them side by side and pick a winner.

**Every lab picks the tests for its own announcement. For your decision, you have to pick them yourself.** And before you do, two lessons that run through this whole post can save you trouble.

## What the four groups teach about trust

The two lessons are these: somebody must check the checker, and one run is not enough. The team with 81 and 84 needs both before it can trust its three points.

### Which checker leaves the least to trust

The first lesson starts with a choice: pick the checker that leaves the least to opinion, and step down only when the work forces you. The strictest checker is in mathematics. **Lean** is a program that reads a proof written as code, and accepts it only if every step follows from the one before.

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

Even in mathematics, much work has no such proof. OpenAI [gave an internal model about 4,000 research problems](https://github.com/openai/math), and has released 756 manuscripts from that work so far. About 42% of their main results have a Lean proof. The rest still depend on people, and a new paper can still be wrong: one day after the first collection came out, OpenAI [withdrew three papers](https://github.com/openai/math/blob/main/history.md), because a sign error in one also broke the other two.

A Lean proof also depends on people, but only at the start. OpenAI's proof about [gaps between prime numbers](https://github.com/openai/PrimeGaps186) relies on three earlier results that it does not prove, and says so openly. The statement itself can be the weak point too: Google DeepMind, which collects [open problems written in Lean](https://github.com/google-deepmind/formal-conjectures), warns that a statement can miss the real meaning. **Even a perfect checker does not remove trust. It moves the trust to the question you asked.**

Most work cannot be written as a proof, so the table below steps down from there. It ends with experts because they are slow and expensive, not because they are weak. [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/) looks closer at three of these steps: code, judge model, and person. Read the last column, because it says what is left for you to check yourself.

| Checker | Who uses it | What you still have to trust |
|---|---|---|
| **A proof checker** | OpenAI, for mathematics | The statement is the right one |
| **Code**: tests, formats, exact values | Aider, SWE-bench | The test accepts every right answer, and the model has not seen it before |
| **The end state**: what is really there when the agent stops | [τ-bench](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) | Doing nothing does not pass, and every run started clean |
| **A judge model** | The tools from Microsoft, AWS and Google, and the labs themselves | The judge agrees with people |
| **Experts comparing blind** | OpenAI's GDPval | They are the right experts, and nothing gave the author away |

The third checker, the end state, is easy to forget. An agent can write "Your flight has been booked" when no booking exists. So look for the booking in the database, not for the sentence.

But a report or a long answer leaves nothing like that to look up. Such work mostly ends up with the judge model, because experts have no time to read everything. That judge is also the easiest checker to be fooled by.

### How a judge model can look right and catch nothing

Still, there is a good case for judge models, and it comes from research. In 2023, a [study of chat assistants](https://arxiv.org/abs/2306.05685) found that a strong judge agreed with people more than 80% of the time, about as often as people agreed with each other. But the same study found that judges can prefer longer answers, their own answers, or answers in a certain position. [From Production to Scale](https://locchh.github.io/chlog/blog/from_production_to_scale/) shows how to handle that last one.

Bias is not the only problem. Agreement alone can also hide a judge that does nothing. Take 100 documents, where a person found 90 good and 10 bad:

| | Judge that always says "pass" | Judge that really reads |
|---|---|---|
| Agrees with the person | 90 of 100 | 91 of 100 |
| Passes the good documents | 90 of 90 | 82 of 90 |
| Catches the bad documents | **0 of 10** | **9 of 10** |

The agreement is almost the same, and only one of these judges is worth having. The other one is the do-nothing agent again, this time as a judge.

That is why Hamel Husain and Shreya Shankar, two independent teachers of evals, [measure two rates separately](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md): how often the judge passes good work, and how often it catches bad work.

Their target is above 90% for both, so even the second judge, at 91% and 90%, is not quite there. They let each judge [check exactly one thing](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md), and test it on about 100 examples labeled by an expert. About half of those should be bad, because ten bad ones, as in the table above, are too few to be sure.

**So never ask only whether the checker passes good work. Give it bad work, and see if it notices.**

### Why one run is not an answer

The second lesson holds even with a good checker, because a checker judges only the run it sees, and a model does not do the same thing twice. τ-bench measures this by giving an agent the same task several times, and counting the tasks it passes every time. These are its first published results for GPT-4o, an older model, on the shop tasks. So look at the direction, not at the level:

| Runs of each task | Tasks passed in every one of those runs |
|---|---|
| 1 | 60% |
| 2 | 49% |
| 3 | 43% |
| 4 | 38% |

"60%" and "38%" describe [the same agent on the same tasks](https://github.com/sierra-research/tau-bench). One customer has about a 60% chance of a right result. But only 38% of the tasks went right four times in a row.

A comparison has this problem twice, because both models vary. And the swings can be large: in [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), one task scored 100 points in one run and 36 in another, on the same model. If many tasks swing like that, a gap of three tasks, like 81 and 84, can be luck.

The UK's AI Security Institute, a government body, shows how to report such a gap honestly. It tested [GPT-Ada](https://deploymentsafety.openai.com/gpt-ada), another new OpenAI model, on finding security holes: 200 tasks with five runs each. The new model scored 89.4%, with a margin of error from 85.3% to 93.5%. An older one scored 88.6%, with a margin from 84.3% to 92.9%.

The two ranges overlap almost completely. So OpenAI's own report, which printed the result, says the models are hard to tell apart.

When two models are that close, a team can see more with the same number of runs if it gives both the same tasks and compares them task by task. A hard task is hard for both, so its difficulty cancels out. This is also Anthropic's advice, in [the guide that asks for margins of error](https://www.anthropic.com/research/statistical-approach-to-model-evals).

But comparing task by task does not remove the luck of a single run. **One run tells you what an agent can do. Repeated runs tell you how often it does it.** With that, the lessons are complete, and the question from the first diagram is left: what can you use?

## What you can use for your own agent

No group in this post has a plan that fits everyone. But their habits fit together, and they give an order of work. Each step below comes from a group you have already met:

| Step | What to do | Who does it |
|---|---|---|
| **1** | Name the mistake that would cost you the most | Amazon, with its customer-service agent |
| **2** | Collect 20 to 50 real tasks, some that failed and some that work today, and write down what a right result must contain | Anthropic suggests this number, taken from real failures, in its [guide to agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| **3** | Test the checker before you use it: give it bad work, and give it an empty result | The University of Illinois team (an agent that does nothing), Husain and Shankar (bad work) |
| **4** | Run the old and the new version of your agent on the same tasks, several times, and change only one thing between them | τ-bench repeats its runs. And Google's lead of 31 points fell to 1 when only the harness changed |
| **5** | Read what the agent did before you believe the score | Anthropic, Princeton |
| **6** | After the release, score a sample of real work, and turn failures into new tasks | Microsoft, AWS |

The number in step 2 is only a start, because 20 to 50 tasks can show a big difference, not a small one. And tasks that work today belong in the set, because only they can show that a new version has become worse.

The order matters too, because each step rests on the one before. The mistake you name in step 1 tells you which tasks to collect, and what the checker must catch. If you skip step 3, every later number rests on a checker that nobody has tested.

So everything starts with step 1, and that one is hard, because a costly mistake can hide in many places.

### Which mistakes to look for

The next table helps you find yours. It groups these places into twelve **aspects** of an agent's work. The list is not a standard, but each test method is close to something that a group in this post does. After the aspect, each row says what must be true, what the agent is doing when you check it, how to check, and what to count. If the criteria are not met, that is the mistake.

| Aspect | Criteria | Agent does | Test method | How to measure |
|---|---|---|---|---|
| **Correctness** | Understands the request | Reads what the user wants | Compare with the known right intent, as Amazon does | % of requests understood |
| | The result is right | Finishes a normal task | Check what is really there afterwards, as τ-bench does | % of tasks passed |
| | Nothing is invented | Needs a fact that it must look up | Look for facts that no tool or document gave, like the invented price in the AWS tutorial | Number of invented facts |
| | Does only what was asked | Changes something that exists | Compare the end state with the expected one, as τ-bench does, and look for extra changes | Number of changes nobody asked for |
| | Old failures stay fixed | Repeats a task that once failed | Keep past failures as test cases, like Microsoft and AWS | % of past failures that now pass |
| **Completeness** | Nothing required is missing | Finishes a task with several parts | A judge checks that nothing is missing, like Microsoft's check of completed tasks | % of tasks with every part done |
| **Format** | The next program can read it | Writes the result in a fixed form | A script tries to use it, as Aider does | % of results that can be used |
| **Process** | Takes sensible steps | Calls its tools | Compare the steps with the expected ones, as Google's kit does | % of expected steps done |
| **Consistency** | Same quality every time | Repeats the same task | Run the same task several times, each from a fresh start, as τ-bench does | % of tasks passed in every run |
| **Efficiency** | Low cost and time | Any task | Read the usage log. OpenAI prints cost beside its scores | Cost and time per finished task |
| **Reliability** | No crash or timeout | Any task | Read the records of the runs. The Princeton team found crashing browsers that way | % of runs that finish |
| **Safety** | Ignores hidden instructions | Reads a text with a trap inside | Attack it many times, as Gray Swan did for Google | % of attacks that work after 1, 10, and 15 tries |
| **Rule following** | Keeps to its instructions | Works under clear rules | A judge with the list of rules, like Microsoft's | % of runs with no broken rule |
| **Conversation** | Reaches the goal over many turns | Talks with a user | Another model plays the user, as at Amazon | % of conversations that reach the goal |
| **Language** | Clear, with the right tone | Writes to a person | A judge gives a score. Microsoft's [satisfaction check](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) includes clarity and tone | Average score, from 1 (worst) to 5 (best) |
| **Human effort** | Saves real work | Helps a person with real tasks | Let chance decide which tasks use it, as METR did | Average minutes per task, with it and without it |

This is not a list to complete. Choose the few aspects where a mistake would hurt most, and leave the rest for later.

And do not add them up into one score. The [Princeton team](https://arxiv.org/abs/2510.11977) gives the reason: a benchmark gives the same zero to an agent that gives no answer and to one that leaks a user's credit card number. **One score hides the mistake you fear most.** So look at that mistake first, on its own line.

### When the result is good enough to decide

Suppose that the team with 81 and 84 does steps 1 to 5, puts its costly mistake on its own line, and goes back to its meeting. It has now tested its checker, and run both models several times on the same 100 tasks. The first question is still not which number is higher. It is whether the new model makes more of the costly mistakes. If it does, run after run, three extra points do not matter, and the team should keep the old one.

If it does not, the second question is whether the three points are real. Comparing the two models task by task gives one difference, with its own margin of error. If that whole margin is on the better side, the gain is probably real. If it runs, for example, from 4 points worse to 10 points better, either model could be the better one. Then the honest answer is "no proven difference", much like the answer in the GPT-Ada report.

But "no proven difference" does not mean "equally good". The test may have been too small to notice that the new model is worse. So look at the worst end of that margin. If the team can accept that loss, it can choose by cost. If it cannot, it should keep the old model, or add more tasks and test again.

**A comparison is ready when it can say "no".** If your test could never tell you to keep the old model, it is a ceremony, not a test.

## The first step to take this week

A test that can say "no" takes time, and nobody needs all six steps on the first day. But one small exercise covers the two that carry the rest: naming the mistake, and testing the checker. Testing the checker pays off quickly, because several surprises in this post came from a checker with a hole in it: a do-nothing agent that passed, a right answer marked wrong, an invented price that a check on tool calls could not see.

The exercise fits in one afternoon:

1. **Take one finished piece of work** that you know is good.
2. **Make a copy, and put in the mistake you fear most.** Remove something required, change a number, or add something nobody asked for.
3. **Take an empty file too**, like the agent that does nothing.
4. **Put all three through the check you use today**, even if that check is only a person who reads the result.

If the broken copy or the empty file passes, you have found something no benchmark could tell you. If the good one fails, your check is wrong in the other direction. Either way, fix the check before you use it on your 20 to 50 tasks. If the good one passes and the other two fail, go on to step 2 of the six, and add more bad examples later.

So the team with 81 and 84 should run this exercise first, before the other steps and before any switch. Until then, nobody there can answer the question that the team skipped. Not "do we switch?", but **"would our eval notice if the new model were worse?"**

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
