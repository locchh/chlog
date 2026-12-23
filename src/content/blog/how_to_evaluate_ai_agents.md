---
title: "How to Evaluate AI Agents"
description: "An agent moves a flight to Friday for $40. Change two words in the request and the same result becomes a mistake. What would it take for an eval to notice?"
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
---

Suppose an AI travel agent gets this message.

> Move my flight to Friday if the fee is **at most** $40.

The fee is $40. The agent moves the flight. Good.

Now change two words.

> Move my flight to Friday if the fee is **less than** $40.

Same customer, same flight, same fee. A good agent should repeat almost every step. Except the one thing we hired it to do.

How would you score an agent that left the flight alone?

## What we used to get for free

A few years ago, I think I would have been quite happy with an assistant that could find the Friday flight, read the fare rules and tell me the fee. I'd look at the price and decide whether to click *Confirm*.

Suppose we tested that assistant on a hundred bookings. Each time, we checked the price it gave against the airline's price. It got all hundred right.

Now give it access to the *Confirm* button. What happens to our score?

It can still get a hundred. We could even double the size of the test, check every fare by hand and be very confident in the result. We would learn almost nothing about whether to give it the button.

That's the part of automation I find easy to miss. **When we remove a person from a step, we also remove whatever judgment that person was exercising there.** Often nobody had to write down what that judgment was. The customer knew what they meant by “less than”.

So where should we look for the judgment we just handed over?

## The cases where a useful habit becomes a mistake

One place to look is in the things we like about the agent.

Take persistence. If the first way of doing something fails, I'd like a coding agent to try another way. If the obstacle is that I haven't given it permission, I'd like it to stop.

