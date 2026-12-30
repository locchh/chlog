---
title: "How Software Teams Change With AI"
description: "How OpenAI and Anthropic divide the work of building software, and what a course from DeepLearning.AI and Microsoft taught me about deciding which responsibilities to hand over to AI."
pubDate: "2026-12-26"
updatedDate: "2026-12-30"
author: "locchh"
draft: false
---

Someone showed me a big internal project. They were trying to build a whole software team out of AI agents. A business analyst (BA), a manager, a developer, a tester.

It made me wonder. When I work with AI, why do I need to tell it to act as a BA? And why do I need a separate developer and tester when one agent can do both?

People split this work because one person can't do everything. An agent can write the requirements, the code and the tests.

Two things don't go away. Someone still has to talk to people and help them agree. And the work still needs a separate check, because an agent can misread a rule, or follow a bad one, and still write a test that passes.

**So I don't need a team of agents with job titles. I need to know which parts still need a person.** What does that change for the people on the team?

## How teams at OpenAI and Anthropic organize the work

If agents can write the code and the tests, someone still has to choose what to try and what to ship. I wanted to see who makes those choices, and how people move once the work changes. These are stories from particular teams. I wouldn't assume everyone at either company works this way.

### How OpenAI staffed the Codex launch

In November 2024, OpenAI set a goal to launch a coding agent in 2025. [Calvin French-Owen, who worked on the launch](https://calv.info/openai-reflections), remembers three or four prototypes of that agent, Codex, floating around. Small groups could try an idea on their own, and people joined as an idea showed promise.

Then two teams merged for the launch, about 17 people in all. When they needed help from experienced ChatGPT engineers, they asked the managers. Two engineers joined the next day.

They launched seven weeks after the first lines of product code. French-Owen also describes late nights, weekends and a lot of existing infrastructure, so I'd be careful about crediting AI for the speed. What I'd borrow is the freedom to try several ideas and **move people when one starts to work**.

### How OpenAI changed code review

That launch shows how people moved. What happens to the work itself, such as code review, when agents write the code? In [a separate experiment at OpenAI](https://openai.com/index/harness-engineering/), engineers used Codex to build a new product without writing any code by hand. Here's how a proposed change went through review on that project.

```mermaid
flowchart TD
    A["Engineer describes a change"] --> B["Codex builds and checks it"]
    B --> C["Other agents review it"]
    C --> D{"Changes requested?"}
    D -->|Yes| E["Codex revises the work"]
    E --> C
    D -->|No| F["Ready to merge"]
```

The check was still separate, but other agents did it. Human review was optional on this project, so engineers put their time into better checks. When manual testing became a bottleneck, engineers gave Codex access to the running application, logs and metrics. When reviewers kept catching the same kind of mistake, engineers could turn the rule into an automatic check.

That's a change in the developer's job I can picture. I can spend this afternoon catching one mistake, or I can make it easier to catch that mistake in every change that follows.

### How Anthropic helps engineers ship

Even a change that passes every check can be a bad product decision. Who makes that call?

On the team behind Claude Code, Anthropic's coding agent, the engineer often did. Cat Wu, then its product lead, said [the team hired engineers for their product judgment](https://www.youtube.com/watch?v=PplmzlgE0kg&t=973s). An engineer might see a user's complaint and ship a fix that week with very little help from a product manager (PM).

That only works if engineers don't have to wait for a PM each time. Wu described two ways the team cut that wait.

- **Shared goals.** [The team reviewed product metrics together every week](https://www.youtube.com/watch?v=PplmzlgE0kg&t=547s). They wrote down who they were building for and which trade-offs they were willing to make, so an engineer can make more calls without asking.
- **A shared launch routine.** [The engineer posted a tested feature in a shared channel](https://www.youtube.com/watch?v=PplmzlgE0kg&t=497s), and the documentation and marketing teams could have the announcement ready the next day.

I like the parallel with code review. An engineer can turn a recurring review comment into a check. A PM can turn a recurring negotiation into an agreement the next engineer can use.

### How a team forms around an idea

Checks and agreements like these help a team that already exists. How does the team form in the first place? With Codex, several small groups tried their own version of the idea before two teams merged to launch it. **The prototypes came first and the launch team formed around them.**

Anthropic describes a similar path [in its post about Labs](https://www.anthropic.com/news/introducing-anthropic-labs), its team for experimental products. People try an idea, test a rough version with early users and grow what works. On the Claude Code team, [people can move to where the work is](https://claude.com/resources/articles/running-an-ai-native-engineering-org).

### How roles blur

When people move to where the work is, their roles start to mix too. The team I saw at the start gave the BA, the manager, the developer and the tester one part each. The Claude Code team says it moved [from fixed roles to roles that blur](https://claude.com/resources/articles/running-an-ai-native-engineering-org). PMs build prototypes. Engineers take on some design and content. When the team hires engineers, it looks for creative builders with product sense and for people with deep systems knowledge.

On one OpenAI team, the product manager and designer can [send a feature request straight to AI agents](https://openai.com/index/open-source-codex-orchestration-symphony/). They get back a video of the feature working in the real product.

**The job titles still exist. What changed is who can start the work.** Engineers can often finish it too. Still, some decisions need a person, not an agent. The Claude Code team wants people to review legal risk, security-sensitive code and product decisions.

So I wouldn't copy the old team and give each job to an agent. I'd let a few people who care about the same problem build a first version. Then I'd ask which decisions need a person.

## Why more pull requests barely changed what shipped

Say I already have a team. Where would I start? I could automate more reviews, like that OpenAI project, or make it easier for engineers to decide what to ship, like Wu's team.

I found a useful way to think about that in [Adapting Teamwork for AI-Assisted Software Development](https://www.deeplearning.ai/courses/adapting-teamwork-for-ai-assisted-software-development/), a course from DeepLearning.AI and Microsoft. It follows **ACME FinTech**, a fictional company that helps businesses track spending. ACME gave its developers AI coding assistants. It plans its work in fixed periods called sprints. Compare how many code changes the developers proposed, as **pull requests**, with how many features customers got.

| Measure | Before AI coding assistants | Six months later |
| --- | ---: | ---: |
| Pull requests opened per sprint | 34 | 66 |
| Average features released per sprint | 8 | 9 |
| Time to first code review | 4 hours | 12 hours |
| Share of merged work redone or reverted | 8% | 19% |

ACME opened almost twice as many pull requests and shipped one more feature per sprint. The last two rows tell me where to look. The wait for review tripled, and a larger share of the work came back.

### Where the time goes

How can a change take less time to code while the review queue grows? The same reviewers now have almost twice as many changes to check, and AI sped up only one part of the work. The chart shows which part. It follows **one change** through seven stages and compares working time only, so the wait for review isn't in it. Follow each color down.

![Schematic Gantt chart. Implementation takes the longest before AI. With the same workflow, AI shortens implementation while testing and deployment still take time. In the third scenario the team shortens the surrounding stages too.](./how-software-teams-change-with-ai/lifecycle.svg)

The orange bars show AI with the original workflow. Coding takes far less time, but testing and deployment take at least as long as before. The green bars show what the team hopes to achieve by changing how it works.

Shorter stages won't help if the work keeps coming back. So I'd start with the work people had to do twice. Take Smart Categories, a feature that suggests spending categories for card payments. Suppose the specification says every payment must get a suggestion. An agent implements the rule and writes tests, and they all pass. Then a customer signs up with no spending history. What if the best answer is to suggest nothing?

### Who would catch that mistake?

For **Smart Categories**, I'd want a PM and one engineer. The PM asks what happens on a customer's first day, and the engineer points out that there's no spending history yet. Decisions come quickly, but those same two people have to check what the agents produce.

ACME has two other projects, and I wouldn't staff them the same way.

- **Insights Sandbox** is a private place to try dozens of ideas on data with identifying details removed. Here I'd let each person take one idea from start to finish and use AI to reach into fields they don't know well.
- **Tax filing** sends a US tax form for customers. Here I'd want specialists, including a designer and a quality assurance (QA) specialist. The extra coordination costs time, and I'd accept that. Rolling back the code won't take back a form ACME has already filed.

### When teammates get to challenge an idea

Put the right people on a project and they can still discover a bad assumption too late. It depends on when they get to compare notes.

- **One after another.** Everyone knows whose turn it is, but the first serious challenge may come during testing. That can still suit tax filing, where the rules are settled before anyone builds.
- **In parallel.** Each person tries a different idea, and the team compares them at the end. That suits the sandbox.
- **Together.** Two people write the same specification. That's what I'd want for Smart Categories.

Writing it together, the PM and the engineer can agree on one sentence now and save themselves a rewrite later. **If there's no spending history, show no suggestion.** That sentence gives the agent a rule to build from.

### Who gets the final say?

Who can say yes when that rule changes? Suppose the agent finds another way to help a customer with no history. What if ACME used one customer's spending patterns to suggest categories to another? A customer can dismiss a bad suggestion. They can't undo the use of somebody else's data to generate it.

Route every decision through one person and you get a queue. Leave every decision to a different specialist and two people can make perfectly reasonable choices that don't fit together. The course suggests a middle way that I like. Give each stage one lead, and agree on which calls need to go elsewhere.

On Smart Categories, I'd let the agent pick sample categories for a demo. For the live feature, it can propose a rule, and the PM, who leads that decision, approves it. Any change in whose data the team can use goes to the privacy lead.

### When to stop starting new work

Even if everyone at ACME knows who can approve a change, someone still has to make time to review it. Remember that twelve-hour wait?

ACME's development team keeps a board where each piece of work is a card, and the board shows where the wait came from. ACME limited how many cards could be in progress, and there was still room, so people kept starting new tasks. Meanwhile, **17 cards were waiting for review**, with no limit. So the team moved the limit to review and worked through the queue.

| Board column | Before | After |
| --- | --- | --- |
| In progress | 4 of 5 allowed | 4, no limit |
| In review | 17, no limit | 5 of 5 allowed |
| Done | 9 | 21 |

Now, when the review queue is full, the next available developer helps review a change instead of picking up new work. That might shorten the wait. It won't tell us why work comes back. For that I'd follow one change that came back and ask where things first went wrong. Was the change too big to review well? Did the wrong person approve the rule?

### What ACME shipped by month twelve

ACME did more than move the review limit. The team also named decision owners, made smaller changes and used AI to help with reviews. Look at what happened between months six and twelve.

![ACME before AI, at six months and at twelve months. Pull requests per sprint went from 34 to 66 to 78. Average features per sprint went from 8 to 9 to 14. Review wait went from 4 to 12 to 6 hours. Rework went from 8% to 19% to 9%.](./how-software-teams-change-with-ai/acme-results.svg)

The team shipped **five more features per sprint** than at month six. The review wait and the rework both fell by about half. The course made up these numbers, and several things changed together, so they don't show which one helped most. Earlier I asked whether to start with reviews or with decisions. ACME worked on both. If changes are waiting, I'd start with reviews. If they keep coming back, I'd start with decisions.

## How much would I delegate?

ACME's three projects needed different answers, so I wouldn't pick one way of working for the whole company. I'd ask these questions about **one feature at a time**.

| Decision | Two questions that guide it |
| --- | --- |
| Who should be on the team? | How much harm could a mistake cause? How many roles can the available people cover? |
| How should they collaborate? | Can we split the work into independent pieces? How urgent is it? |
| What should guide the agent? | How uncertain are the requirements? How easy is a mistake to undo? |
| Which decisions can AI make? | How much harm could a mistake cause? How easy is it to undo? |

The course has an interactive tool that turns answers like these into advice. For the sandbox, it lets the AI decide, because a mistake does little harm and is easy to undo. For Smart Categories, the AI proposes and a person approves. For tax filing, people decide, because a mistake does real harm and can't be taken back.

One task inside a project can deserve a different answer from the project itself. Go back to the Smart Categories demo, where I said I'd let the agent pick the sample categories. Now it wants to replace the list we already have. Before I let it, I'd want to know one thing. Can we get the old list back?

### What a backup changes

The potential harm is small either way. Only **reversibility** changes, which means how easily we can undo it. The course's tool scores both from 1 to 5, and 5 means easy to undo. I'd score the edit like this:

- **With a backup**, restoring the old list takes one click. That's a 5.
- **If I could rebuild the list by hand**, it's a 3.
- **With no way to restore it**, it's a 1.

I tried every combination of the two scores in the tool. Read across for increasing harm. Read up for changes that are easier to undo.

![AI decides at harm scores 1–2 and reversibility scores 4–5. A person decides at harm scores 4–5 or reversibility scores 1–2. In the other cells a person approves an AI proposal.](./how-software-teams-change-with-ai/delegation.svg)

Look down the first column, where the harm stays low. At 5, the agent can decide. At 3, a person approves. At 1, a person decides.

For a live product, I'd ask about undoing twice. **Can we revert the code? Can we undo what it did to a customer?**

### What I'd try this week

An undo only helps if someone is allowed to do it. So pick a feature you shipped last month. Ask two teammates separately **who can roll it back at 3 a.m. without asking permission, and what would justify it?** If the answers differ, there's a decision to make while everyone's awake.

If reviews are piling up, set a limit on how many changes can wait for review at once. ACME used five, but pick a number that fits your team. Try it for one sprint. Did the wait fall? Did more features ship? If customers are still waiting, follow one feature to the next place it stopped.

## What I'd do with the time

I keep coming back to that BA. Suppose an agent can turn my meeting notes into a perfectly good first draft of the requirements for spending categories.

I'd take one transaction back to the customer. Say it's a company that uses the category to decide which budget pays for each expense. Someone buys dinner on a business trip. The traveler calls it a meal. Finance calls it travel. **Whose budget should it come out of?**

The agent could have spotted that ambiguity. It could even have suggested a sensible rule. Somebody still has to get the people who own those budgets to agree.

It's similar for the developer and the tester. One agent can write the code and the tests, and another can check that they follow the rule. Someone still has to ask whether the rule itself is right. How much of the rest I'd hand over depends on how bad a mistake would be, and whether we could undo it.

That's what I mean by a role changing. If the agent can draft the document, I'd spend the time it saves me in the conversation that changes what's in it.
