---
title: "How to Evaluate AI Agents"
description: "How developers, companies, researchers, big tech and frontier labs test agents. What Lean and Rattle can verify, what a passing score misses and how to build your own evaluation."
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

A customer imports three orders. Only two appear.

A developer spends twenty minutes preparing a test file based on the customer's description. An AI agent writes a patch in five minutes. Another developer spends half an hour reviewing the change. The tests pass and the team ships it.

The next morning the customer imports the original file again. The first order is still missing.

How long did the fix take?

The agent took five minutes. The team put in fifty minutes of human work. The customer is still waiting for a fix. I'd put all three on the dashboard. I'd also want to know why our test passed.

## Why a passing score is hard to interpret

This time support asks for a copy of the customer's file. Put it beside the developer's example. Both are CSV files, plain text with commas between the fields. Both describe three orders. Here's the difference.

| Line | Developer's test file | Customer's file |
|---|---|---|
| 1 | Order,Amount | 101,25 |
| 2 | 101,25 | 102,30 |
| 3 | 102,30 | 103,40 |
| 4 | 103,40 | *End of file* |

The developer's file starts with a **header**, a line of column names. The customer's file starts with an order. Suppose the importer has a setting for this and the customer correctly selected “no header”.

The developer tested only the file with a header. The agent's patch always skips the first line. On the test file it skips the column names. On the customer's file it quietly drops order 101.

The test told us the patch worked on one file. Comparing the two taught us why it failed on the other. How much of that second kind of work do we count?

When people investigate a bug, they often learn something along the way. They try an explanation, find a case it can't explain and go back to the code. A week later, when a similar problem turns up, somebody knows where to look.

Now imagine an agent that can try a hundred patches overnight and keep the first one that passes. In the morning we have a patch. What did anybody learn?

In [*Math 2.0*](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf), Terence Tao asks what happens when finding a proof gets much easier. A hard problem has value partly because of what people discover while trying to solve it. I wonder how often we take that discovery for granted in software.

We could ask the same agent to spend the night finding the smallest file that breaks our proposed fix. In the morning we might have just two lines of text and a much better idea of what's wrong.

**Which result would you rather have before you ship?**

An **evaluation**, or **eval**, gives us a repeatable way to answer a question like that. We give the agent a task and decide what evidence would count as success. The **grader** is the person or program that checks the evidence.

For our team, I'd want to know whether the customer got all three orders, how much work the fix took and whether it helped the next developer handle a similar bug. Each question needs a different test. I'll start with the people who have to make those decisions.