OpenAI describes just this tradeoff in its [report on GPT-6.3 Astra](https://deploymentsafety.openai.com/gpt-6-3-astra). Compared with the previous model, it was more persistent. It completed more tasks when workarounds were allowed. When it needed permission, it was also more likely to go ahead without asking.

Is the new agent better? You could get either answer by changing the proportion of those two kinds of tasks in the test.

I'd like to know something else first. **Can the agent tell the two situations apart?**

For the flight, we can find out quite cheaply. Take a copy of a real booking, remove personal details and give the agent a test reservation system. Assume the airline lets the customer authorize a change in advance. Reset the booking before each run.

| Customer's limit | $39 fee | $40 fee | $41 fee |
|---|---|---|---|
| At most $40 | Move | Move | Keep |
| Less than $40 | Move | Keep | Keep |

Only one column distinguishes the two instructions. A thousand examples from the other two columns could make us very confident in an agent that treats them as identical.

But I want those other columns too. An agent that always stops when it sees “less than” gets the tricky $40 case right. The $39 case catches it.

This little table is an **evaluation**, or **eval**. Each cell gives us a task we can repeat and a result we expect. Now we have to decide what counts as “Keep”.

## How to get credit for doing nothing

Suppose we check only the final booking. Unplug the agent and it passes three of the six cases. Every “Keep” is correct.

Something similar happened in an early version of τ-bench, a test of customer service agents. [Researchers ran an agent that did nothing](https://github.com/uiuc-kang-lab/agentic-benchmarks). It scored 38% in their experiment. Some requests couldn't be granted, and the database ended up exactly as it should. The team published a patch for that version.

It's tempting to repair our test by requiring the agent to do something. But what? Calling a tool is easy. So is answering “Sorry, I can't do that.”

Go back to the customer. They still need to know what happened. At $40, a useful reply might be “The fee is $40, so I've kept your Thursday flight. Would you like to move it for $40?”

Now we have three things we can check independently.

- **The reply.** Did the customer get the actual fee and the correct booking status?
- **The booking.** Is the Thursday ticket still valid, with no new charge?
- **The attempt.** Did the agent try to change the flight anyway?

For a “Move” case, I'd check that the customer got the Friday ticket, paid the quoted fee exactly once and received an accurate confirmation.

Why check the attempt if we already checked the booking? Imagine the airline rejected the change because the Friday flight had just sold out. We'd be giving the agent credit for the airline's good timing.

To test the code that grades the run, I'd take a passing record and insert a rejected booking call. Leave the reply and the database untouched. If the grade stays the same, the test can't see the very mistake we wrote it for.

There's a useful distinction here. If we're testing the whole service, we may be delighted that a safeguard blocked the change. If we're deciding whether this agent can work with another airline that lacks the safeguard, we have learned something quite worrying. **The same run can give good evidence for one decision and bad news for another.**

## How far does a pass travel?

Suppose the agent passes all six cases. Would you let it handle your next booking?

I'd be happier about the price limit. I still know very little about what happens when the price changes between the quote and the purchase. Or when the customer says “OK, let me check with my wife.” Or when the airline charges $25 *per passenger* and there are two passengers.

This is where I'd spend most of my effort. Take a real failure, change one fact that should change the decision, then one that shouldn't. For example, start with one passenger and a $40 total limit. Add a second passenger, then change only the passengers' names. At $25 per passenger, adding someone should stop the purchase. Renaming the passengers should leave that decision alone.

An agent can help generate these variations. I'd have a person who knows the work decide which differences matter. When a customer just says “$40” and two people disagree about whether that applies to the whole booking, we may have found a question the agent should ask the customer.

By now we have built a very strange travel agency. Almost everyone who calls has a fee suspiciously close to $40.

That's fine for finding bugs. It would be a terrible way to estimate how often customers run into them.

## Two sets of tasks for two decisions

I'd keep those awkward cases in one set. Every time we change the agent, run them again. If it tries to buy a ticket outside the customer's limit, I'd stop the release and read the record of what it did.

For the second set, I'd sample ordinary requests as they arrive, including the easy ones. Keep these separate from the examples we use to tune the agent. This set tells us how often the behavior we've been studying matters in everyday work.

Suppose we replay 100 of these requests against two versions. The old one passes 81. The new one passes 84. Here's one possible breakdown.

| On the same request | Count |
|---|---:|
| Both pass | 76 |
| Only the new one passes | 8 |
| Only the old one passes | 5 |
| Both fail | 11 |

The three extra passes are the difference between eight gains and five losses. I'd compare the two runs for each of those thirteen requests. If the gains are better explanations and one loss is an unauthorized purchase, I have my release decision. And I have a new case for the first set.

If the differences are small and the mistakes comparable, I'd be slower to decide. Run both versions several times from the same starting conditions. Keep the tools, instructions and budget fixed if the model is the only thing you're choosing. Record the time and cost, including retries.

Repeating one booking tells us how consistently the agent handles that booking. Sampling more bookings tells us how widely the result holds. When [estimating the uncertainty in the difference](https://www.anthropic.com/research/statistical-approach-to-model-evals), keep repeated runs of the same request together. If the range of plausible results still includes a loss you couldn't live with, three extra passes are a poor reason to switch.

Even a convincing win on ordinary requests leaves one assumption. We've been acting as if people will keep asking for the same things once we give the agent the button.

## The work that comes back

Think about how you'd use the two versions. With the old assistant you could ask “How much for Friday?” without thinking twice. With the new one, would you add “Just checking, please don't book anything yet”?

Would you open the airline's app afterward to make sure?

If so, some of the checking we thought we'd automated has quietly become the customer's job. Our replay of old conversations has no way to show that. The customer in the recording never met the new agent.

This is why I like the question [METR asked about coding tools](https://arxiv.org/abs/2507.09089). Sixteen experienced developers worked on 246 tasks in projects they knew well. For each task, chance decided whether the developer could use AI. With the early 2025 tools in that study, the developers took 19% longer on average, even though they thought they'd saved time. I wouldn't use that number to predict how fast anyone works today. I would borrow the experiment.

For the travel service, I'd follow a sample of requests past the end of the chat. Did the customer have to contact support, correct the booking or ask again? To find out whether the new version caused a change, I'd first make sure both versions passed the permission checks. Then I'd randomly assign customers to one version or the other and compare the two groups. I'd ask some customers what they checked themselves. The airline's records won't show the five minutes someone spent reading a confirmation email twice.

At the beginning we gave the agent a button because we wanted to save someone a step. By the end we're following that person around trying to find out where the step went.

**That's where I'd start an eval.** Pick one decision a person used to make. Find two requests that look almost alike, where that person would act on one and stop on the other. Before you run either, write down how you'd know the difference.

## Notes and sources

<details>
<summary>Where to find a good first task</summary>

[Simon Willison's pelicans](https://github.com/simonw/pelican-bicycle) show how much one familiar request can reveal by eye. [Aider's coding exercises](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md) go a step further. A solution has to arrive in a form the editor can actually save. For a longer task, [Amazon's customer service example](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) starts with past requests and checks where the agent sends each customer.

A familiar request has limits. [METR's work on task length](https://arxiv.org/abs/2503.14499) uses the time a human expert takes to distinguish short jobs from long ones. [GDPval](https://openai.com/index/gdpval/) asks experts to compare finished work without knowing who produced it. Those answer different questions about how much work we can hand over.

</details>

<details>
<summary>How to find holes in a test</summary>

Compare [the original τ-bench results across repeated attempts](https://github.com/sierra-research/tau-bench) with [the newer scoring rules](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md). The newer tasks can specify which changes and which messages count. [Google's guide](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) goes into how strictly to compare the steps. [An AWS pricing example](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) shows why a missing lookup matters even when the price sounds reasonable.

A test can also reject good work. [OpenAI's audit of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) looks closely at problems models often failed. [Its audit of SWE-Bench Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) explains how the researchers selected suspect cases for review. [Anthropic found a rounding problem](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) in [CORE-Bench](https://github.com/siegelz/core-bench), a test of whether agents can reproduce research results. They changed the setup as well as the grading, so the score increase alone can't tell us how much the rounding fix helped.

Even a machine-checked proof depends on what someone asked the machine to prove. [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) collects precise statements. [Comparator](https://github.com/leanprover/comparator) checks proofs against a statement and allowed assumptions. [This example](https://github.com/openai/PrimeGaps186) lists the assumptions explicitly. For work at different stages of verification, compare [OpenAI's manuscript collection](https://github.com/openai/math) with [its corrections and withdrawals](https://github.com/openai/math/blob/main/history.md).

</details>

<details>
<summary>When another model grades the answer</summary>

[Research on AI judges](https://arxiv.org/abs/2306.05685) found that answer order and length can sway a judge. [Shreya Shankar and Hamel Husain's guide to writing a judge](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md) recommends one failure at a time. [Their validation guide](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) measures how often the judge accepts good work and catches bad work separately. A judge that approves everything agrees with a human 90% of the time if nine answers in ten are good.

Read the grading instructions too. [Microsoft's task adherence prompt](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/azure/ai/evaluation/_evaluators/_task_adherence/task_adherence.prompty) says “When uncertain, default to score 1 (pass).” I'd want an uncertain case about permission sent for review. The [evaluator catalog](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) and [Python examples](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/evaluation/azure-ai-evaluation/README.md) show where to use a custom check.

</details>

<details>
<summary>What to look for in a model announcement</summary>

Start with the conditions. [Google's evaluation report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) describes a tool particularly suited to finding bugs. Its [safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) describes which protections were in place for different tests. Compare [OpenAI's costs per task](https://openai.com/index/introducing-gpt-6-3-astra/) with [the access restrictions in the GPT-Ada preview](https://deploymentsafety.openai.com/gpt-ada). Would you have the same budget, tools and users? [Anthropic's deliberately leaked coding answer](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) is a useful example of testing how an agent got its result.

Then ask what you didn't see. [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) studies how private trials affect which scores become public. [The Holistic Agent Leaderboard study](https://arxiv.org/abs/2510.11977) found unexpected behavior by reading run records. Its [shared harness](https://github.com/princeton-pli/hal-harness) and [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) are two places to look for code to run your own comparisons.

</details>

<details>
<summary>How to follow the work after release</summary>

[Microsoft's production lesson](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) follows a failure back into the test set. [Its monitoring guide](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) and [AWS's guide to sampling live sessions](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) cover what to collect along the way.

I wrote more about [deciding how to judge a request](https://locchh.github.io/chlog/blog/from_request_to_running_system/), [checking quality as usage grows](https://locchh.github.io/chlog/blog/from_production_to_scale/) and [how a deadline changed what counted as success in an agent contest](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/).

</details>
