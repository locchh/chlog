---
title: "To Coding and Beyond"
description: "Why AI design tools still lag behind coding agents, what design needs before it can call a job done, and the first layer to build"
pubDate: "2026-12-21"
updatedDate: "2026-12-30"
dense: true
author: "locchh"
tags: ["agent", "design", "ai", "2026"]
draft: false
---

Coding agents are now good at their job. So people expect the same agents to design screens, model 3D parts, and lay out circuit boards. Then they try an AI design tool and the result feels unfinished. A sign-up card looks right in the tool, but it still has to be rebuilt in code, and pixels can go missing on the way. **Why does design lag so far behind coding, when the same models power both?**

This post argues that two foundations of AI design are still weak. One is the **core action**, which is what the agent actually writes. The other is the **check loop**, which is how anyone knows the result is right. Adding more tools and more agents on top doesn't fix either one.

Three points along the way also hold outside design. **Agents can do the work, but a person still checks it. Doing the work is not the same as a company adopting it. And the right path depends on how long the project will live, and on where people review the work.**

## Agents reach new fields by writing code

To see what is special about design, start with the other fields. Agents are moving into many at once, and wherever the product is not code, they use the same trick. Look at the third column. **MCP** (Model Context Protocol) is a standard way to give an agent tools that talk to another program.