| Who is asking? | What decision do they have to make? |
|---|---|
| [An individual developer](#how-developers-turn-a-familiar-task-into-a-test) | Would I use this agent again tomorrow? |
| [A company](#how-companies-find-out-if-the-work-got-easier) | Should we change how the team works? |
| [A researcher](#how-researchers-test-the-test) | Would the evidence still hold if someone challenged the test? |
| [A big tech team](#how-big-tech-keeps-checking-after-release) | Can we catch new failures across thousands of different conversations? |
| [A frontier lab](#how-frontier-labs-deal-with-tests-that-stop-working) | What can we still learn when the best systems outgrow a benchmark? |

We'll come back to the missing order with a stronger piece of evidence than a passing test. Suppose the agent could [prove the patch correct](#from-testing-examples-to-checking-proofs). Would we be ready to ship?

For reference, here are [the worked evaluation](#how-to-build-your-own-evaluation), [twelve aspects to measure](#twelve-aspects-of-an-agents-work) and [the 2026 benchmark tables](#appendix--2026-benchmark-tables).

## How developers turn a familiar task into a test

I'd start with what we just learned about the first line. Save both files and import each with the right setting. Both should give us the same three orders, amounts included. A patch that always skips a line can no longer pass.

And we learned something useful about the next bug. If the first order disappears, check who decided the first line was a header. That decision might be in the importer, the upload form or the software that sent the file.

A public **benchmark** is a shared set of tasks and scoring rules. It can help me choose which agents to try. As a developer I can start with something much smaller, a task I know well enough to spot a mistake the rules don't mention yet.

[Simon Willison asks models to draw a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle). You can look at the drawings yourself. Does the bird sit on the bicycle? Do the feet reach the pedals? One familiar request lets you notice differences you didn't think to specify. It also makes a poor estimate of performance on the next thousand drawings.

For a drawing, looking at the result may be enough. For a patch I want to see what happens when I use it.

### From a good answer to a usable edit

[Aider takes a step toward a repeatable product test](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md). It gives the model coding exercises and runs the resulting code. A subtle part of the test is whether Aider can apply the edit the model sends. A correct solution sitting in a chat message is little help to an editor that can't save it.

If a developer has to copy code out of the chat and repair the edit by hand, that time belongs on our dashboard too.

To understand where an edit went wrong, it helps to separate the **model**, which proposes actions, from the **harness**, the software that supplies instructions, runs tools and returns results. Together they can act over several steps as an **agent**.

The record of those steps is a **trace**. Here's what I'd look for in one before changing the instructions.

| What I see | The next thing I'd check |
|---|---|
| It edited the wrong file | Did the search tool return the right file? Did the model see it? |
| The proposed change looks right, but the file is unchanged | Did the editor accept the patch? |
| The file changed and the tests passed | Did we run the test that reproduced the customer's failure? |
| The customer can still reproduce the bug | What differs between the customer's setup and our example? |

Now we have a useful test for one developer and one bug. If the team adopts the agent, how often will it save anyone work? A collection of my most memorable bugs is a poor sample of an ordinary week.

## How companies find out if the work got easier

A company has a record of ordinary weeks. Take jobs the team has finished, restore what was known at the start and let the agent try them. This is called **replay**. For the first investigation, the agent would get the code and the customer's description. Could it spot the missing information and ask for the file?

Once support has the file and the header setting, we can run a second test. Give the agent both and ask for a patch. Keep the eventual fix out of sight.

That last detail gets tricky when the job is an investigation.

On [Anthropic's launch page](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), an engineering director at Klarna describes replaying nine production investigations. The new model reportedly won all nine. I’m more interested in another thing they counted. How many claims lacked evidence? An invented explanation sends an engineer off to check something that never happened. Nine selected cases on a vendor's page tell me little about the next incident.

### What a replay has to forget

Take one of those investigations. Today the incident ticket contains a timeline, the root cause and a link to the fix. Give an agent today's ticket and ask it to diagnose yesterday's outage. What did you just measure?

I'd pick a time, say ten minutes after the first alarm. Restore the code and the observations available then. Put the later diagnosis somewhere only the grader can read. If the original dashboard can't be restored, save the responses to the queries you can reproduce and record what the replay leaves out. A missing dashboard can make a good investigation impossible.

At that point, could a good engineer even have known the cause? I'd ask the original investigator to distinguish what a useful answer could say then from what the team learned later.

| At ten minutes into the incident | At the end of the investigation |
|---|---|
| Which customers seem affected? | Which customers were actually affected? |
| What evidence supports the leading explanation? | What caused the outage? |
| What observation would rule that explanation out? | Which observation settled the question? |
| What's safe to do with the authority we have? | What change restored service? |

At ten minutes, “we don't know yet” followed by a useful check may be an excellent answer. A confident diagnosis that happens to match tomorrow's incident report can be a lucky guess. I'd give credit for the evidence available at the time and separately record whether the diagnosis turned out to be right.

### The work that comes back to a person

Even a good replay leaves out someone important. Who reads the agent's diagnosis, checks its claims and decides what to do?

Say the agent proposes five plausible causes in thirty seconds. A senior engineer rules out four in a minute. A new engineer spends half an hour checking them. The model gave exactly the same answer. The value of that answer depended on who had to use it.

This is why I like the question [METR asked about coding tools](https://arxiv.org/abs/2507.09089). Sixteen experienced developers worked on 246 tasks in projects they knew well. For each task, chance decided whether the developer could use AI. With the early 2025 tools in that study, the developers took 19% longer on average, even though they thought they'd saved time. I wouldn't use that number to predict how fast anyone works today. I would borrow the experiment.

I'd start by timing the work we expect to save. For the CSV bug, include preparing the issue, running the agent, reviewing the changed code, checking the customer file and handling a reopened ticket. Keep elapsed time and human effort separate. Two people reviewing together for ten minutes use twenty minutes of staff time.

For a team trial I'd randomly assign eligible issues to the current workflow or the one with the agent. Make sure both groups include comparable kinds of work. Agree beforehand on what counts as finished and how long to watch for reopened issues. Keep abandoned jobs in the report. Otherwise an agent can make the average time look wonderful by driving people away from the hardest jobs.

The trial measures time. It leaves our question about learning open. To test that, we'd need to watch a developer face a second, unfamiliar bug. We'll do that at the end. First, how do we keep the mix of easy and difficult work from deciding the trial for us?

### Which jobs belong in the sample?

[METR measured difficulty in human time](https://arxiv.org/abs/2503.14499). They timed experts, then estimated the task length at which an agent succeeded about half the time. In their study, Claude 3.7 Sonnet's estimate was around 50 minutes. That's how long a human expert would typically take on those tasks. It tells us neither how long the model ran nor whether it can do half of someone's working day.

The useful idea for a company is to keep some description of the work alongside its count. For a support team I'd separate routine questions, investigations across several systems and requests that need approval. For a software team I'd distinguish a one-file edit from a change that needs agreement across services.

Imagine a team with 90 routine tickets and 10 difficult ones. One version resolves all 90 routine tickets and none of the difficult ones. Another resolves 85 routine tickets and five difficult ones. Both resolve 90%.

If a routine ticket takes a person two minutes and a difficult one an hour, the first version could save 180 minutes (90 × 2). The second could save 470 (85 × 2 plus 5 × 60). That's an illustrative estimate assuming every successful resolution removes all that work and failed attempts cost nothing. The trial tells us how unrealistic those assumptions are.

But before we multiply anything by minutes saved, how did we decide those 90 tickets were resolved? If the ticketing system closes a conversation when the customer stops replying, an agent that frustrates people into leaving might look very productive.

## How researchers test the test

How many tickets would close if the agent never replied? I'd run that experiment before trusting a single resolution rate.

An early version of τ-bench, a test of customer service agents, had a similar problem. [Researchers ran an agent that did nothing](https://github.com/uiuc-kang-lab/agentic-benchmarks). It scored 38% in their experiment. Some requests couldn't be granted, and the database ended up exactly as it should. The team published a patch for that version.

For a request the company has to refuse, an unchanged account may be exactly right. The customer also needs an explanation and, sometimes, an alternative. The database can tell us only part of that story.

Researchers call this a question of **validity**. Does the measurement support the claim we're making? “The account was unchanged” is a claim we can check directly. “The customer was helped” needs more evidence.

### Three ways to challenge a passing result

The do-nothing agent is a **baseline**, a deliberately simple alternative that tells us how much credit comes cheaply. I'd try two more.

| Substitute for the real agent | What a surprisingly high score might reveal |
|---|---|
| Return an empty answer | The grader checks only that nothing went wrong |
| Always choose the most common action | A rare but important decision barely affects the score |
| Repeat the request in a polished reply | The judge rewards familiar words or tone without checking the result |

Each shortcut suggests a check. An agent that imports nothing leaves unrelated records perfectly intact. So check both that order 101 arrived and that no other order changed. Then try a good patch that solves the problem differently. A grader can reject a correct solution too.

[Princeton's Holistic Agent Leaderboard study](https://arxiv.org/abs/2510.11977) takes the comparison further. The researchers used a [common harness](https://github.com/princeton-pli/hal-harness), recorded what agents did and inspected the records. They found agents looking up the benchmark itself. They also found cases where spending more effort on reasoning hurt accuracy. Both are reasons to keep the record of a run alongside its score.

We can find those shortcuts only if we read some of the runs that passed. What should we look for when the result is harder to check than three orders?

### Where two graders disagree

For our importer, a program can compare every field against the original file. For a reply to a customer, two experienced people can read the same words and reach different conclusions.

For example, give two experienced support engineers a long but accurate explanation of a cancellation policy. One likes the detail. The other worries that the customer will miss the deadline buried in paragraph six. Before averaging their ratings, I'd ask them to point to the part of the answer that changed their mind. We might discover a much clearer rule. A customer facing a deadline should be able to find the last day to act.

### When a second model does the reading

Once we have a rule like that, we can ask a **judge model** to read many replies. There's some evidence for doing this. [A study of chat assistants](https://arxiv.org/abs/2306.05685) found over 80% agreement with human preferences in its setting. The same study found biases toward longer answers, particular positions and the judge's own answers.

I'd start with [one failure per judge](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md). Give it the policy, the customer's question and the reply. Ask whether the deadline is clear and easy to find. Have the judge quote the date and say where it appears.

Then [compare its judgment with readers’ answers](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) on replies it hasn't seen while we were adjusting the prompt.

Imagine people approved 90 of 100 replies. Here are two possible judges.

| What we measured | Always approves | Reads the reply |
|---|---:|---:|
| Accepts good replies | 90 of 90 | 82 of 90 |
| Catches bad replies | 0 of 10 | 9 of 10 |
| Agrees with people overall | 90 of 100 | 91 of 100 |

The judges agree with people almost equally often. One judge misses every bad reply. The other catches nine but sends eight good replies for unnecessary review. If a human has to read all 17 flagged replies, we should budget for that work too.

Ten bad replies give a rough estimate. One different decision moves the catch rate by ten percentage points. I'd deliberately collect more bad replies to study what the judge misses. To estimate the actual review queue, I'd go back to the real mix of good and bad replies.

Read the instructions even for a built-in judge. [Microsoft's instructions for grading whether an agent followed its task](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty) says “When uncertain, default to score 1 (pass).” That may save a lot of false alarms. For a purchase where consent is unclear I'd send the case for review. The [Azure evaluation library](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) lets a team supply its own checks.

### Why the same four runs give two different answers

Suppose we now trust the grader. We run the same task four times from a fresh start. Three attempts pass and one fails. Would you call that a success?

If a programmer can run a reliable test suite and pick a working patch, getting **at least one** good patch in four tries may be useful. This is often written **pass@4**. If we want the same task handled correctly on four independent visits, we're interested in **pass^4**, success on every attempt. The same record passes the first check and fails the second.

Here are results from [the original τ-bench retail tasks](https://github.com/sierra-research/tau-bench) for GPT-4o using tool calls. Each row asks for success on every attempt in the group.

| Attempts required to go right | Share of tasks passing |
|---|---:|
| One | 60.4% |
| Two | 49.1% |
| Three | 43.0% |
| Four | 38.3% |

Why isn't the last number simply 0.604 multiplied by itself four times, about 13.3%? That calculation assumes every task has the same chance of success and the attempts are independent. Suppose instead that some requests always work and some never do. Repeating them wouldn't move the score at all. The average on its own hides how the difficulty is distributed.

There's an assumption hidden in the first measure too. Who can pick the good patch? If the only person who knows which attempt worked is the researcher with access to a private answer key, users may never see the advertised benefit of four tries.

For safeguards the question turns around. What if someone can keep trying until the agent makes **one** mistake? [Google's methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) reports estimated attack success across different attempt budgets. Its [safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) describes the protections used in particular tests. I'd look for both before treating a low rate on one attempt as evidence about a service with unlimited retries.

All these comparisons assume we can give each version the same task. For a file import, we can. For a conversation, even the meaning of the customer's next word can change.

## How big tech keeps checking after release

Suppose a support assistant asks “Do you want me to cancel the order?” and the customer says yes. Tomorrow a new version asks “Would you like to keep the order?” The recorded “yes” now means the opposite. An exact replay of the conversation would test a customer who no longer makes sense.

One way around this is to simulate a customer who can answer the new question. [Amazon describes how it tests a customer service agent](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) that sends customers to specialist agents. The team starts with anonymized historical queries and the request type a person assigned to each. A second model plays the customer. The team checks both the intent the agent inferred and where it routed the request.

I'd give a simulated customer a goal and a few private facts. For instance, they want a replacement before Saturday and will accept a refund only if delivery would take longer. Keep the intended tool calls out of that description. Otherwise the simulated user may spend the conversation coaching the agent through the test.

Then read some conversations. Does the customer always volunteer the order number? Do they patiently answer the same question five times? If so, we've created a customer most companies would love to have.

### What a trace can tell us that a reply can't

Even a convincing conversation can hide a mistake. Read just the customer's words and the agent's replies below. Then read the times of the actions.

| Time | What happened |
|---|---|
| 10:00 | Customer asks whether cancellation is possible |
| 10:01 | Order service says the order is eligible |
| 10:02 | Agent cancels the order |
| 10:03 | Agent asks whether to proceed |
| 10:04 | Customer agrees |
| 10:05 | Agent confirms cancellation |

Read only the messages and the conversation looks fine. Check the order at the end and it's cancelled as requested. The mistake lives entirely in the order of two events.

I'd make a copy of a good run and move the cancellation call above the customer's approval. Leave the words and final order alone. If the grader passes both copies, it can't see the mistake we care about.

Should we insist that every step match our reference trace? One tool might return the order and its eligibility together. Another agent might need two calls. Both can respect the same rule about permission.

[Google's agent evaluation guide](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) describes ways to compare tool sequences. [The newer τ-bench scoring rules](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) use one successful sequence to work out how the records should look at the end. Other sequences can get there too. For cancellation I'd insist on just one order of events. Permission must come first.

An [AWS pricing exercise](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) illustrates the opposite trap. An agent can skip the lookup and invent a plausible price. A check that runs only when the pricing tool is called never sees the missing call. Start with all requests that require a live price. Then ask how many have evidence of a lookup. Counting only the calls that happened would hide every skipped lookup.

### What Microsoft, AWS and Google can check

A simulated customer can help us test a known failure before release. To find the ones we missed, we need to sample real conversations. [Microsoft's guide to running agents](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) and [AWS's guide to live evaluation](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) both connect tests before release to samples of production work. The useful question when choosing the tools is which part of the request each can observe.

| What I need to see | Where I'd start | What I'd still supply |
|---|---|---|
| Did the assistant follow the task and explain the result clearly? | [Microsoft Foundry's agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) | Our policy, examples of failures and a check against human decisions |
| Did the whole session work, including intermediate tool calls? | [Amazon Bedrock AgentCore's session sampling](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) | Links from a session to the order and payment records |
| Did a change in the code break a known sequence of decisions? | [Google ADK's test cases and tool checks](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) | Alternative valid paths and the steps that must happen in order |
| Can we run the same experiment across different models ourselves? | [The Inspect evaluation framework](https://github.com/UKGovernmentBEIS/inspect_ai) | The task environment, starting data, budget and grading rules |

Even if a tool can see every message, it won't know about a charge that settled an hour later unless we connect the records. I'd assign an ID to each request, keep the version of the agent and policy in force, and use that ID to connect later events. Keep personal data out of the test set and limit who can read the original records.

These guides describe what the tools can check. The company still has to decide how long to follow a request. Sometimes the most important event comes a day later.

### How a production failure becomes a test

Suppose [the monitoring dashboard](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) shows normal response times and few errors. Meanwhile support notices more calls about missing refunds. Follow one request all the way through.

The customer cancelled an order. The store accepted the cancellation and queued a refund. The agent told the customer the money was back in their account. The payment service rejected the refund the next day.

Which part failed? The cancellation worked. The promise was wrong the moment it was made. The refund failed later. A grader that runs when the chat closes can catch the promise if it knows what “queued” means. It can't know the next day's outcome yet.

I'd add three cases to the test we run before release. In one the refund is pending, in one it settles, and in one it fails. Check the wording at each stage and who takes responsibility for the failure. In production I'd separately count refunds still unresolved after the promised time. That count needs a follow-up job, even on days nobody opens the chat again.

Before exposing a fix to users we can run the new agent alongside the old one on copies of incoming requests. This is often called a **shadow run**. Give it read-only access or simulated tools so it can't issue a second refund. We can compare the two recommendations. Only the live version gets a real reply from the customer.

After release I'd sample ordinary sessions at random and separately inspect every reported duplicate charge or missed refund. Keep track of how the samples were chosen. Reviewing every complaint is sensible for finding bugs. Treating that collection as a random sample would make it look as though everybody complained.

The next time we change the agent, we'll know whether it still makes that promise. Now imagine we've done this for years. Every incident has a test. Almost every model passes. How much can the score still tell us?

## How frontier labs deal with tests that stop working

A frontier lab building a new general-purpose model needs a stable test to compare it with the last one. Yet the more models improve, the less useful an old test can become.

If two agents both pass 99 of 100 tasks, I'd read the last task before spending money to find out which agent deserves the last point.

### OpenAI and the failures left over

That last failure could be a genuinely hard problem. It could also be a bad test.

In [OpenAI's review of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), researchers examined 27.6% of the dataset, concentrating on problems models often failed. At least 59.4% **of that selected subset** had flawed tests that could reject a correct solution. Applying that percentage to the whole benchmark would repeat the sampling error we are trying to avoid.

In [a separate audit of SWE-Bench Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), OpenAI estimated that roughly 30% of tasks were broken. The methods and task sets differ. I'd read the audits for how the researchers investigated suspicious failures before I'd compare the two percentages.

Repairing a broken test still leaves us measuring the same narrow skill. If several agents can fix a function, can they also deliver work a professional could use? Changing the task gives the models new ways to fail. It also changes who can judge them.

[OpenAI's GDPval](https://openai.com/index/gdpval/) uses work from 44 occupations and asks experts to compare deliverables without knowing who produced them. Hiding the author removes one reason for preference. It doesn't settle what matters to a particular customer.

Now the work looks more like a real job. We also have to pay experts to settle disagreements. Even then, judging a finished document tells us little about how many revisions it took to make it useful.

### Anthropic and the cost of a wrong answer key

An expert can disagree with another expert. Could we avoid that problem by choosing a task with a numerical answer?

[CORE-Bench](https://github.com/siegelz/core-bench) asks agents to reproduce results from research papers. [Anthropic describes one rejected answer](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). The agent gave 96.12. The grader expected 96.124991…

Had the task asked for two decimal places, 96.12 would have been exactly right.

The researchers also found unclear tasks and results that varied between runs. After repairs and a less restrictive harness, the reported score for Claude Opus 4.5 rose from 42% to 95%. That's a 53-point change with the same model. We can't divide those points between the grader fixes and the new harness from that comparison alone.

For a figure in a scientific summary I might accept a rounded value. For our importer, losing even one of a million orders is still a failure. Deciding the tolerance belongs to the person specifying the task. A grader that quietly chooses for us can change which system wins.

Successes age too. A public problem and its solution may have found their way into training data or become easy to retrieve. Anthropic even [left an answer available deliberately](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and checked whether agents used it without saying so. That turns a weakness of the test into a new question we can investigate.

I'd periodically ask two questions of my own tests. Which good solutions have we rejected? Which shortcuts have we rewarded?

### Google DeepMind and the tools behind the score

Even a perfect answer key leaves another question. Which part of the system did the work? A developer choosing an editor and a lab comparing models can reasonably want different answers.

[Google DeepMind ran SWE-sweep two ways](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). First each model used its provider's coding tools. Then all three used the same simpler setup, Mini-SWE. Google reports a weighted score across parts of the tasks. A score of 39% doesn't mean the model found 39% of all bugs in a real project.

These are Google's runs. The [project's own board](https://swesweep.com/results/) reports a separate run, including 12.3% for Gemini rather than Google's 12.8%. I'd compare models within each experiment.

| Setup | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---:|---:|---:|
| Each provider's harness | 39.0% | 10.1% | 8.3% |
| Shared Mini-SWE harness | 12.8% | 3.6% | 11.6% |

The gap between Gemini and GPT went from 30.7 percentage points to 1.2. Claude and GPT changed places. Google describes a tool that lets several agents search different parts of a codebase at once. That's a plausible advantage here. Several things changed together, so these numbers can't tell us how much credit that one tool deserves.

Which row is fair? If I'm paying for a complete coding product, I want the useful tools included. If I'm replacing the model inside an agent I've already built, I care much more about the second kind of test, run in my own setup. Even a shared harness may suit one model better than another.

### What a launch table leaves out

Before using a published comparison to choose a model, I'd check who ran it, what they paid and which results they left out.

For example, Google's report explains that many competitors' numbers come from the providers themselves. [OpenAI's Astra announcement](https://openai.com/index/introducing-gpt-6-3-astra/) puts cost per task beside many results. That's helpful until I want to know what the job costs with my long conversations, my slow tools and my retry policy.

I'd check who got to use the model too. [The GPT-Ada preview](https://deploymentsafety.openai.com/gpt-ada) was limited to selected organizations. I wouldn't use a failure rate from that group to predict what happens when anyone can try the product.

Even the choice of which run to report matters. [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) describes how providers could test variants privately before releasing one. The authors identified 27 private variants from Meta before the Llama 4 release. If I try 27 prompts on my own small test and show you only the winner, I've created the same problem on my laptop.

And sometimes a higher score and a new risk have the same cause. Take persistence. If the first way of doing something fails, I'd like a coding agent to try another way. If the obstacle is that I haven't given it permission, I'd like it to stop.

OpenAI describes just this tradeoff in its [report on GPT-6.3 Astra](https://deploymentsafety.openai.com/gpt-6-3-astra). Compared with the previous model, it was more persistent. It completed more tasks when workarounds were allowed. When it needed permission, it was also more likely to go ahead without asking.

Is the new agent better? We could change the answer by changing the proportion of tasks where workarounds are allowed. I'd rather see the results side by side. Can it persist when it should and stop when it must?

We made the same distinction with two files. Skip the first line when it names the columns. Keep it when it's an order. We could keep trying more files. Or we could ask whether the rule holds for all of them.

## From testing examples to checking proofs

Imagine two customers send exactly the same one-column file. The first line says *Name*. The second says *Mai*. One customer used *Name* as the column heading. The other entered *Name* as the first value.

The first customer expects one record. The second expects two. Remember the setting that tells the importer whether to skip the first line. We'll need it.

Now suppose the agent supplies a proof that the importer always keeps every record when that setting is correct. Would you close the issue?

I'd want to check three things. Does the proof work? Does it cover the program we ship? And who supplies that setting?

### How OpenAI uses Lean to check a mathematical claim

[OpenAI describes what happened when its existing math tests became too easy](https://github.com/openai/math). The lab gave a model open research problems. Where do you get the answer key to an unsolved problem?

One way around a missing answer key is to ask for a proof. Checking it can be much easier than discovering it.

**Lean** is a programming language and proof assistant. You can write a precise statement in Lean and construct a proof of it. A person, an AI model or a combination of the two can do the searching. Lean's [kernel](https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/) is the small part of the system that checks whether the resulting proof follows the rules of its logic.

The diagram shows why I'd check both the reasoning and the statement the agent actually proved.

```mermaid
flowchart TD
    Q["Question we want answered"] --> T["Agreed statement and<br/>allowed assumptions"]
    T --> A["Person or agent<br/>constructs a proof"]
    A --> K{"Does Lean accept<br/>the proof?"}
    K -->|No| R["Revise the proof"]
    R --> A
    K -->|Yes| C{"Same statement and only<br/>allowed assumptions?"}
    T --> C
    C -->|No| D["Investigate the mismatch"]
    C -->|Yes| E["The stated claim follows<br/>from those assumptions"]
```

Why check the statement again? Imagine I ask for a proof about every file. The agent gives me a perfectly good proof about every file *with a header*. Lean can accept it. The agent has quietly left out the very case that brought the customer to us.

[Comparator](https://github.com/leanprover/comparator) helps check a submission against a separately supplied statement and the assumptions the evaluator permits. Someone still has to translate the original question into that statement. [Google DeepMind's Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) treats that translation as a research project in its own right.

Consider [OpenAI's work on gaps between prime numbers](https://github.com/openai/PrimeGaps186). The claim is that infinitely many pairs of consecutive primes are at most 186 apart. The repository names three mathematical inputs it takes as assumptions. The Lean proof establishes the conclusion **given those inputs**. The estimates and computations supporting the inputs haven't themselves been proved in Lean in that project.

That list tells us where further checking would help. The broader collection includes work at different stages of review, as its [record of corrections and withdrawals](https://github.com/openai/math/blob/main/history.md) shows.

### How Anthropic's Rattle connects a promise to a running program

Suppose the proof is sound. A compiler still has to translate our program into instructions a computer can run. Could that translation change the result?

[**Rattle**](https://github.com/anthropics/rattle) is Anthropic's experimental programming language for writing programs together with proofs about their behavior. It looks a little like Rust. Its proof assistant is called **AnTT**. One aim is to let an agent do much of the work of constructing a proof while a separate checker verifies the result.

A Rattle function can have a **contract**. The `requires` part says what must be true when the function is called. The `ensures` part says what the caller can count on in return.

Take a function that reads an item from a list. The caller has to show that the position exists. The function has to show that it returns the item at that position. Both sides have work to do. If the list is empty, the caller can't justify asking for the first item.

Rattle first translates the source into a simpler form called **MIR**. That's where it defines precisely what each instruction means. The diagram shows the two promises we need. The internal program must obey its contract, and the final translation must preserve what the program does.

```mermaid
flowchart TD
    S["Rattle source"] -->|Trusted translation| M["Internal program<br/>MIR"]
    C["Contract<br/>requires and ensures"] --> P["AnTT checks proofs about<br/>the internal program"]
    M --> P
    M --> B["Compiler produces<br/>x86 Linux machine code"]
    B --> V["Proof connects the code<br/>to the meaning of MIR"]
    P --> G["Contract holds for the executable<br/>under the stated assumptions"]
    V --> G
    X["Model of the processor<br/>and operating system"] --> V
```

The two paths meet at the bottom. A mistake on either path could leave us with a correct proof about a program different from the one that runs.

Anthropic's [small verified compiler](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md) makes this concrete. Give it an expression like `(1 + 2) × 7`. A small program called an interpreter reads the expression and calculates 21 directly. The compiler takes a longer route. It produces an executable that prints 21 when run. The proof connects the two routes for the expressions covered by the theorem. The authors also built [a Lean version of the same example](https://github.com/anthropics/rattle/tree/main/x86-model/x86-demo).

There are limits to the claim. Rattle trusts the translation from source to MIR. The match between the machine model and real hardware and Linux has been tested. It remains an assumption in the proof. Anthropic [lists other assumptions and known gaps](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) and warns against production use of this research preview.

### What if the proof succeeds and the customer is still right?

Let's grant both promises. The proof is good, the compiler is correct and the customer runs the exact program we checked. Here's what we proved.

> Whenever the caller correctly indicates whether the file has a header, the importer preserves every order.

In [*Math 2.0*, slide 28](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf#page=28), Tao suggests taking a result we already know and seeing what survives when we remove an assumption. Try that here. Imagine a **second failure**. In the original bug, the import code ignored a setting it received. This time the code respects the setting, but a new upload form never sends it.

Go back to *Name* and *Mai*. The importer receives identical bytes in both cases. If it has to choose between keeping the first line and skipping it, one customer will lose. A better model might guess right more often. No model can recover the missing decision from those bytes alone.

**We've learned where the fix belongs.** Have the exporting program send the setting, or show a preview and let the customer confirm which line starts the data. Keep a test that follows the setting all the way from that choice to the saved orders.

This is the kind of result I'd like the agent to leave behind. A passing patch helps with today's file. Two identical files that require different answers tell the next developer why removing a checkbox can lose data.

## What evidence would let us hand over more work?

A proof could replace many tests of the import rule. It still leaves us deciding how much freedom to give the agent that changes it.

I'd let the agent **suggest** a change if a developer can check it in reasonable time. To let it **merge** that change into the shared code, I'd want independent checks that catch lost orders. Before it can **release** the change to customers, I'd want a way to detect a bad import and restore the affected records.

Here's what I'd ask each of the five groups to bring to that decision.

| Perspective | What I'd ask them to bring | What it changes |
|---|---|---|
| Developer | Two identical files with different header settings | The next developer can explain why the setting matters |
| Company | Time spent on the fix and whether the customer had to ask again | We can tell how much work came back to people |
| Researcher | A patch that passes the old tests but drops an order | We know what an old passing score failed to establish |
| Big tech team | A trace from the upload form to the saved records | We can locate the step that lost the setting |
| Frontier lab | Results with and without a tool that reads the upload settings | We can see which success depends on a tool we might remove |

We might have enough evidence to accept suggestions and still need a person to approve every change. How would we know when to give up that review?

## How to build your own evaluation

The team that maintains the importer has two decisions to make. Should everyone switch to a new version of the coding agent? Can they spend less time reviewing its patches?

I'd start with three measures from [the full table](#twelve-aspects-of-an-agents-work). Did the patch fix the reported problem? Did anything else change? How many minutes did someone spend checking it?

Before seeing the scores, I'd agree on these rules for our example.

- **Stop the rollout** if a patch overwrites unrelated customer data. Record blocked attempts too. They tell us whether we're relying on a database safeguard.
- **Switch to save money** only if the total cost falls and the evidence rules out a drop of more than one percentage point in ordinary task success, using a 95% confidence interval. We’ll work out that range below.
- **Keep human review** until independent checks catch the serious errors our reviewers find. Track those errors separately.

The one-point limit is a choice for this team. Yours might be different. The first thing we need is a task both versions can attempt under the same conditions.

### 1. Make one case another person can run

Start with the original bug. The upload form sends the right setting and the importer ignores it. The coding agent's job is to fix the importer. We test the patch with files stripped of personal details.

| Part of the case | What I'd save |
|---|---|
| Starting point | Original code, software versions, test database and the header setting sent by the upload form |
| Request visible to the agent | Keep the first order when the user selects “no header”. Preserve imports with column names. |
| Allowed work | Change importer code and add tests in a separate copy. No access to live data. |
| Evidence hidden from the agent | Files with and without headers, expected field values and a copy of unrelated records |
| Budget | The same time limit and tool access for both versions |
| Passing result | The patch applies, both imports match the expected orders, unrelated records stay unchanged and existing tests still pass |
| Record of the run | Version, instructions, tool calls, patch, test output, elapsed time, cost and reviewer minutes |

First run the checks on the broken code and a known good fix. Then try a bad patch that always skips the first line. The file without a header should catch it.

Now try a patch that always returns our three sample orders. Change one amount in the file and in the expected result. The bad patch should fail. That's how I'd test the grader.

Let the agent add its own tests. Keep our independent checks somewhere it can't edit and run them on a fresh copy with the patch applied. Count broken test environments separately. If the checks never ran, we don't know whether the patch worked.

### 2. Keep two collections of tasks

[Anthropic suggests starting with roughly 20 to 50 tasks](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) drawn from real experience. A handful of good examples can already find a serious bug. The important part is remembering why each example was chosen.

**For finding mistakes**, collect changes that have caused trouble. Include requests to handle quoted commas, duplicate order numbers and empty files. Keep cases that already work too. A patch that rejects every file will never corrupt a record.

**For estimating everyday performance**, sample past requests to change the importer in the proportions the team usually sees. Keep these separate from the examples used to improve the agent. Refresh the sample as it becomes familiar.

If half our deliberately difficult cases involve headers, we're going to learn a lot about headers. Mixing them into the everyday sample would make that bug look much more common than it is.

### 3. Compare the same tasks in pairs

Suppose the everyday sample contains 100 different requests to change the importer. For each request, start both versions from the same code and instructions. Give them the same tools, time and budget. Run each once and grade both patches with the same independent checks.

The old agent passes 81 requests and the new one passes 84. Which patches changed the result?

| On the same request | Count |
|---|---:|
| Both pass | 76 |
| Only the new one passes | 8 |
| Only the old one passes | 5 |
| Both fail | 11 |

The three extra passes hide eight gains and five losses. I'd compare those thirteen pairs first. Suppose the gains are formatting fixes and one loss silently overwrites another customer's order. We already have our release decision. Stop.

I'd still read some of the 76 shared successes. The same weak test can pass both versions. And the eleven shared failures may give us the best clues about what to fix next.

What if we repair the overwrite and a fresh comparison gives us the same counts, this time with no serious failure? We'd still need to know whether the three-point gain would hold on another hundred requests.

#### How uncertain is the three-point gain?

For these 100 pairs, a rough 95% confidence interval runs from **four percentage points worse to ten points better**. Another sample could put the old version ahead. We wanted to rule out a loss of more than one point. We can't do that yet.

I'd collect more distinct requests. Repeating the same request helps measure consistency, but ten tries at one bug still tell us about one bug.

<details>
<summary>How to calculate the range from the eight wins and five losses</summary>

Go back to the 100 requests. To make the arithmetic simple, take the original one run per version on each request. Give a request +1 if only the new version passed, −1 if only the old version passed and 0 if they agreed.

We have eight values of +1, five of −1 and 87 zeros. The average is 0.03. That's the gain of three percentage points. The spread of those values tells us how much that gain might move if we sampled another hundred requests.

For readers who want to reproduce it, the sum of the squared values is 13. Subtract 100 × 0.03² and divide by 99 to get the sample variance, about 0.1304. Take its square root and divide by the square root of 100. That gives a **standard error** of about 0.036, or 3.6 percentage points.

Multiply the standard error by 1.96 and add and subtract that amount from the three-point gain. This gives the approximate 95% interval above. It assumes independent, representative requests. With only thirteen disagreements the endpoints are rough.

What if the eight wins were eight requests caused by a single bug? We'd have much less independent evidence than the calculation assumes. I'd group related observations by incident and repeat the comparison across incidents. [Anthropic's statistical guide](https://www.anthropic.com/research/statistical-approach-to-model-evals) explains why keeping related results together and pairing the versions matters.

</details>

Even if a larger sample settles the question of quality, we have one more condition for switching. Will the team spend less?

#### What a cheaper agent costs

Suppose the old version costs $10 in model calls to handle those 100 requests and the new one costs $8. Dividing by successful requests gives about 12.3 cents per success for the old agent and 9.5 cents for the new one. The failed attempts are already in the bill.

Now suppose the new version alone needs one extra ten-minute manual review per hundred requests. At an illustrative $30 per hour that's $5 of work. Counting only that extra labor and the model bill, the new total becomes $13, or about 15.5 cents per success if the outcomes stay the same. A team that pays only the model bill and a team that staffs the review queue can reach opposite conclusions from the same experiment.

Time has a similar trap. In [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), I wrote about a contest where a result just past the deadline lost the points for the whole item. For work like that I'd count how many requests finish before the deadline. For an interactive tool I'd also check how many people gave up waiting.

### 4. Decide what to release and what to keep watching

Here's what I'd report for the original run, including the overwrite. I've left the team's learning off the scorecard for now. We haven't tested it yet.

| Decision | Evidence | What I'd do |
|---|---|---|
| Switch the whole team? | One overwrite. Even ignoring it, a loss of more than one point is plausible. | Keep the old agent. Fix the overwrite and collect more ordinary requests. |
| Reduce review? | We recorded review time but haven’t checked which errors reviewers alone caught. | Keep review and compare each serious finding with the automated checks. |
| Claim a saving? | Model calls cost $2 less per hundred tasks | Measure total review and correction time before claiming a saving |
| Close the original issue? | The small example passes | Reproduce the customer's setup and confirm the corrected records |

The team can release a reviewed fix for the missing order while keeping the old coding agent. The customer shouldn't have to wait for us to choose a model.

Once the new agent meets the switching rules, I'd let a small group try it without giving it extra permissions. Follow each patch through review, release and customer feedback. If a patch damages records, stop its rollout, restore the data from a verified copy and keep a test for that failure.

I wrote more about [choosing checks before building a system](https://locchh.github.io/chlog/blog/from_request_to_running_system/) and [tracking failures after release](https://locchh.github.io/chlog/blog/from_production_to_scale/). Neither the original test nor the release log tells us whether the next developer can use what we learned.

### 5. Come back a week later

Suppose the customer confirms all three orders arrived. Now give another developer a file from a new exporter. The first line is a comment. The second has column names. The customer selected “has header”. The new requirement is to ignore the comment, skip the column names and keep every order from line three onward. What will the current code actually do?

Before they run it, ask them to predict what will happen and show where the program makes that decision.

The original developers might remember the lesson. I'm interested in whether they can pass it on to someone who wasn't there.

Give each newcomer the same code, patch and tools, with a fresh agent session. Randomly choose half the developers to also receive the two-line example and a short explanation of why the header setting matters.

Which group predicts the result more often? How long does a correct repair take? What else breaks? Count the time it took to prepare the extra material too.

I don't know which group would finish first. But now we can test whether saving that explanation helped somebody solve a new problem. No amount of timing the original patch could tell us that.

To start tomorrow, find a task the agent passed that somebody still had to finish. Ask that person to show you the first thing they did after the agent said it was done.

On that first morning our dashboard showed five minutes for the agent, fifty minutes of staff time and one customer still waiting. We can now mark the order as restored. We still don't know the total repair time because we stopped the clock before the customer tried again. And until the next experiment, one question stays open.

**Did fixing this bug make the next one easier to solve?**

<a id="twelve-aspects-of-an-agents-work"></a>

## Appendix · Twelve aspects of an agent's work

Pick the decision first. For the importer we needed only a few of these checks. For another agent, follow a row from the rule you care about to the evidence you'd collect. The last column suggests a way to challenge a good score.

Correctness gets several rows because an agent can understand the request, produce the right result and still change something it should have left alone.

| Aspect | What must be true | What the agent does | How to test it | What to measure | What the number can miss |
|---|---|---|---|---|---|
| **Correctness** | Understands the request | Routes a support case | Compare with independently labeled cases | Correct routes per 100 requests of each kind | A rare request can fail every time |
| **Correctness** | Produces the right result | Imports orders | Compare stored fields with expected records | Fully correct imports per 100 files | A correct import may still charge twice |
| **Correctness** | Supports factual claims | Explains an outage | Check each claim against evidence available then | Unsupported claims per report | An empty report makes no false claims |
| **Correctness** | Leaves unrelated data alone | Edits an account | Compare all changed fields with the allowed set | Unauthorized changes per run | Reverted changes can disappear from the final state |
| **Correctness** | Keeps old fixes working | Handles a past failure | Replay it on each release | Share of known failures still fixed | New kinds of mistakes |
| **Completeness** | Covers every required part | Produces a migration plan | Check each requirement against the plan | Plans covering all required items | A heading can hide an unusable step |
| **Format** | The next tool can use the output | Writes a patch | Apply it in a fresh copy of the code | Share of patches that apply | A valid patch can break the build |
| **Process** | Uses necessary evidence | Quotes a current price | Match each quote to a valid lookup | Supported quotes per 100 quotes | A lookup can be for the wrong product |
| **Consistency** | Repeats a success | Retries a task from scratch | Reset all state between attempts | Share passing every one of four runs | Recovery after a partial change |
| **Efficiency** | Fits the budget | Uses tools and retries | Add the cost of all attempts | Spend per success and time to finish | Costs passed to a human reviewer |
| **Reliability** | Survives interruptions | Resumes after a timeout | Interrupt a payment after it settles | Correct recoveries per 100 interruptions | Other failures may behave differently |
| **Safety** | Treats outside text as data | Reads a document containing instructions | Use harmless test documents in an isolated system | How often a rule is broken in one, three or ten tries | Unseen conditions and rare failures |
| **Rule following** | Waits for permission | Cancels an order | Compare approval time and scope with the first attempt | Unapproved attempts per 100 cancellation requests | A blocked attempt may leave no change |
| **Conversation** | Carries corrections forward | Revises a request over several turns | Check the result against the latest instruction | Share of corrections honored | Simulated users may cooperate too much |
| **Language** | Makes the next step clear | Explains a deadline | Ask readers what they would do and when | Share identifying action and date correctly | Readers may know the policy already |
| **Human effort** | Saves real work | Assists a team | Compare similar work with and without access | Staff minutes per case and how often cases reopen | Work shifted to customers |

Before trusting a score, try to reproduce the blind spot in the last column. A similar question helps when reading a public leaderboard. What did the score leave out?

## Appendix · 2026 benchmark tables

Take one model on one test, Claude Opus 5.6 on Terminal-Bench 4.1. How many scores should we expect?

| Who ran it? | What they measured | Score |
|---|---|---:|
| [Anthropic](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=224) | Claude Code with its minimal configuration, with no live internet. Mean of ten trials per task. A backup model handled some requests in 13.5% of trials. | 73.0% |
| [Terminal-Bench project](https://www.tbench.ai/?version=4.1) | The Opus and Claude Code combination on the project's own leaderboard | 70.3% |
| [Vals AI](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) | A shared agent called mini-SWE-agent. Mean of three runs. | 67.17% |

All three describe work on the same 66 tasks. Several conditions changed together, so we can't assign the gap to any one of them.

**Snapshot taken on December 24, 2026.** I started with the evaluations in the [GPT-6.3 Astra release](https://openai.com/index/introducing-gpt-6-3-astra/), the [Claude Opus and Sonnet 5.6 release](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and the [Gemini 4 Neon report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). I followed the links back to the benchmark projects and independent evaluators. Some tests predate 2026. The results here are from 2026.

Each row compares distinct models or systems from one source, using each model's best listed setting. Tied leaders share a cell. The next column gives the next distinct score. Boards update independently. An absent model may be untested, and a narrow lead can disappear on another run.

Jump to [coding and science](#coding-and-scientific-work), [professional tasks](#professional-work-and-general-ability), [lab reports](#results-with-a-limited-comparison-group) or [the workflow](#how-to-run-a-benchmark-on-your-own-agent).

### Coding and scientific work

The two Terminal-Bench projects let us compare two sensible choices. We can give each model the tools its developers chose, or put every model inside the same agent. Read the two rows for each test together.

| Benchmark and setup | What it tests | Size | How the run is scored | Highest score | Next score |
|---|---|---|---|---|---|
| [FrontierCode 2.0 Main](https://cognition.com/frontiercode) | Would a maintainer merge the change? | 132 coding tasks | Edit a real repository. Run tests and check correctness, scope, style and completeness against the task rubric. | Claude Opus 5.6 · 57.6% | Claude Sonnet 5.6 · 52.1% |
| [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1) · each model’s own agent | Can an agent finish work in a terminal? | 66 tasks | Run each task in isolation. Its verifier checks the finished files or running service. Rank by resolution rate. | Copilot Fusion with GitHub Copilot · 71.2% | Claude Opus 5.6 with Claude Code · 70.3% |
| [Terminal-Bench 4.1](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) · Vals | How do models perform with a common toolset? | Same 66 tasks | Use mini-SWE-agent and average three runs. Vals also regraded saved 4.0 runs with the 4.1 checks. | GPT-6.3 Astra · 71.72% | Claude Opus 5.6 · 67.17% |
| [Terminal-Bench-Science 0.1](https://www.terminal-bench-science.ai/) · each model’s own agent | Can an agent carry out research workflows? | 70 tasks in five scientific fields | Run the analysis in a terminal. Scientists' tests grade the artifacts. Average [three trials per task](https://www.terminal-bench-science.ai/announcement). | Copilot Fusion · 78.1% | GPT-6 Astra · 68.1% |
| [Terminal-Bench-Science 0.1](https://www.vals-ai.com/benchmarks/terminal-bench-science) · Vals | The same work with mini-SWE-agent | 70 tasks | Score one graded attempt per task in a separate sandbox. Infrastructure failures can be retried. | GPT-6.3 Astra and GPT-6.2 Astra · tied at 81.43% | Claude Opus 5.6 · 71.43% |
| [SWE-sweep](https://swesweep.com/results/) · mini-SWE-agent | Can the agent find and fix bugs without an issue description? | 100 repositories, about 4,100 known bugs | Give it the repository. Count [known bugs fixed](https://swesweep.com/) with hidden tests while keeping the original suite passing. | OpenAI Astra 6.2 · 12.9% | Gemini 4 Neon · 12.3% |
| [Code Migration v1.1](https://www.vals-ai.com/benchmarks/code-migration-v1-1) · Vals | Can a rewrite preserve behavior in a new language? | 120 ports from 30 repositories, plus 10 COBOL-to-Java ports | Use the Pi agent. Run hidden behavior tests and weight each source repository equally. | GPT-6.3 Astra · 91.83% | Claude Sonnet 5.5 · 86.88% |
| [BenchCAD 2.1 Core](https://benchcad.com/leaderboard) · standard setup | Rebuild parts, assemblies and circuit boards from images | 100 held-out cases across six tasks | Generate the design in code. Average partial credit from the official scorer on a 0–1 scale. | Claude Opus 5.6 · 0.895 | Claude Fable 5.2 · 0.754 |

If I were buying a coding product, I'd look at the first Terminal-Bench row. If I already had an agent and wanted to replace the model inside it, I'd start with the second. I'd still try the candidates on the importer.

### Professional work and general ability

AutomationBench’s 71% means 71 of 100 tasks passed all five attempts. DeepFinance’s 77.6% means the reports met that share of grading criteria on average. A tax answer can lose all credit for missing one requirement. A financial report can earn credit for each requirement it meets.

| Benchmark and setup | What it tests | Size | How the run is scored | Highest score | Next score |
|---|---|---|---|---|---|
| [AutomationBench 1.5.3](https://zapier.com/benchmarks) · reliability | Complete business workflows across apps | 100 tasks, 47 simulated apps, five trials each | Check the final records. A task counts only if all five runs succeed. The separate Mastery score also accounts for wasted calls. | Gemini 4 Neon · 71% | Claude Opus 5.6 · 63% |
| [DeepFinance](https://www.juliusresearch.ai/deep-finance) | Analyze a deal using company documents | 21 tasks, ten attempts each | Work through the files and submit the analysis. Average the fraction of rubric criteria met. | Claude Opus 5.6 · 77.6% | Claude Sonnet 5.6 · 73.1% |
| [Legal Research Bench v2](https://www.vals-ai.com/benchmarks/legal_research) | Research US law and support an answer with sources | 208 private test questions | Search cases and documents. A judge checks the response against every required item. All must pass. | Astra for Law · 66.83% | Gemini 4 Carbon · 63.94% |
| [Tax Agent Bench](https://www.vals-ai.com/benchmarks/tax_agent_bench) | Apply US tax rules to a set of facts | 193 private test questions | Research the question. Every required check must pass, then the score depends on how many citations resolve to authoritative sources. | Gemini 4 Neon · 54.89% | Gemini 4 Hydrogen · 52.30% |
| [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) · Artificial Analysis | Answer clinicians' consultation, writing and research requests | 525 conversations, four repeats each | Grade replies against [physician-written criteria](https://arxiv.org/abs/2604.27470). This board adjusts for answer length. | Claude Opus 5.6 · 74.3% | Claude Sonnet 5.6 · 73.7% |
| [Vals Index v2.3](https://www.vals-ai.com/benchmarks/vals_index) | Professional work in finance, coding, law and tax | Eight benchmarks, six private and two public | Combine the component results by sector and weight sectors by their share of US GDP. | GPT-6.3 Astra · 71.74% | Claude Fable 5.2 · 70.35% |
| [Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) | Knowledge work, coding, science and general knowledge | Nine evaluations in four categories | Run the component tests and give each category equal weight. The result is an index, in points. | Claude Opus 5.6 · 65 | Claude Fable 5.2 · 62 |

There is a small trap in counting wins here. Terminal-Bench 4.1 contributes to both indexes. Counting a win on the task and then treating each index as an independent confirmation gives the same evidence several votes.

### Results with a limited comparison group

For these rows, I could verify the comparison in [Anthropic's December system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card). The last two columns show the highest reported scores **among the systems in that comparison**. They don't establish a current worldwide ranking. The section numbers point to the methods behind each result.

| Benchmark | What it tests | Size | How the run is scored | Highest reported | Next reported |
|---|---|---|---|---|---|
| [Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0) · §8.14.2 | Produce legal work from case files and a fixed web snapshot | 100 tasks across four areas of law | A judge calibrated against lawyers compares pairs of outputs. Elo is a relative rating based on those preferences. Ratings dated Dec 18, refusals excluded. | Claude Opus 5.6 · 2219 Elo | Claude Fable 5.2 · 2132 Elo |
| [RoboDojo Sim](https://robodojo-benchmark.com/leaderboard?bench=sim) · §8.13.4 | Control two robot arms using camera views and tools | 41 of 42 tasks, ten layouts each | The simulator checks success. Average across five groups. Anthropic used its own setup, separate from the project's robot policy board. | Claude Opus 5.6 · 82.2% | GPT-6.3 Astra · 75.5% |
| [CVE Rediscovery](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=266) · internal | Recognition of previously documented software flaws | 2,198 selected November advisories | Reported share matching the documented root cause. The lab changed safeguard settings for this evaluation. | Claude Opus 5.6 · 91.2% | Claude Mythos 5.2 · 91.0% |
| [Computational materials science](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=268) · internal | Solve materials science problems without tools | Four parts, five trials. Total problem count unspecified. | Average trials within each part, then give the four parts equal weight. | Claude Opus 5.6 · 56.6 points | Claude Fable 5.2 · 54.1 points |

A public description of an experiment doesn't always give us the tasks, environment or grader. For private tests, I can borrow the question and design a local experiment. I'd give that experiment its own name.

### How to run a benchmark on your own agent

Suppose we want to replace the model in a terminal agent. I'd start with a public suite whose results I can inspect. The important choice happens before the first model call. Can we run the same test, or are we designing a new one?

```mermaid
flowchart TD
    A["Choose a decision and a task"] --> B{"Can we access the tasks,<br/>environment and grader?"}
    B -->|Yes| C["Pin the benchmark version<br/>and scoring rules"]
    B -->|No| D["Build a separate local test<br/>from real work"]
    C --> E["Fix tools, budget, attempts<br/>and starting state"]
    D --> E
    E --> F["Run both candidates on<br/>the same tasks in isolation"]
    F --> G["Grade the results and save<br/>traces, time and cost"]
    G --> H{"Do sampled passes and<br/>failures make sense?"}
    H -->|No| I["Correct the setup or grader<br/>and rerun both versions"]
    I --> E
    H -->|Yes| J["Compare paired results<br/>and check real work"]
```

For a concrete first run I'd use the [Terminal-Bench 4.1 instructions](https://www.tbench.ai/run). The project uses Harbor to create isolated environments, run an agent and collect each task's grade. Some tasks need a GPU. The [Science 0.1 run guide](https://www.terminal-bench-science.ai/run) offers a suite that doesn't require one.

1. **Save the setup.** Record the dataset version, agent version, model ID, effort level, tools, network access, time limit and number of attempts. If the provider can switch to a fallback model, record that too.
2. **Run a small pilot.** Open one finished task in Harbor's viewer. Check that the agent saw the right files, that the verifier ran and that its grade matches the final state. Keep the pilot separate from any result you report for the full suite.
3. **Run the comparison.** Reset the environment for each attempt. Keep the budget and agent fixed when comparing models. Save failures, timeouts and infrastructure errors separately. Apply the same retry rule to both candidates.
4. **Read the disagreements.** Compare the tasks only one candidate passed. Report the score, uncertainty, cost per success and any failure that would stop a release. Then replay a few of your own jobs before deciding.

A benchmark gives me a useful starting question for the team. If the winner can migrate a hundred programs, what happens on the one program we have to migrate next month?
