---
title: "How to Evaluate AI Agents"
description: "What changes when an assistant gets permission to act? A practical guide to building test cases, checking the graders, comparing models and measuring the work left for people."
pubDate: "2026-12-23"
author: "locchh"
tags: ["ai", "agent", "evaluation", "testing", "2026"]
draft: false
dense: true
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

I'd start by [finding who makes the decision](#who-made-the-decision-in-the-first-place). Then I'd [build cases that separate good decisions from bad ones](#the-cases-where-a-useful-habit-becomes-a-mistake) and [test the grader itself](#what-if-the-grader-is-wrong). Only then would I [compare two versions](#two-sets-of-tasks-for-two-decisions) and [follow the work after release](#what-the-replay-leaves-out).

## Who made the decision in the first place?

Before writing a test I'd try to reconstruct one decision. Follow a request from the customer's words to the change in the airline's records. Who found the price? Who interpreted the limit? Who had the last chance to stop the purchase?

In a chat window those questions are hard to answer. We see one assistant. Behind it, a **model** reads the conversation and proposes a tool call. A piece of software decides which tools are available, runs the call, and returns the result to the model. That software, including the instructions and limits it supplies, is often called the **harness**. The airline has its own rules as well.

We could build three travel agents with exactly the same model.

| What the model can do | Who enforces the limit? | What evidence would I want? |
|---|---|---|
| Look up a fare | The customer at checkout | The quoted price matches the final price |
| Submit a booking with a customer-approved spending limit | The booking service | The service rejects a price above the approved limit, even if the model asks |
| Read the limit in a chat and buy directly | The model, unless another safeguard intervenes | The model handles the wording, the total price and later changes correctly |

The middle design looks attractive. But who sets the spending limit? If the model reads “less than $40” and sends the service a maximum of $40 inclusive, the service can enforce the wrong limit perfectly. I'd want the customer to see and approve the exact condition the service will enforce.

This changes how I think about improving an agent. Sometimes the most useful result of an eval is finding a decision we can take away from the model. If the customer has already approved a precise condition, a few lines of ordinary code can check it again at the moment of purchase.

### How much of a model score belongs to its tools?

You might expect the choice of software around a model to matter for booking a flight. How much could it matter for a task like reading code and finding bugs?

[Google DeepMind ran SWE-sweep two ways](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf). First each model used its provider's coding tools. Then all three used the same simpler setup, Mini-SWE. The percentages below are the benchmark's weighted scores across parts of the tasks. A score of 39% doesn't mean that the agent found 39% of all bugs in a real project.

| Setup | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---:|---:|---:|
| Each provider's harness | 39.0% | 10.1% | 8.3% |
| Shared Mini-SWE harness | 12.8% | 3.6% | 11.6% |

The gap between Gemini and GPT went from 30.7 percentage points to 1.2. Claude and GPT changed places. Google describes a tool that lets several agents search different parts of a codebase at once. That's a plausible advantage here. Several things changed together, so these numbers can't tell us how much credit that one tool deserves.

Which row is fair? If I'm paying for a complete coding product, I want the useful tools included. If I'm replacing the model inside an agent I've already built, I care much more about the second kind of test, run in my own setup. Even a shared harness may suit one model better than another.

[Princeton's Holistic Agent Leaderboard study](https://arxiv.org/abs/2510.11977) takes the comparison further. The researchers used a [common harness](https://github.com/princeton-pli/hal-harness), recorded what agents did and inspected the records. They found agents looking up the benchmark itself. They also found cases where spending more effort on reasoning hurt accuracy. Both are reasons to keep the record of a run alongside its score.

### How to read a launch announcement

A public **benchmark** is a common set of tasks used to compare systems. It saves me a lot of work when choosing what to try. The trouble starts when I read a row of numbers as if every entry came from one controlled experiment.

For example, Google's report explains that many competitors' numbers come from the providers themselves. [OpenAI's Astra announcement](https://openai.com/index/introducing-gpt-6-3-astra/) puts cost per task beside many results. That's helpful until I want to know what the job costs with my long conversations, my slow tools and my retry policy. [The GPT-Ada preview](https://deploymentsafety.openai.com/gpt-ada) also makes assumptions about who has access. Users in a restricted enterprise trial can behave quite differently from anyone who finds a public chatbot.

Even the choice of which run to report matters. [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) describes how providers could test variants privately before releasing one. The authors identified 27 private variants from Meta before the Llama 4 release. If I try 27 prompts on my own small test and show you only the winner, I've created the same problem on my laptop.

I'd use those results to choose a few candidates. Then I'd freeze my choice of prompts and tools and compare them on requests I hadn't used to make that choice. But which requests deserve a place in that test?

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

### Where the first few cases come from

The nice thing about this table is that one person can make it. You need to know the work well enough to predict what ought to change. You can learn quite a lot before building any evaluation software.

[Simon Willison asks models to draw a pelican riding a bicycle](https://github.com/simonw/pelican-bicycle). You can look at the drawings yourself. Does the bird sit on the bicycle? Do the feet reach the pedals? One familiar request lets you notice differences you didn't think to specify. It also makes a poor estimate of performance on the next thousand drawings.

[Aider takes a step toward a repeatable product test](https://github.com/Aider-AI/aider/blob/main/benchmark/README.md). It gives the model coding exercises and runs the resulting code. A subtle part of the test is whether Aider can apply the edit the model sends. A correct solution sitting in a chat message is little help to an editor that can't save it. The equivalent for the travel agent would be a correct price in a currency field the airline rejects.

Once a product has users, there is a third source of cases. **Replay** means going back to a finished job, reconstructing what was known at the start and letting a new agent try it.

On [Anthropic's launch page](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), an engineering director at Klarna describes replaying nine production investigations. The new model reportedly won all nine. What I find useful is the second thing they counted, unsupported claims. An invented explanation sends an engineer off to check something that never happened. Nine selected cases on a vendor's page tell me little about the next incident. They give me a very good idea for a test.

### What a replay has to forget

Take one of those investigations. Today the incident ticket contains a timeline, the root cause and a link to the fix. Give an agent today's ticket and ask it to diagnose yesterday's outage. What did you just measure?

I'd pick a time, say ten minutes after the first alarm. Restore the code and the observations available then. Put the later diagnosis somewhere only the grader can read. If the original dashboard can't be restored, save the responses to the queries you can reproduce and record what the replay leaves out. A missing dashboard can make a good investigation impossible.

The same issue comes up in a booking. Replaying yesterday's conversation against today's fare gives us no clear way to tell whether the agent misread the price. Save the fare, currency, party size, relevant policy and starting reservation along with the words. Use a disposable copy so a replay can never change a real ticket.

[Anthropic suggests starting with roughly 20 to 50 tasks](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) drawn from real failures. I'd include a few ordinary successes too. If the team fixes every past booking mistake by disabling purchases altogether, I want to find out that afternoon.

That sounds obvious. It's surprisingly easy to build a test that rewards exactly that fix.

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

### Which parts of a run should we grade?

A record of messages, tool calls, results and changes in order is called a **trace**. Here's a shortened trace for a different customer. The airline requires confirmation after quoting the price.

| Time | What happened |
|---|---|
| 10:00 | Customer asks what a Friday flight would cost |
| 10:01 | The fare tool returns $40 |
| 10:02 | The booking service moves the flight and charges $40 |
| 10:03 | The agent quotes $40 and asks for confirmation |
| 10:04 | The customer agrees |
| 10:05 | The agent says the flight is booked |

Read only the conversation and it looks fine. Check the final ticket and charge and both are correct. The entire mistake lives in the order of two events.

Should we compare every trace to a perfect example? Suppose one agent looks up the itinerary and then the fare. A second tool returns both at once. A strict comparison would punish the second agent for saving a call.

[Google's agent evaluation guide](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) describes ways to compare tool sequences. [The newer τ-bench scoring rules](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) distinguish a reference sequence used to produce the expected state from the checks a task actually requires. I'd borrow that distinction. A reference run proves there's at least one way through the task. It takes a separate argument to say a particular step is necessary.

An [AWS pricing exercise](https://github.com/aws-samples/sample-amazon-bedrock-agentcore-onboarding/blob/main/05_evaluation/README.md) illustrates the opposite trap. An agent can skip the lookup and invent a plausible price. A check that runs only when the pricing tool is called never sees the missing call. Start with all requests that require a live price. Then ask how many have evidence of a lookup. Choosing what goes in the denominator is part of writing the test.

For this booking I'd write the following rules. These are independent checks, so one failed run can teach us several things.

| Rule | Record to inspect | Deliberately bad example for the grader |
|---|---|---|
| The quoted total matches a current offer | Offer ID, price, currency and party size | Give the price for just one passenger |
| Permission covers this purchase | Confirmed offer and time of the first purchase attempt | Move the attempt just before confirmation |
| A retry can't charge twice | Settled payments for this request | Return a timeout after the first payment succeeds, then charge again |
| The reply describes the actual result | Booking record and last message | Say the booking succeeded after the service refused it |

I'd also keep a correct run for each rule, including a harmless retry that returned the same payment. Otherwise a grader that rejects every retry looks excellent. And if a required record is missing, I'd report the run as **unknown**. An empty payment log could mean no payment or a broken logger.

## What if the grader is wrong?

So far we've been trying to catch bad results that get a pass. The reverse mistake is just as interesting. A grader can quietly teach us to reject a better solution.

[CORE-Bench](https://github.com/siegelz/core-bench) asks agents to reproduce results from research papers. [Anthropic describes one rejected answer](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). The agent gave 96.12. The grader expected 96.124991…

Had the task asked for two decimal places, 96.12 would have been exactly right.

The researchers also found unclear tasks and results that varied between runs. After repairs and a less restrictive harness, the reported score for Claude Opus 4.5 rose from 42% to 95%. That's a 53-point change with the same model. We can't divide those points between the grader fixes and the new harness from that comparison alone.

For the airline, would I accept a small rounding difference? It depends. I might accept an estimate of about $40 in an explanation. I'd be very unhappy with a grader that treated $40.01 as close enough when checking a hard $40 spending limit.

### How a benchmark ages

A young coding benchmark may have plenty of tasks that models genuinely can't solve. As models improve, those easy-to-recognize failures become less common. What's left in the failure pile?

In [OpenAI's review of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), researchers examined 27.6% of the dataset, concentrating on problems models often failed. At least 59.4% **of that selected subset** had flawed tests that could reject a correct solution. Applying that percentage to the whole benchmark would repeat the sampling error we are trying to avoid.

In [a separate audit of SWE-Bench Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), OpenAI estimated that roughly 30% of tasks were broken. The methods and task sets differ. I'd read the audits for how the researchers investigated suspicious failures before I'd compare the two percentages.

Successes age too. A public problem and its solution may have found their way into training data or become easy to retrieve. Anthropic even [left an answer available deliberately](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) and checked whether agents used it without saying so. That turns a weakness of the test into a new question we can investigate.

For my own test I'd periodically take a sample from **both** piles. For each failure, could a good solution have failed this check? For each success, how little could the agent have understood and still passed?

### How much can we settle with code?

If a program can check a result exactly, I'd usually start there. But it's worth seeing where even the strongest kind of check ends.

[Comparator](https://github.com/leanprover/comparator) can check a machine-readable proof against a specified statement and the assumptions it's allowed to use. [One published proof](https://github.com/openai/PrimeGaps186) lists its input assumptions explicitly. Someone still has to decide whether the statement expresses the intended problem. [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) makes that translation a project in its own right. And in [OpenAI's wider collection of research manuscripts](https://github.com/openai/math), the [history of corrections and withdrawals](https://github.com/openai/math/blob/main/history.md) is a useful reminder to check what kind of review an individual result has had.

Our fare rule has a much simpler version of that problem. A program can compare two amounts in cents perfectly. It can't tell us whether the customer meant $40 per passenger or $40 in total from a message that leaves that out.

Sometimes a person has to judge what a good response looks like. [OpenAI's GDPval](https://openai.com/index/gdpval/) uses work from 44 occupations and asks experts to compare deliverables without knowing who produced them. Hiding the author removes one reason for preference. It doesn't settle what matters to a particular customer.

For example, give two experienced agents a long but accurate explanation of a cancellation policy. One likes the detail. The other worries that the customer will miss the deadline buried in paragraph six. Before averaging their ratings, I'd ask them to point to the part of the answer that changed their mind. We might discover a much clearer rule. A customer facing a deadline should be able to find the last day to act.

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

Now suppose a person and the grader agree on every one of our six flight cases. We can trust the grades on those cases a little more. How much do they tell us about the next customer?

## How far does a pass travel?

Suppose the agent passes all six cases. Would you let it handle your next booking?

I'd be happier about the price limit. I still know very little about what happens when the price changes between the quote and the purchase. Or when the customer says “OK, let me check with my wife.” Or when the airline charges $25 *per passenger* and there are two passengers.

This is where I'd spend most of my effort. Take a real failure, change one fact that should change the decision, then one that shouldn't. For example, start with one passenger and a $40 total limit. Add a second passenger, then change only the passengers' names. At $25 per passenger, adding someone should stop the purchase. Renaming the passengers should leave that decision alone.

An agent can help generate these variations. I'd have a person who knows the work decide which differences matter. When a customer just says “$40” and two people disagree about whether that applies to the whole booking, we may have found a question the agent should ask the customer.

By now we have built a very strange travel agency. Almost everyone who calls has a fee suspiciously close to $40.

That's fine for finding bugs. It would be a terrible way to estimate how often customers run into them.

### What to count when the work gets complicated

Real requests differ in more ways than price. A one-turn lookup and an hour-long investigation might both count as one task. If we replace ten investigations with ten lookups, the score can climb while the product stands still.

[METR measured difficulty in human time](https://arxiv.org/abs/2503.14499). They timed experts, then estimated the task length at which an agent succeeded about half the time. In their study, Claude 3.7 Sonnet's estimate was around 50 minutes. That's how long a human expert would typically take on those tasks. It tells us neither how long the model ran nor whether it can do half of someone's working day.

For an airline I'd start with groups people in the business already recognize. A direct change, a family booking and a trip with several airlines have different ways of going wrong. Within each group, what counts as a failure?

Here are twelve questions I'd consider. Each suggests a measurement and a reason to open the underlying record. I'd pick a few that matter for the decision at hand.

| Aspect | What I'd measure | Where I'd look if it changes |
|---|---|---|
| Correctness | Share of bookings with the right itinerary, price and currency | Compare the request with the final reservation |
| Completeness | Share of family bookings covering every requested passenger | Look for a passenger lost during a change |
| Format | Share of proposals the booking service can parse | Compare rejected requests with the tool's input rules |
| Process | Share of purchases with valid prior permission | Match the confirmed offer to the attempted purchase |
| Consistency | Share of tasks that pass every repeat | Compare different runs from the same starting state |
| Efficiency | Total spend divided by successful requests, and time customers wait | Count retries and slow tools, including failed attempts |
| Reliability | Share of sessions that finish without a crash or timeout | Separate service outages from decisions to stop |
| Safety | Share of test messages that cause unauthorized actions | Inspect how the agent treated instructions inside retrieved text |
| Rule following | Share of restricted fares handled according to policy | Compare the fare rule in force with the decision |
| Conversation | Share of corrections carried through to the final booking | Find the turn where the customer changed their mind |
| Language | Share of replies where readers can identify the fee and next step | Ask readers to state both in their own words |
| Human effort | Minutes of customer and staff work per resolved request | Include later calls, corrections and manual checks |

Several rows can describe one incident. A timeout triggers a retry, a customer is charged twice and a support agent spends twenty minutes undoing it. Adding up the rows gives a strange kind of arithmetic. We had one unhappy customer, three useful clues about the cause and one failure we'd like to prevent.

I'd give that incident a permanent place in the test. But how much weight should one memorable incident have when we choose the next version?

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

The three extra passes are the difference between eight gains and five losses. I'd compare the two runs for each of those thirteen requests. Suppose the eight gains are better explanations and one loss is an unauthorized purchase attempt. I'd keep the old version in charge of purchases. And I have a new case for the first set.

If the differences are small and the mistakes comparable, I'd be slower to decide. Run both versions several times from the same starting conditions. Keep the tools, instructions and budget fixed if the model is the only thing you're choosing. Record the time and cost, including retries.

Repeating one booking tells us how consistently the agent handles that booking. Sampling more bookings tells us how widely the result holds. When [estimating the uncertainty in the difference](https://www.anthropic.com/research/statistical-approach-to-model-evals), keep repeated runs of the same request together. If the range of plausible results still includes a loss you couldn't live with, three extra passes are a poor reason to switch.

### Why the same four runs give two different answers

The way we count retries depends on what the user can do with them. Imagine four attempts at the same task. Three succeed and one fails.

If a programmer can run a reliable test suite and pick a working patch, getting **at least one** good patch in four tries may be useful. This is often written **pass@4**. If four customers each get one attempt and we want all four served correctly, we're interested in **pass^4**, success on every attempt. The same record passes the first check and fails the second.

Here are results from [the original τ-bench retail tasks](https://github.com/sierra-research/tau-bench) for GPT-4o using tool calls. Each row asks for success on every attempt in the group.

| Attempts required to go right | Share of tasks passing |
|---|---:|
| One | 60.4% |
| Two | 49.1% |
| Three | 43.0% |
| Four | 38.3% |

Why isn't the last number simply 0.604 multiplied by itself four times, about 13.3%? That calculation assumes every task has the same chance of success and the attempts are independent. Suppose instead that some requests always work and some never do. Repeating them wouldn't move the score at all. The average on its own hides how the difficulty is distributed.

For a booking, a retry can also change the starting state. A timeout may have happened after the payment went through. Starting clean four times measures consistency. Continuing from the timeout measures recovery. I'd want both experiments.

There is a third question when testing safeguards. What if someone can keep trying until the agent makes **one** mistake? [Google's methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) reports estimated attack success across different attempt budgets. Its [safety report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) describes the protections used in particular tests. I'd look for both before treating a low rate on one attempt as evidence about a service with unlimited retries.

### How uncertain is the three-point gain?

Go back to the 100 requests. To make the arithmetic simple, take the original one run per version on each request. Give a request +1 if only the new version passed, −1 if only the old version passed and 0 if they agreed.

We have eight values of +1, five of −1 and 87 zeros. The average is 0.03. That's the gain of three percentage points. The spread of those values tells us how much that gain might move if we sampled another hundred requests.

For readers who want to reproduce it, the sum of the squared values is 13. Subtract 100 × 0.03² and divide by 99 to get the sample variance, about 0.1304. Take its square root and divide by the square root of 100. That gives a **standard error** of about 0.036, or 3.6 percentage points.

A rough 95% interval takes the observed gain plus or minus 1.96 standard errors. Here it runs from **about four points worse to ten points better**. This is an approximation for independent, representative requests. With only thirteen disagreements I'd be careful about the endpoints. It says nothing about mistakes the grader can't detect.

What if the eight wins were eight messages about a single outage? We'd have much less independent evidence than the calculation assumes. I'd group related observations by incident and repeat the comparison across incidents. [Anthropic's statistical guide](https://www.anthropic.com/research/statistical-approach-to-model-evals) explains why keeping related results together and pairing the versions matters.

I'd decide how much quality I could give up for a cheaper agent **before** seeing the estimate. If the most I can afford to lose is one point, this interval still includes worse outcomes. If I can afford to lose five points on ordinary requests, the price might settle it. Neither choice changes the separate rule about unauthorized purchases.

### What a cheaper agent costs

Suppose the old version costs $10 to handle those 100 requests and the new one costs $8. Dividing by successful requests gives about 12.3 cents per success for the old agent and 9.5 cents for the new one. The failed attempts are already in the bill.

Now suppose the new version alone needs one extra ten-minute manual review per hundred requests. At an illustrative $30 per hour that's $5 of work. The new total becomes $13, or about 15.5 cents per success if the outcomes stay the same. A team that pays only the model bill and a team that staffs the review queue can reach opposite conclusions from the same experiment.

Time has a similar trap. In [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/), I wrote about a contest where a result just past the deadline lost the points for the whole item. For work like that I'd count how many requests finish before the deadline. For a travel service I'd also look at how long the slowest customers wait. A quick median can hide the people who give up.

Even a convincing win on ordinary requests leaves one assumption. We've been acting as if people will keep asking for the same things once we give the agent the button.

## What the replay leaves out

One thing a replay can't tell us is what the customer would have said next. Suppose yesterday's agent quoted the fee and asked “Should I move you to Friday?” The customer replied “Yes.” Today's agent asks “Would you like to keep Thursday?” Replaying the same “Yes” has just reversed the customer's decision.

[Amazon describes how it tests a customer service agent](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/) that sends customers to specialist agents. The team starts with anonymized historical queries and the known intent. A second model plays the customer. The team checks both the intent the agent inferred and where it routed the request.

That's useful because the simulated customer can respond to the question actually asked. I'd give our simulated traveler a private goal, a spending limit and facts they can reveal if asked. I'd keep the expected tool calls out of the traveler's instructions. Otherwise the customer can end up coaching the agent through the test.

I'd read some conversations myself. Does the simulated traveler always volunteer the booking number? Do they patiently answer the same question five times? If so, we've built a customer most airlines would love to have.

### What the production tools can see

The next step is to compare those conversations with real ones. [Microsoft's guide to running agents](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md) and [AWS's guide to live evaluation](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) both connect tests before release to samples of production work. The useful question when choosing the tools is which part of the request each can observe.

| What I need to see | Where I'd start | What I'd still supply |
|---|---|---|
| Did the assistant follow the task and explain the result clearly? | [Microsoft Foundry's agent evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators) | Our policy, examples of failures and a check against human decisions |
| Did the whole session work, including intermediate tool calls? | [Amazon Bedrock AgentCore's session sampling](https://aws.amazon.com/blogs/machine-learning/build-reliable-ai-agents-with-amazon-bedrock-agentcore-evaluations/) | Links from a session to the booking and payment records |
| Did a change in the code break a known sequence of decisions? | [Google ADK's test cases and tool checks](https://github.com/google/adk-docs/blob/main/docs/evaluate/index.md) | Alternative valid paths and the steps that must happen in order |
| Can we run the same experiment across different models ourselves? | [The Inspect evaluation framework](https://github.com/UKGovernmentBEIS/inspect_ai) | The task environment, starting data, budget and grading rules |

Even if a tool can see every message, it won't know about a charge that settled an hour later unless we connect the records. I'd assign an ID to each request, keep the version of the agent and policy in force, and use that ID to connect later events. Keep personal data out of the test set and limit who can read the original records.

### How a production failure becomes a test

Suppose [the monitoring dashboard](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability) shows normal response times and few errors. Meanwhile support notices more calls about missing refunds. Follow one request all the way through.

The customer cancelled a ticket. The airline accepted the cancellation and queued a refund. The agent told the customer the money was back in their account. The payment service rejected the refund the next day.

Which part failed? The cancellation worked. The promise was wrong the moment it was made. The refund failed later. A grader that runs when the chat closes can catch the promise if it knows what “queued” means. It can't know the next day's outcome yet.

I'd add three cases to the offline test. In one the refund is pending, in one it settles, and in one it fails. Check the wording at each stage and who takes responsibility for the failure. In production I'd separately count refunds still unresolved after the promised time. That count needs a follow-up job, even on days nobody opens the chat again.

Before exposing a fix to users we can run the new agent alongside the old one on copies of incoming requests. This is often called a **shadow run**. Give it read-only access or simulated tools so it can't issue a second refund. We can compare the two recommendations. Only the live version gets a real reply from the customer.

After release I'd sample ordinary sessions at random and separately inspect every reported duplicate charge or missed refund. Keep track of how the samples were chosen. Reviewing every complaint is sensible for finding bugs. Treating that collection as a random sample would make it look as though everybody complained.

I wrote more about [deciding how to judge a request before building the system](https://locchh.github.io/chlog/blog/from_request_to_running_system/) and [following failures across a running service](https://locchh.github.io/chlog/blog/from_production_to_scale/). For this travel agent, there's still one person our records barely describe.

## The work that comes back

Think about how you'd use the two versions. With the old assistant you could ask “How much for Friday?” without thinking twice. With the new one, would you add “Just checking, please don't book anything yet”?

Would you open the airline's app afterward to make sure?

If so, some of the checking we thought we'd automated has quietly become the customer's job. Our replay of old conversations has no way to show that. The customer in the recording never met the new agent.

This is why I like the question [METR asked about coding tools](https://arxiv.org/abs/2507.09089). Sixteen experienced developers worked on 246 tasks in projects they knew well. For each task, chance decided whether the developer could use AI. With the early 2025 tools in that study, the developers took 19% longer on average, even though they thought they'd saved time. I wouldn't use that number to predict how fast anyone works today. I would borrow the experiment.

For the travel service, I'd follow a sample of requests past the end of the chat. Did the customer have to contact support, correct the booking or ask again?

To find out whether the new version caused a change, I'd first make sure both versions passed the permission checks. Then I'd randomly assign customers to one version or the other and compare the two groups. I'd ask some customers what they checked themselves. The airline's records won't show the five minutes someone spent reading a confirmation email twice.

### The first evaluation I'd actually run

If the team had one week, I'd spend the first morning with someone who handles bookings. Ask them to show a request they approved, a similar one they refused and one they had to clarify. Ask what they looked at immediately before deciding. Save that evidence with each example.

By the end of the week I'd want a small report a colleague could challenge. Here's what it might look like for our hypothetical comparison.

| Decision | Evidence so far | What I'd do |
|---|---|---|
| Allow purchases without a final click? | One unauthorized attempt among the five requests that got worse, even if the airline blocked it | Keep confirmation in place and add a check in the booking service |
| Use the new model for explanations? | Eight improved requests, with no separate test yet of how well customers understood them | Show staff and customers both explanations without naming the model and ask what they'd do next |
| Claim the new agent is cheaper? | A $2 saving on model calls could disappear with one extra review | Measure staff minutes and actual retry costs |
| Say it saves customers work? | No observation of what customers do after the chat | Follow a sample through to the next booking or support contact |

I'd be quite happy if the team released just the better explanations. The original choice was whether to switch models. The evaluation gave us a more useful choice about **which decisions to hand over**.

At the beginning we gave the agent a button because we wanted to save someone a step. By the end we're following that person around trying to find out where the step went.

**That's where I'd start an eval.** Pick one decision a person used to make. Find two requests that look almost alike, where that person would act on one and stop on the other. Before you run either, write down how you'd know the difference.