| Field | Examples | What the agent writes | Who checks the result |
|---|---|---|---|
| 3D | [Blender MCP](https://github.com/ahujasid/blender-mcp), the [Blender connector for Claude](https://www.anthropic.com/news/claude-for-creative-work) | Commands and Python scripts that run inside Blender | A person looking at the render |
| Mechanical CAD | The [Autodesk Fusion connector for Claude](https://all3dp.com/4/claude-comes-to-cad-anthropics-ai-can-now-help-build-3d-models-in-autodesk-fusion/), Zoo's [Zookeeper](https://www.digitalengineering247.com/article/zoo-introduces-zookeeper-agent-for-cad-design/products) | CAD commands, or code in a CAD language | The engineer |
| Electronics | [KiCad MCP servers](https://github.com/mixelpixx/KiCAD-MCP-Server) | Commands that edit the schematic and the board | KiCad's built-in checks, then the engineer |
| Office | [Agent Mode in Word, Excel, and PowerPoint](https://microsoft.com/en-us/microsoft-365/blog/2026/04/22/copilots-agentic-capabilities-in-word-excel-and-powerpoint-are-generally-available/) | Formulas, tables, and slides, edited right in the file | The agent itself, then the user |

In every row, the agent does not click or drag. **It writes code or commands, and the software draws for it.** So the industry is pulling every field back to the one action that agents already do well. But being able to write the commands is not the same as getting a right result.

## Agents can do the work, but a person still checks it

In coding, the code is the product, so a test can judge it directly. In other fields, the code only makes a board, a part, or a screen. **The code is a middle step, and nothing in it reports right or wrong by itself.** The result needs its own check. This table shows how well that check works in three fields:

| Field | What checks the result | What the check found |
|---|---|---|
| Coding | Automated checks that grade the code directly | My team got all 507 points that came from automated code checks in the final match of the [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/) contest, where teams of coding agents competed. The points we lost came from elsewhere |
| Circuit boards | KiCad's electrical rule check | It gave only a warning, not an error, for a wiring mistake in a circuit Claude drew ([JLCPCB](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code)) |
| Interface design | A model looking at the rendered page | Models correctly named the visual issues only about 27% of the time ([DesignBench](https://arxiv.org/abs/2506.06251)) |

Of these three, only coding has a check that grades the product itself. A machine checker helps in other fields, but it only catches the kinds of error it was written to catch. The rest depends on a person's eye.

**A good eye is not enough, because the work also needs domain knowledge.** In the same JLCPCB trial, Claude redesigned a common power-supply circuit. The sample design it started from had 4 problems when it was checked against the parts' datasheets. The MCP server builds exactly what it is told, so someone who understands the parts has to check the design first. CAD shows the same gap. A [Fabbaloo article](https://www.fabbaloo.com/?p=238331) concludes that text-to-CAD systems can sometimes follow machining instructions, but do not yet behave like an experienced engineer.

So in all these fields, a person still checks the result and brings the knowledge the agent lacks. Yet even a right result does not mean a company will use it.

## Doing the work is not the same as adopting it

**Being able to do a task is only the entry ticket. A company adopts an agent when it is stable, the system around it works, its cost is predictable, and someone can sign off on its output.** Each of those four is still a barrier:

| Barrier | Evidence |
|---|---|
| Stability | On real multi-sheet Excel workflows, the best model solved only 34.89% of the tasks ([SpreadsheetBench 2](https://arxiv.org/abs/2606.29955)) |
| Infrastructure | In the [Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/) contest, only 4 of the 15 problems that cost points or time came from the agent. The other 11 came from the system built around it |
| Cost | Converting a design used about 10 times the tokens of making it. It took many more turns, in a session that was already 4 hours old (see the measured run below) |
| Responsibility | [KiCad MCP Pro](https://github.com/oaslananka/kicad-mcp-pro) says it is "not an automated sign-off authority". A person still has to answer for the result |

Coding has got furthest past these barriers. The last one, signing off, depends on being able to check the result, and that is where design is weakest. So before asking how far an agent can go in design, it helps to see why coding got so far.

## Why coding matured first

Strip away everything else and a coding agent does one thing. It **turns model tokens** (the small pieces of text a model outputs) **into code**. That core action was already solid, for three reasons:

- Code is text, and text is what a model produces most naturally.
- Code **is** the product. Once written, it can run and be tested at once.
- Nobody has to rebuild it in another form before it reaches the user.

Interface design differs on all three points. The last row matters most:

| | Coding | Interface design |
|---|---|---|
| Core action | model tokens → code | model tokens → a drawing (no agreed format) |
| Is the output the product? | Yes | Not yet. It still has to be translated into code |
| What an "error" is | A red test, a broken build | Only partly defined. "Beautiful" and "what the designer meant" are not defined yet |

More agents and more automation will not close these gaps. **Before an agent can design well, the field must settle what the agent writes and how its output is judged.** Judging needs a target, so the next question is what "done" should mean for design.

## What design needs before it can call a job done

Here are four goals. The first three are about the product, ordered from easy to check by machine to hard. The fourth is about the process:

1. **Pixel perfect.** The code matches the design.
2. **Consistent with the design system.** The screen uses the existing components and **design tokens** (named values for colors, spacing, and type), and invents no stray values.
3. **Right where the mockup is silent.** Screen sizes, real content such as long names and empty lists, states such as loading and error, and accessibility.
4. **Less work reaches people.** People decide only what needs taste and intent. They stop hunting small mistakes.

The first goal sounds the most concrete, so it is the place to start.

### Pixel perfection comes from removing the translation

My argument is that most pixel differences are born in the translation from design to code. If so, pixel perfection does not come from drawing carefully. **It comes from how you handle the translation step.** There are two ways.

**Way 1, measure and fix.** Take a screenshot of the product, lay it over the mockup, fix the differences, and repeat:

```mermaid
flowchart TB
    M["Mockup in a<br/>design tool"] --> T["Translate:<br/>rebuild it in code"]
    T --> P["Product code"]
    P --> S["Screenshot and<br/>overlay on mockup"]
    S --> D{"Pixels differ?"}
    D -->|"yes"| F["Fix the code"]
    F --> S
    D -->|"no"| OK["Matches, until<br/>the next change"]
```

The loop costs effort, and it must be redone after every change.

**Way 2, remove the translation.** Design and code share one set of design tokens and one set of components, and the same rendering engine (the software that turns them into pixels, such as the browser) draws both. There is no mockup to rebuild and no screenshot to compare:

```mermaid
flowchart TB
    G["Shared design tokens<br/>+ shared components"] --> E["Design directly on code,<br/>drawn by the same rendering engine"]
    E --> P["Product code"]
    P --> X["The design is the product:<br/>nothing to compare"]
```

In practice the two ways work together. A design system already gives a team shared tokens and components. But as long as the design lives in a separate drawing tool, you still need way 1 to catch what slips through.

### Pixel perfection is only the floor

Even a perfect match only covers what was drawn: one screen, at one size, with sample content. A screen can match the mockup pixel for pixel and still fail goal 3. **The real target is a product that works the way the designer meant, for real users.**

So how close do today's tools get to these four goals? First, it helps to see what kinds of tools there are. Then one test run gives part of the answer.

## Today's tools split into four camps

The camps differ in what the agent writes, and so in how much translation is left. A and B are the main roles. C and D sit beside them.

- **(A) Generate a first draft from a brief.** [Open Design](https://github.com/nexu-io/open-design), [Claude Design](https://claude.com/product/design), [Google Stitch](https://stitch.google.com/) and [Figma Make](https://www.figma.com/make/) turn a written brief into a first design. They all produce a draft. None of them produces the product. Open Design's draft is a web page, but another agent still has to turn it into your product's code.
- **(B) Let an agent read and write a design canvas over MCP.** [Penpot MCP](https://penpot.app/penpot-mcp-server), [Figma MCP](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/), [pen.dev](https://www.pencil.dev/) and [OpenPencil](https://github.com/open-pencil/open-pencil) carry the draft into a real design file. That file still sits between the agent and the product.
- **(C) Go straight to code.** With [v0](https://v0.app/) and [Lovable](https://lovable.dev/), the output is code. [Onlook](https://github.com/onlook-dev/onlook) opens your own repo and lets your agent change it on a canvas, so what you design is the real product. This is way 2 in tool form.
- **(D) Share a file that describes the design.** This is [`DESIGN.md`](https://getdesign.md/what-is-design-md), and it works beside the other three.

### `DESIGN.md` carries taste across tools

Camp D is the trend I'd watch most. **`AGENTS.md` tells a coding agent how to work in a repo. `DESIGN.md` tells any agent how the product should look.** [Google's spec](https://github.com/google-labs-code/design.md) covers things like colors, typography, layout, components, and do's and don'ts.

One file works for Claude Design, Stitch, v0, Claude Code, and others. That solves a problem from an earlier post, [Agent-Driven Design](https://locchh.github.io/chlog/blog/agent_driven_design/). The Claude inside Open Design and the Claude in the user's own chat shared no context, so they could disagree about taste. With the design's look and rules in a file, every agent gets the same description.

A list of camps says what exists, not how well it works. For that, we need a measured run.

## One measured run shows where pixels leak

The only measured run in this post also comes from Agent-Driven Design. It took one small design through camps A and B:

<div class="example">

**Example · A sign-up card, from brief to Penpot**

The task was to build a sign-up card with Open Design, then rebuild the same card in Penpot, an open-source design tool, through MCP. A turn is one agent step.

| | Design (Open Design) | Conversion (Penpot MCP) |
|---|---|---|
| Clock time | 1m58s | 13m24s |
| Agent turns | 4 | 63 |
| Model tokens (re-read ones counted at 10%) | ~171.5K | ~1.81M |

The conversion used about 10 times the tokens. It took many more turns, and it ran in a session that was already 4 hours old, so every turn read that history again.

By eye, the Penpot version was missing roughly 3% of the card's visible surface: the grid background, two small logos, and the password strength bar.

</div>

So pieces went missing at the one translation that was tried. It ran from code into a design file, so it only hints at what gets lost the other way, from design to code. This run didn't measure that step. Together with the tools above, the run shows three weaknesses:

- **The core action is not settled.** Open Design writes an HTML page. Penpot's agent writes a script that draws shapes, and its first three attempts failed. With pen.dev, the agent writes the design file itself as text. The field hasn't agreed on one of these.
- **Looking back is not the default.** The tools can take a screenshot, but nothing forces the agent to look at it before it says it is done. I found no tool here that blocks "done" when the design misses a state, the way a failing test blocks a coding agent.
- **Rules live mostly in the prompt.** A skill or a design system is advice to the agent. Code doesn't enforce it.

None of the four goals has been shown to be reached. A team still has to choose a tool, though.

## Different projects fit different camps

The four camps are not ranked, so the choice depends on the project. Start with what each path costs over time. [When Code Is Cheap](https://locchh.github.io/chlog/blog/when_code_is_cheap/) quotes the Microsoft AI Decision Framework, a guide on Microsoft's GitHub:

> "Building got cheap. Owning didn't."

So the real choice is between a path that is cheap to build and a path that is cheap to own. The project's size decides which one wins. Size here means how long the project lives, how many screens repeat, how often the design changes, how many people edit it, and where people review the output. For large projects, one thing matters even more than the cost: where people review the work.

| Project | Path | Why |
|---|---|---|
| Small and short-lived (a landing page, a demo, a prototype) | Generate a draft or code directly (camp A or C), then throw it away | There is no maintenance phase, so this is the cheapest |
| Medium, with an unknown lifetime | Generate directly first. When screens start to repeat, pull them into design tokens, components, and a `DESIGN.md` (camp D) | You pay for structure only once you see the need |
| Large, long-lived, with many people | The AI writes into a design file (camp B), goes through the design system (camp D), and only then becomes code | The design file is where users and stakeholders review, comment, and keep versions. Going straight to code skips that place. This path isn't cheap to own yet, though, because code that models write from a design file is still hard to maintain ([Figma2Code](https://arxiv.org/abs/2604.13648)) |

The large-project row holds the main point for big companies. **"Done" is decided by whoever receives the output.** In a large company, that is often the person who reviews in a design tool such as Figma, not the person who reads code. **So for large companies that review this way, camp B is the one that must mature, not camp C.**

Keeping the design file has a price, because the translation step stays. Two rules from earlier posts help keep that price down:

- **Let the agent do the cheap, throwaway parts** such as screen drafts, and **keep people on the parts that are hard to reverse**, such as design tokens, components and conventions.
- **Present every choice with its reversal cost.** If we pick this path now and must change it later, what will that cost? This comes from [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/).

Inside a camp, the tool depends on what the team already uses:

| Need | Use |
|---|---|
| Self-hosted and fully open source | Open Design, then Penpot MCP |
| Developers want the design in Git, inside their IDE | pen.dev |
| Design directly on the real codebase | Onlook |
| The team already uses Figma | Figma Make and Figma MCP |
| Explore ideas quickly, for free | Google Stitch |

Of these tools, only Open Design and Penpot MCP have been run by hand, in the earlier post. The rest comes from their own pages, checked on 2026-12-21.

Whichever tool a team picks, the four goals stay open. It is tempting to close them by adding more agents, the way coding did. But coding's own automation is not finished either.

## Coding is not finished either

[Gas Town](https://github.com/gastownhall/gastown) is an open-source system for running many coding agents together. It has agents that watch other agents and a queue that merges finished work one change at a time. But "done" there mostly means passing the checks that the project sets up itself. If nobody names the tests, "done" can mean that no test ran at all. The watchers find and restart stuck agents. They don't judge the work.

The Agent Fleet contest showed what a weak setup costs. Even my team, which won, lost 221 of the final match's 1000 points, and 202 of those came from three faults of our own setup, not from the code. In two of the three, a worker went wrong and nothing around it caught the mistake. A backup agent with the same model and the same brief didn't help either. In the records we could read, it never once turned a wrong answer into a right one before submission.

So even in coding, the setup around the agents doesn't catch what they get wrong unless someone builds a check for it. **That suggests getting one agent and its check right before adding more agents around it.**

## Maturity grows from the inside out

That order runs across three layers: the **model**, the **harness** (everything that turns the model into one working agent), and **automation** (the system that runs many harnesses).

```mermaid
flowchart TB
    M["Model<br/>writes text,<br/>reads images"] --> H["Harness<br/>makes one working agent:<br/>action, loop, context, hooks"]
    H --> A["Automation<br/>runs many harnesses:<br/>queue, isolation, watchers"]
    A --> O["Results, multiplied:<br/>right or wrong"]
```

The harness can correct the model. Automation only **multiplies** what is inside it. If the inside is still wrong, you get more wrong results, faster. So here are the three layers in order, starting with the model.

### The model compares images poorly and has no style of its own

For coding, a model only needs to read and write text. For design, it must also **look at an image and judge it**, and this is where it is much weaker.

**Seeing is fair, but reasoning about what it sees is weak.** In [an eye test with simple shapes](https://arxiv.org/abs/2407.06581), 2024 models did well when the shapes were far apart and failed when they overlapped or sat close together. [A 2026 test](https://arxiv.org/abs/2606.07861) found that newer models see small targets well enough, but still count and compare them poorly. Finding a few pixels of difference between two images is exactly that kind of task. **So give pixel comparison to code, not to the model's eyes.**

**Turning a screen into code is not good enough to ship either.** Models [miss elements and get the layout wrong](https://arxiv.org/abs/2403.03163), and [their code often doesn't adapt to the screen size](https://arxiv.org/abs/2604.13648).

**The model also has no style of its own.** When nobody steers it, the output drifts to the average of its training data. Anthropic [names the typical result](https://claude.com/resources/articles/improving-frontend-design-through-skills): the Inter font and a purple gradient on a white background. This one is easier to fix, because models usually follow a style they are given. It can come from a `DESIGN.md`, a design system, or a skill, which is a file of instructions for one kind of task.

The weak eye is harder. Researchers now train models specially [to draw](https://arxiv.org/abs/2412.11102) or [to learn from screenshots](https://aclanthology.org/2026.acl-long.1167/). Until that reaches the models we use, the next layer has to make up for it.

### The harness has to close the loop

The two weak foundations from the start of this post, the core action and the check loop, both live in the harness. **So for design, the harness is the layer to build first.** Four of its parts would need to change most:

- **Core action.** The agent should write a text format that models write well and that shares design tokens and components with the code. Onlook goes furthest, because it writes straight into the real repo. That suits teams that can review the running screen. A large company that reviews in a design tool still needs camp B, and has to check the translation too.
- **Loop.** "Run" means rendering an image and showing it back to the agent. An "error" must be something a machine can check, such as a value outside the design tokens, a missing state, or low contrast.
- **Context.** The design's look and rules live in the repo, not in the chat.
- **Hooks.** A hook is code that runs at a fixed step. Here it blocks the hand-off while a check fails. In the Agent Fleet contest, a message that only asked the agent to take a screenshot was sometimes ignored, and the fix was to do that step in code.

This diagram puts those parts into one loop. Each check that fails sends the work back before a person ever sees it:

```mermaid
flowchart TB
    W["Agent writes the design as text,<br/>with shared design tokens and components"] --> R["Render to an image"]
    R --> C{"Machine checks:<br/>off-token values, missing states,<br/>contrast, and a pixel diff<br/>if there is a mockup"}
    C -->|"fail"| W
    C -->|"pass"| P["A person reviews<br/>intent and taste"]
```

Does looking back help? Yes, but it is costly and has a ceiling. Two studies let a second model review the rendered image. In [the first](https://arxiv.org/abs/2604.05839), the quality score rose by up to 17.8% after three rounds, and each round cost more compute. [The second](https://arxiv.org/abs/2603.14724) found that the better the first draft, the less the later rounds help. Neither one tested a loop built on checks in code, so that part is still my suggestion.

Once one agent works inside a loop like this, it is natural to want many of them. For design, that can wait.

### Automation can wait

Tools such as Gas Town already run many tasks at once, with no person watching each session. **But this layer only makes more, not more right.** In design, the slow step is the person who reviews. [Through a Senior's Eyes](https://locchh.github.io/chlog/blog/through_a_seniors_eyes/) explains this with **Little's Law**: if drafts arrive faster while reviews stay as slow as before, the queue only grows longer.

One cheap part is worth taking early. Save the work outside the session, so the next agent can continue when a session dies.

### Taste and intent stay human

Three kinds of work remain with people:

- **Intent:** what users really need, and whether the brief says that.
- **Taste and difference:** AI pulls results toward the average of its training data.
- **Trade-offs** decided with product and engineering.

A good harness does not replace a person in this work. **It only makes sure that person receives fewer small chores.** Put together, the three layers and the person could look like the demo below.

## A draft architecture for a demo

> **Draft, a suggestion only.** This architecture has not been built or tested. It shows one way the three layers could fit together in a design demo. Every part, and every choice of tool, is open to change.

The table gives each layer a job, a part a demo could use, and what could replace it. The last row is the canvas the agent works on. The check gate is the same check as in the harness section. With one worker, it runs as a hook inside the harness. With many workers, the automation layer runs it for all of them:

| Layer | Job | Suggested part | Could be replaced by |
|---|---|---|---|
| **Automation layer** | Task queue, dispatch, a check gate (a step that accepts or rejects a result), handing stuck work to a person | A small custom TUI (a text-based app in the terminal) | [Gas Town](https://github.com/gastownhall/gastown) |
| **Worker** (one agent in its harness) | Takes one task and does it over MCP | Claude Code | Codex (OpenAI's coding agent) |
| **Model** | Produces the tokens inside the worker | Claude | GPT |
| **Runtime** (the design canvas) | Where the design file lives | [Penpot](https://penpot.app/penpot-mcp-server), because it is open and already tried in the earlier run | [Figma](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/), [pen.dev](https://www.pencil.dev/) |

Each part can be swapped. The flow between them is what matters:

```mermaid
graph TB
    A["Automation layer<br/>queue · dispatch · check gate · escalation"]
    W["Worker<br/>Claude Code / Codex"]
    M["Model<br/>Claude / GPT"]
    R["Runtime<br/>Penpot / Figma / pen.dev"]
    A -->|"assigns a task"| W
    W -->|"result + screenshot"| A
    W --> M
    M ~~~ R
    W -->|"MCP"| R
    A -->|"passed work,<br/>or stuck work"| P["A person reviews<br/>intent and taste"]
```

The worker sends back a screenshot with every result, so the gate checks the image and the design file, not the agent's word. Work that passes still goes to a person, who reviews intent and taste. **The worker and its check matter most, so a first demo could start with one worker, its check and no queue at all.** This demo tests the check loop, not what the agent should write. So it still uses a design file, and the step from there to product code stays open.

You do not need any of this to begin. The first step is much smaller, and it works on code you already have.

## A first step this week

Pick one screen your team already ships. Write its look and rules into a `DESIGN.md` in the repo. Then add one machine check before hand-off: a script that fails if the screen's code uses a color or spacing value that is not in your design tokens.

That turns part of goal 2, consistency with the design system, from advice in a prompt into a rule enforced by code. **Start with the check, not with more agents.**

## What I have not tested yet

Some parts of this post are my own reasoning, not results from real design work. That includes the comparison with coding and the section on where pixel perfection comes from. I think they hold, but they need examples from a designer's daily work. Would a designer agree that the translation step is where most of their pixels go missing?
