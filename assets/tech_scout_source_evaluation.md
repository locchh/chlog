# How to evaluate a source

Should I keep watching this source? Start with the most reusable link. If a talk led me to a new database, save the talk as evidence and evaluate the conference archive or channel as the source. Check whether it adds anything to the existing list.

## What does the source contribute?

Apply the same tests to a solo developer, a community and a large company. Record each answer as **yes**, **no** or **unknown**. A source can serve more than one purpose.

| Criterion | What would count as evidence? | How to use it |
| --- | --- | --- |
| **Active** | Relevant, original updates in each of the last two expected publishing cycles. For a weekly newsletter, check the last two weeks. | Follow for news at its usual pace. |
| **Representative** | A real engineering problem, the constraints, what someone tried and an outcome I can inspect in code, measurements or a postmortem. | Keep for reference, even if updates are rare. |
| **Discoverable** | A topic search or directory turns up relevant work from an unfamiliar team and links to the original project or paper. | Use for discovery. Save the query so I can repeat it. |

One **yes** is enough to keep a source if it adds something to the list. Use it for every role it earns. If all three answers are **no**, skip it. If a check is inconclusive, record what to try next. A failed fetch, an empty feed or an unclear publishing schedule leaves activity unknown.

For example, a searchable archive of past database talks can earn **Discoverable** even when the next conference is months away. A single recent upload leaves **Active** unknown.

## Record the decision

File each source worth keeping once in the [source directory](tech_scout_sources.md), under its main category, such as Communities or People. Use this template when reviewing a candidate.

```markdown
- [Source name](URL) · Topic · Checked YYYY-MM-DD
  - Active — yes/no/unknown · dates and usual frequency
  - Representative — yes/no/unknown · example and evidence
  - Discoverable — yes/no/unknown · query and what it surfaced
  - Use for news / reference / discovery / recheck / skip · next review or trigger
```

## Examples to test discovery

Use these cases to check what a search would catch. Watch the parent sources for the next story.

- **A project mentioned in a talk.** CMU's November 25, 2026 [talk on DB9](https://www.youtube.com/watch?v=GrcEH4lDE9I) points to [a serverless Postgres service for agents](https://db9.ai/). Check what a developer can reproduce from the demo.
- **A model missing from the headline.** OpenAI's [report on unexpected EIM-1 behavior](https://openai.com/index/surprising-agent-behavior-in-eim1/) shows why a title search can miss a model name.
- **A model with local hardware requirements.** [Meta's Muse Glimmer page](https://dev.meta.ai/models/muse-glimmer) shows what to check before trying a model locally.

## Feed activity on 2026-12-26

I checked the newest dated entry returned by each of the 55 RSS and Atom feeds in the directory at the time. This snapshot measures recency. It doesn't tell me how regularly a source breaks news.

| Latest entry returned | Feeds | How to use them |
| --- | ---: | --- |
| December 1–26, 2026 | 37 | Check these for recent posts. Track which ones lead to new projects or useful evidence. |
| Before December 2026 | 7 | The feeds for Steve Yegge, Julia Evans, Mitchell Hashimoto, Martin Kleppmann, Chip Huyen, Andrej Karpathy and Lilian Weng returned older posts. Search their archives by subject. |
| No entries in this check | 11 | All eleven arXiv feeds returned empty lists. Retry on the next publication day and use a date range in advanced search to cover the gap. |

Repeat the check periodically. Record the last successful fetch separately from the newest publication date. If a feed fails, flag the coverage gap.

[Browse the source directory](tech_scout_sources.md) · [Evaluate an idea you found](tech_scout_seed_evaluation.md)
