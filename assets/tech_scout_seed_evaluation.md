# How to evaluate a seed

A **seed** is an early idea that could change how people solve a problem. It might first appear in a paper, a prototype or a design proposal. Before looking at stars or the author's name, ask **what becomes possible or much easier if this works?**

## What changes if it works?

Describe the **core idea** in one sentence without the project name. What assumption does it question, and what does it do differently? Search for earlier work using those terms, including names used in other fields.

For each question, link to evidence, label the team's claims and leave gaps as **unknown**.

| Question | What to look for |
| --- | --- |
| What's original? | Name the closest earlier work and the specific difference. Is it a new mechanism, a combination of known ideas, a new application or a practical improvement? |
| Why might it work now? | What held earlier attempts back? Look for a change in cost, hardware, data or technique that removes that constraint. |
| Who has this problem today? | A recurring task, a costly workaround or something people have tried and failed to do. Name the user and the current approach. |
| What changes for that user? | Show the workflow before and after. Which step disappears? What new task becomes feasible? Check where the cost moved. |
| Does the advantage hold up? | Compare with a strong alternative on the same task. Record quality, time, hardware and setup costs. Name a case where the alternative still wins. |
| Could it spread? | Identify a second use case and what switching would take. Check compatibility, data requirements, licensing and operating costs. |
| What has someone else verified? | Separate an independent reproduction from a team using it repeatedly. Different teams pursuing the same idea strengthen the case for the category. |
| Is the project still alive? | Check the last code update, whether the repo is archived and what the team says about maintenance. Label it active, quiet or one-time release. The idea can be worth a test even when the project has stopped. |
| Is use growing? | Compare new integrations, returning contributors or deployments over equal periods. Keep stars, citations and reposts as separate measures of attention. |

Judge **originality** and **usefulness** separately. A familiar idea can become important when someone makes it cheap enough to use. A surprising idea with no obvious users can still suggest an experiment. If the search turns up no predecessor, record where you looked and leave originality open.

## Decide what to do next

- **Watch** when there's a plausible way to remove a constraint or a new idea makes a testable prediction. A paper with no users can qualify. Name the result that would make it worth testing.
- **Test** when there's enough detail or working code to compare against today's approach. Pick a realistic workload and decide what would count as a win before running it.
- **Track adoption** when independent teams report repeated use. Reserve **breakout** for sustained growth across multiple teams and time periods.
- **Park** when the advantage disappears under realistic conditions or a blocker outweighs it. Record what would change the decision.

Keep the original assessment dated. Append new evidence so I can tell later whether I spotted the opportunity early.

## TabPFN as an early seed

This is a retrospective. Each decision uses only evidence available by the date shown.

**December 2021 · The earlier idea.** The [original PFN paper](https://arxiv.org/abs/2112.10510v1) described training a network on many generated tasks. Given labeled examples from a new task, the network could make predictions in one pass.

**July 2022 · Watch.** What kinds of generated tasks would prepare that network for real tables? The [first TabPFN paper](https://arxiv.org/abs/2207.01848v1) combined several ways to generate training data and used real datasets to adjust the recipe. A developer could then supply labeled rows without tuning a classifier for each new table. The authors reported competitive results on 30 datasets. Would another team see the same advantage?

**July 2024 · Test.** In [an independent comparison](https://arxiv.org/pdf/2305.02997v4#page=5), TabPFN ranked best on average across the 57 smallest datasets. That's a reason to try it on small tables. The benchmark leaves adoption open.

**Next check.** Compare TabPFN with CatBoost on several new classification tasks using the same train and test splits. Measure time to the first useful prediction and the cost of repeated predictions at comparable accuracy. If repeated predictions erase the time saved during setup, narrow the recommendation to one-off analyses.

## What belongs in the report

Search software engineering, data engineering and AI separately so a busy week for models doesn't bury a new database or testing tool. For each pick, link to the original work, explain the problem it solves and say what changed this week.

| What to flag | Evidence to look for | What to check next |
| --- | --- | --- |
| Promising seed | A specific constraint and a credible way to remove it, even before release | What observation would change the [seed assessment](#how-to-evaluate-a-seed)? |
| GitHub hit | A burst of new stars this week or sustained attention over a month, even for an older repo | Did a release trigger the spike? Are other projects adopting it? |
| Research worth following | A paper, prototype or model report that shows a new capability or a measurable improvement over a named baseline | Can I inspect the code, try the model or find an independent evaluation? |

Call out what I can try today and what is still a proposal or private preview. Group a paper, its repo and the launch post into one story. Bring it back when something changes, such as the authors releasing model weights.

## Record the decision

```markdown
- Idea · Project or paper · Assessed YYYY-MM-DD · Watch / Test / Track adoption / Park
  - Core idea in one sentence, closest earlier work and what changed
  - Why it might work now and what it predicts
  - Who benefits and what changes in their workflow
  - Strongest evidence, baseline and limits
  - Independent use and growth observed so far
  - Biggest uncertainty and what would change the decision
  - Next test, date or event to check
```

[Find more ideas](tech_scout_sources.md) · [Evaluate the source separately](tech_scout_source_evaluation.md)
