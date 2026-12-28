---
title: "How Software Teams Change With AI"
description: "How OpenAI and Anthropic divide the work of building software, and what a course from DeepLearning.AI and Microsoft taught me about deciding which responsibilities to hand over to AI."
pubDate: "2026-12-26"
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

In November 2024, OpenAI set a goal to launch a coding agent in 2025. [Calvin French-Owen, who worked on the launch](https://calv.info/openai-reflections), remembers three or four prototypes of that agent, Codex, floating around. Small groups could try an idea on their own. People joined as an idea showed promise.

Then two teams merged for the launch. French-Owen recalls roughly eight engineers, four researchers, two designers, two people working on bringing the product to market and one product manager (PM). When they needed help from experienced ChatGPT engineers, they asked the managers. Two engineers joined the next day.

French-Owen counts seven weeks from the first lines of product code to launch. He also describes late nights, weekends and a lot of existing infrastructure. I'd be careful about crediting AI for that timeline. What I'd borrow is the freedom to try several ideas and **move people when one starts to work**.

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

[Cat Wu, then Claude Code's product lead at Anthropic, described several groups of PMs there](https://www.youtube.com/watch?v=PplmzlgE0kg&t=856s). Research PMs brought customer feedback to the researchers who could act on it. Other groups looked after the developer platform, enterprise customers and growth. Wu's own group worked on Claude Code and Cowork.

On Wu's team, the engineer often decided. [The team hired engineers for their product judgment](https://www.youtube.com/watch?v=PplmzlgE0kg&t=973s). An engineer might see a user's complaint and ship a fix that week with very little PM involvement. PMs also did some engineering, and designers contributed code.

That only works if engineers don't have to wait for a PM each time. If AI saved me a few hours as a PM, I'd spend them finding out what they still wait for. Wu described two ways the team cut that wait.

First, [the team reviewed product metrics together every week](https://www.youtube.com/watch?v=PplmzlgE0kg&t=547s). They wrote down who they were building for and which trade-offs they were willing to make. With that written down, an engineer can make more calls without asking. Longer documents were for the cases that needed them. For an ambiguous feature they might still write a one-page brief. A months-long infrastructure project could call for a full requirements document.

Second, [they agreed on how to launch a feature](https://www.youtube.com/watch?v=PplmzlgE0kg&t=497s). Once the team had tried it internally, the engineer posted it in a shared channel. The documentation, marketing and developer relations teams could have the announcement ready the next day.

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

If I already had a team, where would I start? Automate more reviews, like that OpenAI project, or make it easier for engineers to decide what to ship, like Wu's team?

I found a useful way to think about that in [Adapting Teamwork for AI-Assisted Software Development](https://www.deeplearning.ai/courses/adapting-teamwork-for-ai-assisted-software-development/), a course from DeepLearning.AI and Microsoft. Adrián González Sánchez follows **ACME FinTech**, a fictional company that helps businesses track spending.

ACME gave its developers AI coding assistants. To decide what to change next, I'd look at where work got stuck. The company plans work in fixed periods called sprints. For each sprint, compare how many code changes developers proposed through **pull requests** with how many features customers got.

| Measure | Before AI coding assistants | Six months later |
| --- | ---: | ---: |
| Pull requests opened per sprint | 34 | 66 |
| Average features released per sprint | 8 | 9 |
| Time to first code review | 4 hours | 12 hours |
| Share of merged work redone or reverted | 8% | 19% |

ACME opened almost twice as many pull requests and shipped one more feature per sprint on average. A pull request can be a one-line fix or a big change, so the count alone doesn't say how much got done. The last two rows tell me where to look. The wait for review tripled, and a larger share of the work came back.

These are illustrative figures. The case doesn't specify whether review time is a mean or a median, or how it counts a unit of rework.

### Where the time goes

How can one change take less time to code while the review queue grows? The chart below follows **one change** through seven stages in the course's three scenarios. Follow each color down. The bars show relative time, because the course doesn't give durations for these stages. They leave out time spent waiting for review.

![Schematic Gantt chart. Implementation takes the longest before AI. With the same workflow, AI shortens implementation while testing and deployment still take time. In the third scenario the team shortens the surrounding stages too.](./how-software-teams-change-with-ai/lifecycle.svg)

The orange bars show AI with the original workflow. Coding takes far less time, but testing and deployment take at least as long as before. That's a single pull request. The same reviewers now have almost twice as many to check, so each one can wait longer. That wait is the queue, and this chart doesn't show it.

The green bars show what the team hopes to achieve by changing how it works. But shorter stages won't help if the work keeps coming back.

So I'd start with the work people had to do twice. Take Smart Categories, a feature that suggests spending categories for card payments. Suppose the specification says every payment must get a suggestion. An agent implements the rule and writes tests to check it. They all pass. Then a customer signs up with no spending history. What if the best answer is to suggest nothing?

### Who would catch that mistake?

For **Smart Categories**, I'd want the PM to ask the engineer what happens on a customer's first day. ACME has a month before a conference demo. One engineer covers both the interface and the work behind it. The pair brings in design and testing help as needed. Decisions come quickly, but those same two people have to check what the agents produce.

Would I put the same pair in charge of a private sandbox for experiments and a service that files tax forms for customers? Would I give their agents the same freedom?

For the **Insights Sandbox**, ACME wants to try dozens of ideas on transaction data with identifying details removed. A **builder-oriented team** lets each generalist take one idea from start to finish. A generalist here has depth in one field and uses AI to reach into others. That saves handoffs, though the team can still miss a problem that takes a specialist to recognize.

For **1099-NEC tax filing**, a US form that reports payments to contractors, I'd want a **cross-functional team**. The course illustrates this with five people. A PM works with separate front-end and back-end engineers, a designer and a quality assurance (QA) specialist. The extra coordination costs time, and I'd accept that. Rolling back the code won't take back a form ACME has already filed.

### When teammates get to challenge an idea

Put the right people on a project and they can still discover a bad assumption too late. Look at when the people doing the work get to compare notes in each of these three arrangements.

```mermaid
flowchart TD
    subgraph S["Sequential handoffs"]
      direction LR
      A["Define"] --> B["Build"] --> C["Check"]
    end
    subgraph I["Iterative coauthoring"]
      direction LR
      D["PM"] <--> E["Specification"] <--> F["Engineer"]
    end
    subgraph P["Parallel collaboration"]
      direction LR
      G["Goal"] --> H["Idea A"]
      G --> J["Idea B"]
      H --> K["Compare"]
      J --> K
    end
    S ~~~ I
    I ~~~ P
```

With sequential handoffs, everyone knows whose turn it is, but the first serious challenge to a decision may come during testing. That can still suit tax filing, where the rules are settled before anyone builds. Parallel work suits the sandbox if the builders agree on how they'll compare their experiments before splitting up.

For Smart Categories, I'd want the PM and the engineer writing the same specification. The PM asks what a new customer will see. The engineer points out there's no spending history yet. They can agree on a sentence now and save themselves a rewrite later. **If there's no spending history, show no suggestion.**

That sentence gives the agent a rule to build from. Sometimes a picture or a test does a better job. Here's what I'd give the agent across ACME's three projects.

| Approach | What I would give the agent |
| --- | --- |
| Prompt-driven | A question to explore in the sandbox, such as which merchants charge every month. |
| Demonstration-driven | A mockup showing where the suggestion belongs on a transaction. |
| Spec-driven | A written rule for when to suggest a category and when to stay quiet. |
| Behavior-driven | Given an uncategorized payment, when the customer dismisses the suggestion, then the payment stays uncategorized. |
| Test-driven | An executable test with a known input and expected tax form entry, written before the implementation. |

The mockup shows where the suggestion goes. The scenario tells us what the dismiss button must do. We can use both and still leave the most important decision open.

### Who gets the final say?

That decision is who can say yes when the rule changes. Suppose the agent finds another way to help a customer with no history. What if ACME used one customer's spending patterns to suggest categories to another? A customer can dismiss a bad suggestion. They can't undo the use of somebody else's data to generate it.

I'd separate **who owns a decision** from **how much authority we give AI**. Route every decision through one person and you get a queue. Leave every decision to a different specialist and two people can make perfectly reasonable choices that don't fit together.

I like the **hybrid** approach. Give each stage one lead and agree on which calls need to go elsewhere. Here's the course's example for a larger team with dedicated design and QA roles. The lead makes the call, contributors do part of the work and the team asks the people in the last column for advice. Follow QA down the table.

| Stage | Lead | Contributors | Consulted |
| --- | --- | --- | --- |
| Plan | PM | Engineer | Designer |
| Analyze | Engineer | PM, designer | QA |
| Design | Designer | Engineer | PM, QA |
| Implement | Engineer | Designer, QA | PM |
| Test | QA | Engineer | PM, designer |
| Deploy | Engineer | PM, QA | — |
| Maintain | PM | Engineer, designer | — |

The team asks for testing advice during analysis, involves QA in implementation and hands over the lead for testing. By the time the code is ready, the person checking it already knows what the team was trying to do.

Back on the two-person Smart Categories team, I'd let the agent pick sample categories for a demo. For the live feature, it can propose a rule for the PM to approve. Any change in whose data the team can use goes to the privacy lead.

### When to stop starting new work

Even if everyone at ACME knows who can approve a change, someone still has to make time to review it. Remember that twelve-hour wait?

ACME's development team keeps a Kanban board, where each piece of work is a card. It shows where the wait came from. ACME allowed five cards in progress and had four, so there was room to start another task. Meanwhile, **17 work items were waiting for review**, with no limit. Here's what happens when the team moves the limit to review and works through the queue.

| Board column | Before | After |
| --- | --- | --- |
| To do | 23 | 23 |
| In progress | 4 of 5 allowed | 4, no limit |
| In review | 17, no limit | 5 of 5 allowed |
| Done | 9 | 21 |

Twelve cards moved from review to done. Those are work items. A single feature might take several cards. The useful change is what the next available developer does when the review queue reaches five.

```mermaid
flowchart TD
    A{"Is the review queue full?"} -->|Yes| B["Help review a change"]
    A -->|No| C["Pick up new work"]
    B --> A
```

That might shorten the wait. It won't tell us why work stalls somewhere else or comes back. For that I'd follow one change that stalled or came back and ask where things first went wrong.

| What the team finds | One change to try |
| --- | --- |
| Reviewers keep missing defects in large changes. | Split changes into smaller pieces and let AI check for routine mistakes first. |
| A change passes its tests but customers ask for the old behavior back. | Check who approved the rule and whether the tests reflect the agreement. |
| A release stalls while everyone waits for a decision. | Name the lead and agree on what would justify a rollback. |
| Two agents followed incompatible instructions in private chats. | Record the decision and its reason in a shared specification. |
| Planning stalls while the team debates two designs. | Prototype both and agree on a test that will help the team choose. |
| Smart Categories is ready but the data question is still open. | Hold the release until the privacy lead decides. Next time, ask during planning, before anyone builds around an assumption. |

The last two rows call for almost opposite advice. One team needs to stop talking and try something. The other needs a conversation before it ships.

### What ACME shipped by month twelve

ACME did more than move the review limit. The team named decision owners, recorded decisions, made smaller changes and used AI to help with reviews. Look at what happened between months six and twelve in the fictional case.

![ACME before AI, at six months and at twelve months. Pull requests per sprint went from 34 to 66 to 78. Average features per sprint went from 8 to 9 to 14. Review wait went from 4 to 12 to 6 hours. Rework went from 8% to 19% to 9%.](./how-software-teams-change-with-ai/acme-results.svg)

The team shipped **five more features per sprint** on average than at month six. The wait for a first review fell by half, although it was still two hours longer than before AI. Rework fell by ten percentage points. Several things changed together, so I can't tell you how much credit the review limit deserves. Earlier I asked whether to start with reviews or with decisions. ACME worked on both. I'd start with whichever one is sending work back.

## How much would I delegate?

Different problems needed different fixes, so I wouldn't pick one way of working for the whole company. I'd take six questions into planning and ask them about **one feature at a time**. Two come up twice. See how often the answers depend on what happens if we're wrong.

| Decision | Two questions that guide it |
| --- | --- |
| Who should be on the team? | How much harm could a mistake cause? How many roles can the available people cover? |
| How should they collaborate? | Can we split the work into independent pieces? How urgent is it? |
| What should guide implementation? | How uncertain are the requirements? How easy is a mistake to undo? |
| Which decisions can AI make? | How much harm could a mistake cause? How easy is it to undo? |

I wouldn't add up the answers. The same question can affect two different decisions. Take **reversibility**. It changes both what I'd ask an agent to start from and how far I'd let it go on its own.

Here are the scores the course gives ACME's three projects. Each row runs from 1 to 5 in the direction shown.

| Factor, from 1 to 5 | Sandbox | Categories | Tax filing |
| --- | ---: | ---: | ---: |
| Potential harm, low to high | 1 | 3 | 5 |
| Team breadth, specialists to generalists | 5 | 3 | 1 |
| Coupling, independent to tightly linked | 1 | 3 | 2 |
| Urgency, low to high | 3 | 5 | 1 |
| Requirements uncertainty, low to high | 5 | 4 | 1 |
| Reversibility, hard to easy | 5 | 3 | 1 |

Smart Categories has the tightest deadline but only a middling score for how easily the work can be undone. The PM and engineer need to reach decisions quickly. That deadline doesn't give the agent any more authority.

I entered those scores in the course's interactive tool. Here's what it recommended.

| Feature | Who works together | Starting point | Decision authority |
| --- | --- | --- | --- |
| Insights Sandbox | Generalists in parallel | Prompts | AI within the sandbox |
| Smart Categories | PM and engineer writing together | Shared specification | AI proposes a suggestion rule, a person approves |
| Tax filing | Specialists working in stages | Tests written first | People |

Change just one score and the advice can shift. In the three expandable charts below, scores increase to the right and upward. The outlines mark ACME's projects. Smart stands for Smart Categories.

<details>
<summary>How staffing changes with the stakes and the team's skills</summary>

![Staffing matrix. Specialists or maximum harm point to a cross-functional squad. Broad skills and lower stakes favor builders. The remaining cases favor a PM and engineer.](./how-software-teams-change-with-ai/staffing.svg)

Keep potential harm at 3 for Smart Categories. Raise team breadth from 3 to 4 and the tool switches from a PM and engineer to independent builders.

</details>

<details>
<summary>When a deadline makes parallel work worthwhile</summary>

![Collaboration matrix. Independent work can move from sequential handoffs to parallel work as urgency rises. Tightly linked tasks favor coauthoring.](./how-software-teams-change-with-ai/collaboration.svg)

Move tax filing's urgency from 1 to 3 and keep coupling at 2. The tool suggests working in parallel. People still make the filing decisions.

</details>

<details>
<summary>When to start with a mockup, a prompt, a scenario, a spec or a test</summary>

![Starting point matrix. Low requirements uncertainty favors tests or mockups. A middle score favors behavior scenarios. High uncertainty favors a written specification or prompts. Reversibility decides between the two.](./how-software-teams-change-with-ai/starting-point.svg)

Start at the tax filing cell and pretend a filing is easy to undo. Keep requirements uncertainty at 1 and raise reversibility from 1 to 5. The suggested starting point moves from a test to a mockup.

</details>

One task inside a project can deserve a different answer from the project itself. Go back to the Smart Categories demo. I said I'd let the agent pick the sample categories. Now it wants to replace the list we already have. Before I let it, I'd want to know one thing. Can we get the old list back?

### What a backup changes

With a backup, restoring the old list takes one click. Without one, the original list could be lost. The potential harm is small either way. Only **reversibility** changes.

I'm scoring just the edit to the demo list here. I'd give it a 1 for potential harm, compared with 3 for the live feature. To see where the advice changes, I tried all 25 combinations of potential harm and reversibility. I kept the other four scores at the Smart Categories values.

Read across for increasing harm. Read up for changes that are easier to undo. **AI** means the agent decides, **Approve** means AI proposes and a person approves, and **Human** means a person makes the decision.

![AI decides at harm scores 1–2 and reversibility scores 4–5. A person decides at harm scores 4–5 or reversibility scores 1–2. In the other cells a person approves an AI proposal.](./how-software-teams-change-with-ai/delegation.svg)

Look down the first column. The potential harm stays low. With the backup, I'd score reversibility at 5 and let the agent decide. If I could reconstruct the list by hand, I'd give it a 3. The tool recommends human approval. At 1, with no way to restore the list, it leaves the decision to a person.

For a live product, I'd ask about undoing twice. **Can we revert the code? Can we undo what it did to a customer?**

### What I'd try this week

Pick a feature you shipped last month. Ask two teammates separately **who can roll it back at 3 a.m. without asking permission, and what would justify it?** If the answers differ, there's a decision to make while everyone's awake. Even if they agree, I'd ask what we'd still need to fix for customers afterward.

If reviews are piling up, set a limit on how many changes can wait for review at once. ACME used five. Try it for one sprint and compare it with the previous one. Did the median wait for a first review fall? Did more features ship? How much work did the team have to redo?

If the queue shrinks and customers are still waiting, follow one feature to the next place it stopped. That's where I'd look for the next responsibility someone can take on.

## What I'd do with the time

I keep coming back to that BA. Suppose an agent can turn my meeting notes into a perfectly good first draft of the requirements for spending categories.

I'd take one transaction back to the customer. Say they use the category to decide which budget pays for each expense. Someone buys dinner on a business trip. The traveler calls it a meal. Finance calls it travel. **Whose budget should it come out of?**

The agent could have spotted that ambiguity. It could even have suggested a sensible rule. Somebody still has to get the people who own those budgets to agree.

It's similar for the developer and the tester. One agent can write the code and the tests. Someone still has to ask whether the rule itself is right. How much of the rest I'd hand over depends on how bad a mistake would be, and whether we could undo it.

That's what I mean by a role changing. If the agent can draft the document, I'd spend the time it saves me in the conversation that changes what's in it.
