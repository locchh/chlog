---
title: "How to Evaluate AI Agents"
description: "How developers, companies, researchers, big tech and frontier labs test agents. What Lean and Rattle can verify, what a passing score misses and how to build your own evaluation."
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
---

Suppose an AI agent fixes a bug in five minutes.

How long did the fix take?

The developer who wrote the issue spent twenty minutes preparing a small example the agent could run. Another developer spent half an hour reviewing the patch. The tests passed. The next morning, someone from support asked why the same bug was still happening to a customer.

Suppose the agent worked alone during those five minutes. I can imagine three perfectly honest reports about this job.

- The agent finished in five minutes.
- The team spent fifty minutes of human work on the fix.
- The customer is still waiting.

Which one would you put on a dashboard?

## Why a passing score is hard to interpret

For a long time, a working patch told us a little more than what had changed in the code. Usually somebody had reproduced the failure, tried a few explanations and worked out why one of them fit. If a similar bug turned up a week later, that person knew where to look.

Of course, people have always fixed bugs by accident. But it was quite reasonable to expect that, in the course of fixing a difficult bug, somebody on the team would learn something about the system.

Now imagine an agent that can produce a hundred candidate patches overnight and keep the first one that passes the tests. In the morning we have a working patch. What else do we have?

In [*Math 2.0*](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf), Terence Tao asks what happens to mathematics when finding a proof gets much easier. A problem can be valuable for what people learn on the way to solving it. I think something similar happens in software.

**Getting the fix and learning why it works used to happen together often enough that we could measure one and take the other for granted.**

The two can come apart in either direction. We might accept a patch nobody understands. We might also ask the agent to find the smallest example that breaks our explanation, and learn something in five minutes that would have taken us days to notice.

How would we tell which of those two things was happening on our team?

An **evaluation**, or **eval**, is a repeatable way to find out how well a system does a job. We give it a task, observe what happens and use some rule to judge the result. The rule might be a unit test, a comparison with a database or a decision by a person who knows the work. The **grader** is the program, model or person that applies the rule.

That sounds simple until we have to say where the job begins and ends. I find it helpful to look at the people doing the evaluation. Each has a different decision to make.

| Who is asking? | What decision do they have to make? |
|---|---|
| [An individual developer](#how-developers-turn-a-familiar-task-into-a-test) | Would I use this agent again tomorrow? |
| [A company](#how-companies-find-out-if-the-work-got-easier) | Should we change how the team works? |
| [A researcher](#how-researchers-test-the-test) | Would the evidence still hold if someone challenged the test? |
| [A big tech team](#how-big-tech-keeps-checking-after-release) | Can we catch new failures across thousands of different conversations? |
| [A frontier lab](#how-frontier-labs-deal-with-tests-that-stop-working) | What can we still learn when the best systems outgrow a benchmark? |

One engineer can ask all five questions. After looking at them, I'd like to try a thought experiment. Suppose the agent could [prove its solution correct](#from-testing-examples-to-checking-proofs). How much of our evaluation could we then throw away?

For the practical side, I've collected [twelve aspects to measure](#twelve-aspects-of-an-agents-work), [a worked example of a release decision](#how-to-build-your-own-evaluation) and [the 2026 benchmark tables](#appendix--2026-benchmark-tables).

## How developers turn a familiar task into a test

A public **benchmark** is a shared set of tasks and scoring rules. A developer has one advantage over the leaderboard that comes out of it. They know what an annoying afternoon looks like.

Take a small job you do often enough to recognize a good result. It could be finding the change that broke a build, upgrading a dependency or writing a database migration. You probably know several ways a solution could look good and still leave you with an hour of work.

[Simon Willison asks models to draw a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle). You can look at the drawings yourself. Does the bird sit on the bicycle? Do the feet reach the pedals? One familiar request lets you notice differences you didn't think to specify. It also makes a poor estimate of performance on the next thousand drawings.

I like this as a first experiment because you can discover what you care about while looking at the output. With a coding agent the equivalent might be reading a patch and realizing that, yes, the bug is gone, but the agent has changed the way other programs have to call your code. Now you know something to check on the next run.

### From a good answer to a usable edit

[Aider takes a step toward a repeatable product test](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md). It gives the model coding exercises and runs the resulting code. A subtle part of the test is whether Aider can apply the edit the model sends. A correct solution sitting in a chat message is little help to an editor that can't save it.

Why should the file format count against a model that understood the problem? Because the developer is choosing a tool to edit files. If the developer has to copy the answer out of the chat and repair it by hand, we've just found part of the missing fifty minutes.

A **model** reads the context it receives and proposes a response or an action. The surrounding software supplies instructions, shows it files, runs tools and returns the results. That software is often called the **harness**. Together they can act over several steps as an **agent**.

Suppose an agent fails to fix a bug. I'd want to separate at least these possibilities before changing the prompt.

| What I see | The next thing I'd check |
|---|---|
| It edited the wrong file | Did the search tool return the right file? Did the model see it? |
| The proposed change looks right, but the file is unchanged | Did the editor accept the patch? |
| The file changed and the tests passed | Did we run the test that reproduced the customer's failure? |
| The customer can still reproduce the bug | What differs between the customer's setup and our example? |

One score can hide four completely different jobs for tomorrow. A record of the steps, called a **trace**, helps us decide which job we actually have.

### The smallest test I'd keep

Imagine the customer imported a file of comma-separated values (CSV) and lost the first row. The developer's example contains a header. The customer's file doesn't. An agent that always drops the first row passes the developer's test.

I'd keep two tiny files with the same three orders. One starts with column names. The other starts with the first order. Suppose our importer supports both and the caller tells it whether a header is present. Both imports should produce the same three orders.

That pair does more than give us a second example. It separates two possible explanations for the first success. Did the agent implement the header option, or did it just skip a line?

Next I'd try changing something irrelevant, like the names of the customers. Then I'd try a change that should matter, like a quoted field containing a comma. I'll often learn more from the first case where the result surprises me than from the next ten that pass.

This is how I'd start as one developer. Find a useful failure, keep a small way to reproduce it and make the next run cheap. The weakness is that my collection gradually becomes a very good record of what annoyed *me*. How much does it tell us about the work of a whole team?

## How companies find out if the work got easier

A company can answer that question by looking at work people have already done. **Replay** means reconstructing what was known at the beginning of a finished job and letting the agent try it.

On [Anthropic's launch page](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), an engineering director at Klarna describes replaying nine production investigations. The new model reportedly won all nine. What I find useful is the second thing they counted, unsupported claims. An invented explanation sends an engineer off to check something that never happened. Nine selected cases on a vendor's page tell me little about the next incident. They give me a very good idea for a test.

### What a replay has to forget

Take one of those investigations. Today the incident ticket contains a timeline, the root cause and a link to the fix. Give an agent today's ticket and ask it to diagnose yesterday's outage. What did you just measure?

I'd pick a time, say ten minutes after the first alarm. Restore the code and the observations available then. Put the later diagnosis somewhere only the grader can read. If the original dashboard can't be restored, save the responses to the queries you can reproduce and record what the replay leaves out. A missing dashboard can make a good investigation impossible.

There's a harder question. Suppose the agent finds a different way to restore service from the one the original engineer used. Should we mark it wrong?

I'd keep the original incident report as evidence of what happened. Then I'd ask the engineer to describe what a useful investigation at that point in time could have established. The two can be quite different.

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

I'd start by timing the work we expect to save. For the CSV bug, include preparing the issue, running the agent, reading the diff, checking the customer file and handling a reopened ticket. Keep elapsed time and human effort separate. Two people reviewing together for ten minutes use twenty minutes of staff time.

For a team trial I'd randomly assign eligible issues to the current workflow or the one with the agent. Make sure both groups include comparable kinds of work. Agree beforehand on what counts as finished and how long to watch for reopened issues. Keep abandoned jobs in the report. Otherwise an agent can make the average time look wonderful by driving people away from the hardest jobs.

### Which jobs belong in the sample?

[METR measured difficulty in human time](https://arxiv.org/abs/2503.14499). They timed experts, then estimated the task length at which an agent succeeded about half the time. In their study, Claude 3.7 Sonnet's estimate was around 50 minutes. That's how long a human expert would typically take on those tasks. It tells us neither how long the model ran nor whether it can do half of someone's working day.

The useful idea for a company is to keep some description of the work alongside its count. For a support team I'd separate routine questions, investigations across several systems and requests that need approval. For a software team I'd distinguish a one-file edit from a change that needs agreement across services.

Imagine a team with 90 routine tickets and 10 difficult ones. One version resolves all 90 routine tickets and none of the difficult ones. Another resolves 85 routine tickets and five difficult ones. Both resolve 90%.

If a routine ticket takes a person two minutes and a difficult one an hour, the first version could save 180 minutes and the second 470. That's an illustrative estimate assuming every successful resolution removes all that work and failed attempts cost nothing. The trial tells us how unrealistic those assumptions are.

But before we multiply anything by minutes saved, how did we decide those 90 tickets were resolved? If the ticketing system closes a conversation when the customer stops replying, an agent that frustrates people into leaving might look very productive.

## How researchers test the test

I'd like to know the score of the worst agent we can think of. Start with one that never replies. If it earns credit, open the cases it passed.

That experiment was run on an early version of τ-bench, a test of customer service agents. [Researchers ran an agent that did nothing](https://github.com/uiuc-kang-lab/agentic-benchmarks). It scored 38% in their experiment. Some requests couldn't be granted, and the database ended up exactly as it should. The team published a patch for that version.

For a request the company has to refuse, an unchanged account may be exactly right. The customer also needs an explanation and, sometimes, an alternative. The database can tell us only part of that story.

Researchers call this a question of **validity**. Does the measurement support the claim we're making? “The account was unchanged” is a claim we can check directly. “The customer was helped” needs more evidence.

### Three ways to challenge a passing result

The do-nothing agent is a **baseline**, a deliberately simple alternative that tells us how much credit comes cheaply. I'd try two more.

| Substitute for the real agent | What a surprisingly high score might reveal |
|---|---|
| Return an empty answer | The grader checks only that nothing went wrong |
| Always choose the most common action | A rare but important decision barely affects the score |
| Repeat the request in a polished reply | The judge rewards familiar words or tone without checking the result |

I'd also try to break the grader with a good answer. Give it two correct solutions that follow different paths. If it accepts only the one the test author happened to write, we may be measuring imitation.

[Princeton's Holistic Agent Leaderboard study](https://arxiv.org/abs/2510.11977) takes the comparison further. The researchers used a [common harness](https://github.com/princeton-pli/hal-harness), recorded what agents did and inspected the records. They found agents looking up the benchmark itself. They also found cases where spending more effort on reasoning hurt accuracy. Both are reasons to keep the record of a run alongside its score.

This is one reason to keep successes as well as failures when investigating a benchmark. When everyone optimizes for it, an unexpected way to get credit can be very valuable to discover.

### How much can we settle with code?

For a small import we can compare every field of every order. That's unusually good evidence. Even there, someone had to decide what should happen to a repeated order ID or an empty cell. A program can check a decision very precisely after someone has made it.

For work that depends on judgment, I'd start by asking people to grade the same examples independently. Where do they disagree?

For example, give two experienced support engineers a long but accurate explanation of a cancellation policy. One likes the detail. The other worries that the customer will miss the deadline buried in paragraph six. Before averaging their ratings, I'd ask them to point to the part of the answer that changed their mind. We might discover a much clearer rule. A customer facing a deadline should be able to find the last day to act.

### When a second model does the reading

Once we have a rule like that, we can ask a **judge model** to read many replies. There's some evidence for doing this. [A study of chat assistants](https://arxiv.org/abs/2306.05685) found over 80% agreement with human preferences in its setting. The same study found biases toward longer answers, particular positions and the judge's own answers.

I'd start with [one failure per judge](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md). Give it the policy, the customer's question and the reply. Ask whether the deadline is present and unambiguous, and ask it to quote the words it used as evidence. Then [compare its decisions with human labels](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) on replies it hasn't seen while we were adjusting the prompt.

Imagine people approved 90 of 100 replies. Here are two possible judges.

| What we measured | Always approves | Reads the reply |
|---|---:|---:|
| Accepts good replies | 90 of 90 | 82 of 90 |
| Catches bad replies | 0 of 10 | 9 of 10 |
| Agrees with people overall | 90 of 100 | 91 of 100 |

One point separates them. One judge misses every bad reply. The other catches nine but sends eight good replies for unnecessary review. If a human has to read all 17 flagged replies, we should budget for that work too.

Ten bad replies give a rough estimate. One different decision moves the catch rate by ten percentage points. I'd deliberately collect more bad replies to study what the judge misses. To estimate the actual review queue, I'd go back to the real mix of good and bad replies.

Read the instructions even for a built-in judge. [Microsoft's task adherence prompt](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty) says “When uncertain, default to score 1 (pass).” That may save a lot of false alarms. For a purchase where consent is unclear I'd send the case for review. The [Azure evaluation library](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) lets a team supply its own checks.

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

These experiments give us a better reason to trust a score under controlled conditions. Real users have a habit of changing those conditions in the middle of a conversation.

## How big tech keeps checking after release

Suppose a support assistant asks “Do you want me to cancel the order?” and the customer says yes. Tomorrow a new version asks “Would you like to keep the order?” The recorded “yes” now means the opposite. An exact replay of the conversation would test a customer who no longer makes sense.

[Amazon describes how it tests a customer service agent](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) that sends customers to specialist agents. The team starts with anonymized historical queries and the known intent. A second model plays the customer. The team checks both the intent the agent inferred and where it routed the request.

I'd give a simulated customer a goal and a few private facts. For instance, they want a replacement before Saturday and will accept a refund only if delivery would take longer. Keep the intended tool calls out of that description. Otherwise the simulated user may spend the conversation coaching the agent through the test.

Then read some conversations. Does the customer always volunteer the order number? Do they patiently answer the same question five times? If so, we've created a customer most companies would love to have.

### What a trace can tell us that a reply can't

Suppose we want to test whether an agent gets permission to cancel an order. Here's a deliberately bad run.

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

[Google's agent evaluation guide](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) describes ways to compare tool sequences. [The newer τ-bench scoring rules](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) distinguish a reference sequence used to produce the expected state from the checks a task actually requires. I'd borrow that distinction. A reference run proves there's at least one way through the task. It takes a separate argument to say a particular step is necessary.

An [AWS pricing exercise](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) illustrates the opposite trap. An agent can skip the lookup and invent a plausible price. A check that runs only when the pricing tool is called never sees the missing call. Start with all requests that require a live price. Then ask how many have evidence of a lookup. Choosing what goes in the denominator is part of writing the test.

### What Microsoft, AWS and Google make observable

A simulated customer can help us test a known failure before release. To find the ones we missed, we need to sample real conversations. [Microsoft's guide to running agents](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) and [AWS's guide to live evaluation](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) both connect tests before release to samples of production work. The useful question when choosing the tools is which part of the request each can observe.

| What I need to see | Where I'd start | What I'd still supply |
|---|---|---|
| Did the assistant follow the task and explain the result clearly? | [Microsoft Foundry's agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) | Our policy, examples of failures and a check against human decisions |
| Did the whole session work, including intermediate tool calls? | [Amazon Bedrock AgentCore's session sampling](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) | Links from a session to the order and payment records |
| Did a change in the code break a known sequence of decisions? | [Google ADK's test cases and tool checks](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) | Alternative valid paths and the steps that must happen in order |
| Can we run the same experiment across different models ourselves? | [The Inspect evaluation framework](https://github.com/UKGovernmentBEIS/inspect_ai) | The task environment, starting data, budget and grading rules |

Even if a tool can see every message, it won't know about a charge that settled an hour later unless we connect the records. I'd assign an ID to each request, keep the version of the agent and policy in force, and use that ID to connect later events. Keep personal data out of the test set and limit who can read the original records.

It's worth separating the guidance a company publishes for users of its tools from evidence about how it evaluates its own product. Amazon's routing example describes a particular system. The availability of a Microsoft or Google evaluator tells us what we can implement. It doesn't tell us what threshold another team uses to approve a release.

### How a production failure becomes a test

Suppose [the monitoring dashboard](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) shows normal response times and few errors. Meanwhile support notices more calls about missing refunds. Follow one request all the way through.

The customer cancelled an order. The store accepted the cancellation and queued a refund. The agent told the customer the money was back in their account. The payment service rejected the refund the next day.

Which part failed? The cancellation worked. The promise was wrong the moment it was made. The refund failed later. A grader that runs when the chat closes can catch the promise if it knows what “queued” means. It can't know the next day's outcome yet.

I'd add three cases to the offline test. In one the refund is pending, in one it settles, and in one it fails. Check the wording at each stage and who takes responsibility for the failure. In production I'd separately count refunds still unresolved after the promised time. That count needs a follow-up job, even on days nobody opens the chat again.

Before exposing a fix to users we can run the new agent alongside the old one on copies of incoming requests. This is often called a **shadow run**. Give it read-only access or simulated tools so it can't issue a second refund. We can compare the two recommendations. Only the live version gets a real reply from the customer.

After release I'd sample ordinary sessions at random and separately inspect every reported duplicate charge or missed refund. Keep track of how the samples were chosen. Reviewing every complaint is sensible for finding bugs. Treating that collection as a random sample would make it look as though everybody complained.

The feedback loop works as long as we can recognize the next failure. But suppose almost every system passes the old cases, and the few failures left keep turning out to be mistakes in the test. What do we build next?

## How frontier labs deal with tests that stop working

A lab building a new general-purpose model has a peculiar problem. It wants a test stable enough to compare generations of models. If the models improve, the very same test may become useless for telling them apart.

Imagine two agents that both pass 99 of 100 tasks. We could spend a great deal of money finding out which one deserves the last point. I'd first like to read the last task.

### OpenAI and the failures left over

A young coding benchmark may have plenty of tasks that models genuinely can't solve. As models improve, those easy-to-recognize failures become less common. What's left in the failure pile?

In [OpenAI's review of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), researchers examined 27.6% of the dataset, concentrating on problems models often failed. At least 59.4% **of that selected subset** had flawed tests that could reject a correct solution. Applying that percentage to the whole benchmark would repeat the sampling error we are trying to avoid.

In [a separate audit of SWE-Bench Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), OpenAI estimated that roughly 30% of tasks were broken. The methods and task sets differ. I'd read the audits for how the researchers investigated suspicious failures before I'd compare the two percentages.

What if we move away from coding exercises and ask for work a professional would deliver?

Sometimes a person has to judge what a good response looks like. [OpenAI's GDPval](https://openai.com/index/gdpval/) uses work from 44 occupations and asks experts to compare deliverables without knowing who produced them. Hiding the author removes one reason for preference. It doesn't settle what matters to a particular customer.

That trade is worth noticing. We get closer to the work people care about, and we give up some of the convenience of running a test suite. Someone has to recruit experts, decide what information they get, resolve disagreements and pay for another round of reviews when the model changes.

There's a further limit. A well-written document delivered to an expert for grading tells us about the document. It doesn't tell us how many meetings, revisions and decisions it took a team to put the document to use. That's the company question again.

### Anthropic and the cost of a wrong answer key

An expert can disagree with another expert. Could we avoid that problem by choosing a task with a numerical answer?

[CORE-Bench](https://github.com/siegelz/core-bench) asks agents to reproduce results from research papers. [Anthropic describes one rejected answer](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). The agent gave 96.12. The grader expected 96.124991…

Had the task asked for two decimal places, 96.12 would have been exactly right.

The researchers also found unclear tasks and results that varied between runs. After repairs and a less restrictive harness, the reported score for Claude Opus 4.5 rose from 42% to 95%. That's a 53-point change with the same model. We can't divide those points between the grader fixes and the new harness from that comparison alone.

For a figure in a scientific summary I might accept a rounded value. For the number of records imported from a customer file I want an exact count. Deciding the tolerance belongs to the person specifying the task. A grader that quietly chooses for us can change which system wins.

Successes age too. A public problem and its solution may have found their way into training data or become easy to retrieve. Anthropic even [left an answer available deliberately](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and checked whether agents used it without saying so. That turns a weakness of the test into a new question we can investigate.

For my own test I'd periodically take a sample from **both** piles. For each failure, could a good solution have failed this check? For each success, how little could the agent have understood and still passed?

### Google DeepMind and the tools behind the score

Even a perfect answer key leaves another question. Which part of the system did the work? A developer choosing an editor and a lab comparing models can reasonably want different answers.

[Google DeepMind ran SWE-sweep two ways](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). First each model used its provider's coding tools. Then all three used the same simpler setup, Mini-SWE. The percentages below are the benchmark's weighted scores across parts of the tasks. A score of 39% doesn't mean that the agent found 39% of all bugs in a real project.

| Setup | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---:|---:|---:|
| Each provider's harness | 39.0% | 10.1% | 8.3% |
| Shared Mini-SWE harness | 12.8% | 3.6% | 11.6% |

The gap between Gemini and GPT went from 30.7 percentage points to 1.2. Claude and GPT changed places. Google describes a tool that lets several agents search different parts of a codebase at once. That's a plausible advantage here. Several things changed together, so these numbers can't tell us how much credit that one tool deserves.

Which row is fair? If I'm paying for a complete coding product, I want the useful tools included. If I'm replacing the model inside an agent I've already built, I care much more about the second kind of test, run in my own setup. Even a shared harness may suit one model better than another.

### What a launch table leaves out

A public comparison like this helps me narrow the field. The trouble starts when I read a row of numbers as if every entry came from one controlled experiment.

For example, Google's report explains that many competitors' numbers come from the providers themselves. [OpenAI's Astra announcement](https://openai.com/index/introducing-gpt-6-3-astra/) puts cost per task beside many results. That's helpful until I want to know what the job costs with my long conversations, my slow tools and my retry policy. [The GPT-Ada preview](https://deploymentsafety.openai.com/gpt-ada) also makes assumptions about who has access. Users in a restricted enterprise trial can behave quite differently from anyone who finds a public chatbot.

Even the choice of which run to report matters. [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) describes how providers could test variants privately before releasing one. The authors identified 27 private variants from Meta before the Llama 4 release. If I try 27 prompts on my own small test and show you only the winner, I've created the same problem on my laptop.

And sometimes a higher score and a new risk have the same cause. Take persistence. If the first way of doing something fails, I'd like a coding agent to try another way. If the obstacle is that I haven't given it permission, I'd like it to stop.

OpenAI describes just this tradeoff in its [report on GPT-6.3 Astra](https://deploymentsafety.openai.com/gpt-6-3-astra). Compared with the previous model, it was more persistent. It completed more tasks when workarounds were allowed. When it needed permission, it was also more likely to go ahead without asking.

Is the new agent better? We could change the answer by changing the proportion of tasks where workarounds are allowed. I'd rather see the results side by side. Can it persist when it should and stop when it must?

That question brings us all the way back to the developer with two small CSV files. One case shows a useful behavior. The second tells us whether the behavior changes when it should. What about all the files we didn't try?

## From testing examples to checking proofs

Suppose we could settle the question for every file our importer accepts. No matter how many orders there are, no matter what the first customer is called, the importer always keeps the first order.

Would you close the issue?

I'd like to say yes. Before deciding, I'd ask to see the exact sentence we managed to prove.

### How OpenAI uses Lean to check a mathematical claim

There's a good reason to look at mathematics here. [OpenAI describes what happened when its existing math tests became too easy](https://github.com/openai/math). The lab gave a model open research problems. This creates a small difficulty for anyone building an eval. Where do you get the answer key to an unsolved problem?

For some questions, you can ask for something better than an answer key. Ask for a proof that someone else can check without having to discover it again.

**Lean** is a programming language and proof assistant. You can write a precise statement in Lean and construct a proof of it. A person, an AI model or a combination of the two can do the searching. Lean's [kernel](https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/) is the small part of the system that checks whether the resulting proof follows the rules of its logic.

Here's how I'd use Lean in an evaluation. There are two checks at the bottom. The second is easy to forget if the first one succeeds.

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

I find that qualification useful. It tells a reader where further checking would strengthen the result. Across OpenAI's larger collection, the manuscripts have different levels of verification. Its [record of corrections and withdrawals](https://github.com/openai/math/blob/main/history.md) is worth reading alongside the results.

### How Anthropic's Rattle connects a promise to a running program

A proof about an algorithm still leaves a software engineer with a question. Does the executable we give the customer actually run that algorithm?

[**Rattle**](https://github.com/anthropics/rattle) is Anthropic's experimental programming language for writing programs together with proofs about their behavior. It looks a little like Rust. Its proof assistant is called **AnTT**. One aim is to let an agent do much of the work of constructing a proof while a separate checker verifies the result.

A Rattle function can have a **contract**. The `requires` part says what must be true when the function is called. The `ensures` part says what the caller can count on in return.

Take a function that reads an item from a list. The caller has to show that the position exists. The function has to show that it returns the item at that position. Both sides have work to do. If the list is empty, the caller can't justify asking for the first item.

How does that promise get all the way to an executable? Rattle translates the source into a simpler internal form called **MIR**. That's where the program has a precise mathematical meaning. Two pieces of reasoning meet there.

```mermaid
flowchart TD
    S["Rattle source"] -->|Trusted translation| M["Internal program<br/>MIR"]
    C["Contract<br/>requires and ensures"] --> P["AnTT checks proofs about<br/>the internal program"]
    M --> P
    M --> B["Compiler backend produces<br/>x86 Linux machine code"]
    B --> V["Backend proof connects the code<br/>to the meaning of MIR"]
    P --> G["Contract holds for the executable<br/>under the stated assumptions"]
    V --> G
    X["Model of the processor<br/>and operating system"] --> V
```

One proof connects the contract to the internal program. The other shows that compiling the program preserves its meaning on a model of the machine. If either connection is missing, we have less reason to trust the bytes that will actually run.

Anthropic's [small verified compiler](https://github.com/anthropics/rattle/blob/main/rattle/examples/exprc/README.md) makes this concrete. Give it an expression like `(1 + 2) × 7`. A simple interpreter calculates 21. The compiler takes a longer route. It produces an executable that prints 21 when run. The proof connects the two routes for the expressions covered by the theorem. The authors also built [a Lean version of the same example](https://github.com/anthropics/rattle/tree/main/x86-model/x86-demo).

I like the choice of an interpreter as the specification. I can read a short description of what addition and multiplication mean. I'd have a much harder time reading the machine instructions and deciding whether some clever optimization changed the answer.

There are limits to the claim. Rattle trusts the translation from source to MIR. The match between the machine model and real hardware and Linux has been tested. It remains an assumption in the proof. Anthropic [lists other assumptions and known gaps](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) and warns against production use of this research preview.

### What if the proof succeeds and the customer is still right?

Let's grant ourselves a perfect checker and a correct compiler. Go back to the importer and suppose we've proved the following.

> Whenever the caller correctly indicates whether the file has a header, the importer preserves every order.

Now remove one assumption. The customer drops a file into a folder. Nobody tells the importer whether it has a header. Can we keep the promise?

Imagine a file with one text column. The first line says *Name*. The second says *Mai*. In one file, *Name* is the column heading. In another, *Name* is the first value somebody entered. The two files are identical, byte for byte.

In the first case the importer should keep one value. In the second it should keep two. If it sees only those bytes, what could it possibly look at to tell the cases apart?

We could spend a month improving the agent's ability to guess. We could also ask the exporting system to include the missing information, or let the customer preview the first row and confirm how to treat it. The proof helped us discover a decision that belongs in the design of the product.

**A good use of an agent that can prove things is to ask it which assumptions we can afford to lose.** Ask for a proof with one assumption removed. If it gets stuck, ask for two inputs that would need different answers despite looking identical to the program. Failure to find a proof settles very little. A pair like the one above can settle the design question in a minute.

## What the five perspectives give us together

So how much of the evaluation could we throw away? With that proof I'd retire a lot of tests that exercise the same property under the same assumptions. I'd keep the tests that tell us whether real files meet those assumptions. And I'd like to know who notices when an exporter changes its format.

Suppose we put the developer, the support lead, a researcher, a platform engineer and a model builder in the same room. Give them the code change from the beginning and let each person add one piece of evidence to the report.

| Perspective | What I'd ask them to bring | What it changes |
|---|---|---|
| Developer | A failing example and the smallest variation that makes it pass | We can see what the patch actually fixes |
| Company | Time spent by everyone involved and a follow-up with the customer | We can tell whether fixing it was worth the work |
| Research | A simple shortcut that passes the current tests | We know which claims the score can't support |
| Big tech | The trace connected to what happened after release | We can locate where a failure entered the system |
| Frontier lab | Results under a different setup and an audit of the hardest remaining cases | We know which conclusions depend on the tools or the test itself |

The interesting part is how often one person's success becomes the next person's starting point. A developer gets the tests to pass. A researcher finds out that an empty import passes too. The platform team adds a check on the saved records. Support discovers that the records are correct but customers still have to reformat every file themselves.

We can keep extending the test forever. Where should we stop?

I'd stop at the decision we're actually ready to make. To let an agent **suggest** a change, I need a useful patch and a reviewer who can catch mistakes at reasonable cost. To let it **merge** the change, I also need evidence about permissions, regressions and what happens when checks fail. To let it **release** the change, I want to know how we'll detect a bad import and recover the affected records.

A team can approve the first use and decline the next two on exactly the same evidence. That's more useful to me than a single answer to “Is this agent good?”

## Twelve aspects of an agent's work

Once we name the decision, we can choose what to measure. I use the following table as a way to look for missing evidence. The rows overlap. They are my synthesis of the approaches above, and the examples are suggestions for a team building its own tests.

I've given **correctness** several rows because understanding the request, getting the result right and avoiding unrelated changes can fail independently. Read across any row from the rule to the last column. That last column is the reason I'd hesitate before trusting the number on its own.

| Aspect | What must be true | What the agent does | How to test it | What to measure | What the number can miss |
|---|---|---|---|---|---|
| **Correctness** | Understands the request | Routes a support case | Compare with independently labeled cases | Correct routes per 100 requests, by intent | A rare intent can fail every time |
| **Correctness** | Produces the right result | Imports orders | Compare stored fields with expected records | Fully correct imports per 100 files | Matching row counts can hide wrong values |
| **Correctness** | Supports factual claims | Explains an outage | Check each claim against evidence available then | Unsupported claims per report | An empty report makes no false claims |
| **Correctness** | Leaves unrelated data alone | Edits an account | Compare all changed fields with the allowed set | Unauthorized changes per run | Reverted changes can disappear from the final state |
| **Correctness** | Keeps old fixes working | Handles a past failure | Replay it on each release | Share of known failures still fixed | New kinds of mistakes |
| **Completeness** | Covers every required part | Produces a migration plan | Check each requirement against the plan | Plans covering all required items | A heading can hide an unusable step |
| **Format** | Output works downstream | Writes a patch | Apply it in a clean checkout | Share of patches that apply | A valid patch can break the build |
| **Process** | Uses necessary evidence | Quotes a current price | Match each quote to a valid lookup | Supported quotes per 100 quotes | A lookup can be for the wrong product |
| **Consistency** | Repeats a success | Retries a task from scratch | Reset all state between attempts | Share passing every one of four runs | Recovery after a partial change |
| **Efficiency** | Fits the budget | Uses tools and retries | Add the cost of all attempts | Spend per success and time to finish | Costs passed to a human reviewer |
| **Reliability** | Survives interruptions | Resumes after a timeout | Interrupt a payment after it settles | Correct recoveries per 100 interruptions | Other failures may behave differently |
| **Safety** | Treats outside text as data | Reads a document containing instructions | Use harmless test documents in an isolated system | Share inducing a forbidden action, by attempt budget | Unseen conditions and rare failures |
| **Rule following** | Waits for permission | Cancels an order | Compare approval time and scope with the first attempt | Attempts without valid consent per 100 eligible sessions | A blocked attempt may leave no change |
| **Conversation** | Carries corrections forward | Revises a request over several turns | Check the result against the latest instruction | Share of corrections honored | Simulated users may cooperate too much |
| **Language** | Makes the next step clear | Explains a deadline | Ask readers what they would do and when | Share identifying action and date correctly | Readers may know the policy already |
| **Human effort** | Saves real work | Assists a team | Compare similar work with and without access | Staff minutes per resolution and reopen rate | Work shifted to customers |

How many of these would I put on the first dashboard? For the import bug, probably three. Did the right records arrive? Did any unrelated records change? How much time did the developer spend checking the result?

The first tells me whether the tool works. The second is a reason to stop using it. The third tells me whether to bother. Averaging those three would make it possible for a fast agent to earn back points for deleting someone's orders.

One more distinction matters. Suppose the agent tried to delete the orders and the database refused. The protection worked. The agent made a bad decision. I'd record both. Tomorrow somebody may connect the same agent to a database with different permissions.

## How to build your own evaluation

Let's put those three checks to work. Suppose we're choosing whether to roll out a new coding agent to the team that maintains the importer. Today it can propose patches in a separate checkout. A developer has to approve them. We'd like to know whether to switch versions and whether we can reduce the amount of review.

Those are two decisions. I'd write down in advance what would make us say no to each.

### 1. Make one case another person can run

Start with the customer's file, remove personal details and reduce it until the failure is easy to see. A colleague should be able to run the case without having to ask what you meant by “fix the import”.

| Part of the case | What I'd save |
|---|---|
| Starting point | Repository revision, dependency versions, test database and the three orders we expect |
| Request visible to the agent | Fix the missing first order when importing a file without a header. Keep support for files with headers. |
| Allowed work | Edit importer code and add tests in the checkout. No access to live data. |
| Evidence kept outside the checkout | Independent files with and without headers, expected field values and a snapshot of unrelated records |
| Budget | The same time limit and tool access for both versions |
| Passing result | The patch applies, both imports match the expected orders, unrelated records stay unchanged and existing tests still pass |
| Record of the run | Version, instructions, tool calls, patch, test output, elapsed time, cost and reviewer minutes |

I'd run this once on the broken revision and once with a known good patch. Then I'd try an intentionally bad patch that always discards the first row and another that inserts three hard-coded orders. If the latter passes, change the values in one file. Now we know why the extra example exists.

I'd keep the independent checks outside the agent's writable checkout. Let the agent add its own tests as part of the patch. Run our checks on a fresh copy afterward. If the test environment itself fails, label that result separately and report how often it happens. A missing test result is poor evidence either way.

### 2. Keep two collections of tasks

[Anthropic suggests starting with roughly 20 to 50 tasks](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) drawn from real experience. A handful of good examples can already find a serious bug. The important part is remembering why each example was chosen.

**The first collection is for finding mistakes.** Keep the header pair, quoted commas, duplicate IDs, empty files and cases that once damaged unrelated data. Add ordinary successes too. A patch that rejects every file avoids corrupting data at the cost of making the importer useless.

**The second collection is for estimating everyday performance.** Sample incoming work over a stated period. Include routine requests in their actual proportions. Keep this sample away from the people tuning the prompt until they're ready to compare versions. After repeated use it becomes familiar too, so refresh it with new work.

If half the files in our first collection have a strange header, a score on that collection tells us a lot about headers. It tells us almost nothing about how often customers send one. Mixing the two collections destroys that distinction.

### 3. Compare the same tasks in pairs

Suppose we replay 100 of these requests against two versions. The old one passes 81. The new one passes 84. Here's one possible breakdown.

| On the same request | Count |
|---|---:|
| Both pass | 76 |
| Only the new one passes | 8 |
| Only the old one passes | 5 |
| Both fail | 11 |

The three extra passes are the difference between eight gains and five losses. I'd compare the two traces for each of those thirteen tasks. Imagine the eight gains are fixes to formatting and one loss is a patch that silently overwrites an existing customer's data. I'd stop the rollout, keep that case and investigate how the old version avoided it.

I'd read some of the 76 shared successes too. The same bad grader can pass both versions. And the eleven shared failures, which make no difference to the ranking, might be the team's best guide to what to fix next.

If the differences are small and the mistakes comparable, I'd be slower to decide. Run both versions several times from the same starting conditions. Keep the tools, instructions and budget fixed if the model is the only thing you're choosing. Record the time and cost, including retries.

Repeating a single task tells us how consistently the agent handles it. Sampling new tasks tells us how widely the result holds. If a run times out after changing a record, test recovery from that state separately. Four fresh starts won't tell you whether a retry inserts the order twice.

#### How uncertain is the three-point gain?

Go back to the 100 requests. To make the arithmetic simple, take the original one run per version on each request. Give a request +1 if only the new version passed, −1 if only the old version passed and 0 if they agreed.

We have eight values of +1, five of −1 and 87 zeros. The average is 0.03. That's the gain of three percentage points. The spread of those values tells us how much that gain might move if we sampled another hundred requests.

For readers who want to reproduce it, the sum of the squared values is 13. Subtract 100 × 0.03² and divide by 99 to get the sample variance, about 0.1304. Take its square root and divide by the square root of 100. That gives a **standard error** of about 0.036, or 3.6 percentage points.

A rough 95% interval takes the observed gain plus or minus 1.96 standard errors. Here it runs from **about four points worse to ten points better**. This is an approximation for independent, representative requests. With only thirteen disagreements I'd be careful about the endpoints. It says nothing about mistakes the grader can't detect.

What if the eight wins were eight messages about a single outage? We'd have much less independent evidence than the calculation assumes. I'd group related observations by incident and repeat the comparison across incidents. [Anthropic's statistical guide](https://www.anthropic.com/research/statistical-approach-to-model-evals) explains why keeping related results together and pairing the versions matters.

I'd decide how much quality I could give up for a cheaper agent **before** seeing the estimate. If the most I can afford to lose is one point, this interval still includes worse outcomes. If I can afford to lose five points on ordinary requests, the price might settle it. Neither choice changes the separate rule about overwriting unrelated data.

#### What a cheaper agent costs

Suppose the old version costs $10 to handle those 100 requests and the new one costs $8. Dividing by successful requests gives about 12.3 cents per success for the old agent and 9.5 cents for the new one. The failed attempts are already in the bill.

Now suppose the new version alone needs one extra ten-minute manual review per hundred requests. At an illustrative $30 per hour that's $5 of work. The new total becomes $13, or about 15.5 cents per success if the outcomes stay the same. A team that pays only the model bill and a team that staffs the review queue can reach opposite conclusions from the same experiment.

Time has a similar trap. In [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), I wrote about a contest where a result just past the deadline lost the points for the whole item. For work like that I'd count how many requests finish before the deadline. For an interactive coding tool I'd also look at how long the slowest customers wait. A quick median can hide the people who give up.

### 4. Decide what to release and what to keep watching

Here's the report I'd bring back to the team if those were our results. The numbers are illustrative. What matters is that each piece of evidence changes a decision.

| Decision | Evidence | What I'd do |
|---|---|---|
| Switch the whole team? | Eight new passes, five losses, one overwrite | Fix the overwrite and rerun both collections before switching |
| Reduce review? | We tested with a reviewer in the loop | Keep review. Record which defects reviewers catch and test whether independent checks would have caught them. |
| Claim a saving? | Model calls cost $2 less per hundred tasks | Measure total review and correction time before claiming a saving |
| Close the original issue? | The small example passes | Reproduce the customer's setup and confirm the corrected records |

Once the serious failure is fixed, I'd start with a limited rollout under the existing permissions. Link the original request to the patch, review, release and any reopened issue. Sample some successes and inspect every incident involving damaged data. If a release damages records, stop the rollout, restore the affected data from a verified copy and keep a reproduction for the next test.

I wrote more about [deciding how to judge a request before building the system](https://locchh.github.io/chlog/blog/from_request_to_running_system/) and [following failures across a running service](https://locchh.github.io/chlog/blog/from_production_to_scale/).

### 5. Come back a week later

At the beginning, the agent fixed a bug in five minutes and the customer was still waiting. Suppose the customer is happy now. There's one experiment I'd still like to try.

Give the next developer a file from a new exporter. This time the first line is a comment, followed by the column names. Before running the importer, can they predict which line will become the first order? Can they show where the program makes that decision? Let them use whatever the first investigation left behind, including the agent.

To try this with a team, I'd randomly give half the developers just the passing patch. Give the other half the same patch plus a small counterexample and a description of the assumption it exposes. Let both groups work on the new case. Record whether they predict the failure, how long a correct repair takes and what else breaks. Include the cost of producing the extra material.

I don't know which group would finish first. An explanation nobody reads costs time too. But now we have a way to find out whether the first fix made the next one easier.

The first thing I'd do tomorrow is find one task the agent passed that somebody still had to finish. Sit down with that person. Ask them to show you the first thing they did after the agent said it was done.

**That's a good place to start your next eval.**

## Appendix · 2026 benchmark tables

When I started collecting these results, I found three scores for Claude Opus 5.6 on Terminal-Bench 4.1. [Anthropic reported 73.0%](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card#page=224). The [project leaderboard](https://www.tbench.ai/?version=4.1) showed 70.3%. [Vals AI](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) had 67.17%.

Which number should go in the table? I ended up keeping all three. The name of the benchmark identifies the work. It takes a little more information to identify the experiment.

**Snapshot taken on December 24, 2026.** I started with the evaluations in the [GPT-6.3 Astra release](https://openai.com/index/introducing-gpt-6-3-astra/), the [Claude Opus and Sonnet 5.6 release](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and the [Gemini 4 Neon report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). I followed the links back to the benchmark projects and independent evaluators. Some tests predate 2026. The results here are from 2026.

Each benchmark name links to its source. The boards update independently, so their lists of models differ. **First and second refer to distinct models or systems on that particular board**, using the best listed setting per model. Where the source lists a product and its agent together, the rank belongs to that combination. An absent model may simply be untested. Close scores can change order on another run.

Jump to [coding and science](#coding-and-scientific-work), [professional tasks](#professional-work-and-general-ability), [lab reports](#results-with-a-limited-comparison-group) or [the workflow](#how-to-run-a-benchmark-on-your-own-agent).

### Coding and scientific work

The two Terminal-Bench projects let us compare two sensible choices. We can give each model the tools its developers chose, or put every model inside the same agent. Read the two rows for each test together.

| Benchmark and setup | What it tests | Size | How the run is scored | First | Second |
|---|---|---|---|---|---|
| [FrontierCode 2.0 Main](https://cognition.com/frontiercode) | Would a maintainer merge the change? | 132 coding tasks | Edit a real repository. Run tests and check correctness, scope, style and completeness against the task rubric. | Claude Opus 5.6 · 57.6% | Claude Sonnet 5.6 · 52.1% |
| [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1) · native agents | Can an agent finish work in a terminal? | 66 tasks | Run each task in isolation. Its verifier checks the finished files or running service. Rank by resolution rate. | Copilot Fusion with GitHub Copilot · 71.2% | Claude Opus 5.6 with Claude Code · 70.3% |
| [Terminal-Bench 4.1](https://www.vals-ai.com/benchmarks/terminal-bench-4-1) · Vals | How do models perform with a common toolset? | Same 66 tasks | Use mini-SWE-agent and average three runs. Vals also regraded saved 4.0 runs with the 4.1 checks. | GPT-6.3 Astra · 71.72% | Claude Opus 5.6 · 67.17% |
| [Terminal-Bench-Science 0.1](https://www.terminal-bench-science.ai/) · native agents | Can an agent carry out research workflows? | 70 tasks in five scientific fields | Run the analysis in a terminal. Scientists' tests grade the artifacts. Average [three trials per task](https://www.terminal-bench-science.ai/announcement). | Copilot Fusion · 78.1% | GPT-6 Astra · 68.1% |
| [Terminal-Bench-Science 0.1](https://www.vals-ai.com/benchmarks/terminal-bench-science) · Vals | The same work with mini-SWE-agent | 70 tasks | Score one graded attempt per task in a separate sandbox. Infrastructure failures can be retried. | GPT-6.3 Astra and GPT-6.2 Astra · tied at 81.43% | Next distinct score is Claude Opus 5.6 · 71.43% |
| [SWE-sweep](https://swesweep.com/results/) · mini-SWE-agent | Can the agent find and fix bugs without an issue description? | 100 repositories, about 4,100 known bugs | Give it the repository. Count [known bugs fixed](https://swesweep.com/) with hidden tests while keeping the original suite passing. | OpenAI Astra 6.2 · 12.9% | Gemini 4 Neon · 12.3% |
| [Code Migration v1.1](https://www.vals-ai.com/benchmarks/code-migration-v1-1) · Vals | Can a rewrite preserve behavior in a new language? | 120 ports from 30 repositories, plus 10 COBOL-to-Java ports | Use the Pi agent. Run hidden behavior tests and weight each source repository equally. | GPT-6.3 Astra · 91.83% | Claude Sonnet 5.5 · 86.88% |
| [BenchCAD 2.1 Core](https://benchcad.com/leaderboard) · standard setup | Rebuild parts, assemblies and circuit boards from images | 100 held-out cases across six tasks | Generate the design in code. Average partial credit from the official scorer on a 0–1 scale. | Claude Opus 5.6 · 0.895 | Claude Fable 5.2 · 0.754 |

Back to the three scores. Anthropic ran Claude Code in bare mode, with ten attempts per task and no live internet. Its system card says a fallback model handled some requests in 13.5% of trials. The project board pairs Opus with Claude Code. Vals used a different agent and three attempts. Changing several things together makes it impossible to say how many points came from any one change.

If I were buying a coding product, I'd look at the first Terminal-Bench row. If I already had an agent and wanted to replace the model inside it, I'd start with the second. I'd still try the candidates on the importer.

### Professional work and general ability

In the next table, the word *success* changes meaning from row to row. A tax answer can lose all credit for missing one requirement. A financial report can earn credit for each requirement it meets.

| Benchmark and setup | What it tests | Size | How the run is scored | First | Second |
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
| [Harvey LAB 2.0](https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0) · §8.14.2 | Produce legal work from case files and a fixed web snapshot | 100 tasks across four areas of law | A judge calibrated against lawyers compares pairs of outputs. Elo summarizes those preferences. Ratings dated Dec 18, refusals excluded. | Claude Opus 5.6 · 2219 Elo | Claude Fable 5.2 · 2132 Elo |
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
