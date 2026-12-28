---
title: "To Coding and Beyond"
description: "Why AI design tools still lag behind coding agents, what design needs before it can call a job done, and the first layer to build"
pubDate: "2026-12-21"
dense: true
author: "locchh"
tags: ["agent", "design", "ai", "2026"]
draft: false
---

Coding agents are now good at their job. So people expect the same agents to design screens, model 3D parts, and lay out circuit boards. Then they try an AI design tool and the result feels unfinished. A sign-up card looks right in the tool, but it still has to be rebuilt in code, and pixels go missing on the way. **Why does design lag so far behind coding, when the same models power both?**

This post argues one answer. Two foundations of AI design are still weak: the **core action** (what the agent actually writes) and the **check loop** (how anyone knows the result is right). The check loop is even harder because models compare small visual details poorly. Meanwhile, a lot of **wrapping** (extra tools and automation) has already been built on top of them. The only hands-on test in this post comes from an earlier one, [Agent-Driven Design](https://locchh.github.io/chlog/blog/agent_driven_design/), which tried two of these tools.

Three points along the way also hold outside design. **Agents can do the work, but a person still checks it. Doing the work is not the same as a company adopting it. And the right path depends on how long the project will live, and on where people review the work.** The post ends with a draft architecture for a demo, offered as a suggestion, not as a tested design, and one small first step.

## Agents reach new fields by writing code

To see what is special about design, start with the other fields. Agents are moving into many at once: research, back office, office work, 3D, CAD, electronics, and user interface design. In every field where the product is not code, they use the same trick. This table shows it in four fields. Look at the third column, "what the agent writes". **MCP** (Model Context Protocol), which appears in most rows, is a standard way to give an agent tools that talk to another program:

| Field | Examples | What the agent writes | Who checks the result |
|---|---|---|---|
| 3D | The community Blender MCP (open source, about 40K GitHub stars); the official Blender connector for Claude, built by the Blender team (28 April 2026); 3D-Agent | Commands and Python scripts that run inside Blender | A person looking at the render |
| Mechanical CAD | The Autodesk Fusion connector for Claude (same release, 28 April 2026); Zoo's Zookeeper (February 2026); CadQuery | CAD commands over MCP (Fusion), code in Zoo's own CAD language, KCL (Zookeeper), or Python code (CadQuery) that exports a STEP file (a standard CAD exchange format) | The engineer. The CADDesigner research lets the agent look at images of its own model and fix it |
| Electronics (PCB) | KiCad MCP servers (KiCAD-MCP-Server, KiCad MCP Pro); a JLCPCB trial with Claude Code (October 2026, updated December 2026) | Commands that edit the schematic and board, through KiCad's API or its files | KiCad's built-in checks for wiring mistakes and layout-rule mistakes (ERC and DRC), then the engineer |
| Office | Agent Mode in Word, Excel, and PowerPoint, part of Microsoft 365 Copilot (generally available 22 April 2026) | Formulas, tables, and slides, edited right in the file | The agent itself, in a loop of do, check, fix (the weakest kind of check, as the model section shows); then the user |

In every row, the agent does not click or drag. **It writes code or commands, and the software draws for it.** So the industry is pulling every field back to the one action that agents already do well. But being able to write the commands is not the same as getting a right result.

## Agents can do the work, but a person still checks it

**Outside coding, the code an agent writes is only a middle step, and nothing in it reports right or wrong by itself.** In coding, the code is the product, so a test can judge it directly. In other fields, the code makes a board, a part, or a screen, and that result needs its own check. This table compares how well that check works in three fields:

| Field | What checks the result | What the check found |
|---|---|---|
| Coding | Automated checks that grade the code directly | My team got all 507 points given by automated code checks in the final, scored match of the [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/) contest, where teams of coding agents competed. The points we lost came from elsewhere (see "Coding is not finished either") |
| Circuit boards | KiCad's electrical rule check (ERC) | It gave only a warning, not an error, for a wiring mistake in a circuit Claude drew, in a trial by [JLCPCB](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), a circuit-board maker. The mistake was found by comparing the netlist (the list of which pins connect to which) pin by pin |
| Interface design | A model looking at the rendered page | Models correctly named the visual issues only about 27% of the time ([DesignBench](https://arxiv.org/abs/2506.06251), details in the model section) |

So only in coding does the check grade the product itself. This diagram shows where a check sits in these fields, when a field has one:

```mermaid
flowchart TB
    A["Agent writes code<br/>or commands"] --> B["The software draws<br/>Blender, Fusion, KiCad, Excel"]
    B --> C{"Machine checker<br/>such as ERC/DRC"}
    C -->|"fails"| A
    C -->|"passes"| D["A person looks at it"]
    D -->|"not right"| A
```

So a machine checker helps, but it only catches the kinds of error it was written to catch. In 3D and in interface design, no machine checker is built into the usual workflow. Those fields depend on a person's eye.

**A good eye is not enough, because the work also needs domain knowledge.** In the same JLCPCB trial, Claude redesigned a common 5A buck converter (a power-supply circuit). The original design had 4 problems when it was checked against the parts' datasheets. The MCP server builds exactly what the netlist says, so someone who understands the parts has to check the design before the agent starts.

CAD shows the same gap. A [Fabbaloo article](https://www.fabbaloo.com/?p=238331) (2026) concludes that text-to-CAD systems can sometimes follow machining instructions, but do not yet behave like an experienced engineer.

In 3D, the evidence points to the value of review. [A study](https://arxiv.org/abs/2601.05016) (January 2026) found that adding a critic agent (a second agent that reviews the work) and a human supervisor gave better results than giving Blender MCP one command and taking what came back. Other evidence for 3D is thin: the speed claims for 3D-Agent come from their own developer, and nobody else has checked them.

So in all these fields, a person still checks the result and brings the knowledge the agent lacks. Yet even a right result does not mean a company will use it.

## Doing the work is not the same as adopting it

**Being able to do a task is only the entry ticket. A company adopts an agent when it is stable, the system around it works, its cost is predictable, and someone can sign off on its output.** This table lists those four barriers with the evidence for each:

| Barrier | Evidence |
|---|---|
| Stability | On real multi-sheet Excel workflows, SpreadsheetBench 2 (June 2026, 321 workflows) found the best model solved only 34.89% of them, and 12% of its debugging tasks. An older, easier benchmark is not comparable: at launch (September 2025), Microsoft measured its own Excel Agent Mode on SpreadsheetBench (912 tasks) at 57.2% of tasks solved, against 71.3% for people |
| Infrastructure | In the Agent Fleet contest, most problems came from the system built around the agent, not from the agent (see "Coding is not finished either"). AutoCAD 2027's official MCP server is still a Windows-only preview that mostly reads drawings; to use Claude or ChatGPT with AutoCAD, you need a community server |
| Cost | The same design-conversion task cost roughly 10 times more tokens in a 4-hour-old session than the estimate for a fresh one (see the measured run below) |
| Responsibility | KiCad MCP Pro describes itself as a "professional first-pass design and review assistant, not an automated sign-off authority". A person still has to answer for the result |

Coding has got furthest past these barriers, though not all the way. The last one, signing off, depends on being able to check the result, and that is where design is weakest. So before asking how far an agent can go in design, it helps to see why coding got so far.

## Why coding matured first

Coding went that far because of one simple core action. Strip away everything else and a coding agent does one thing: it **turns model tokens** (the small pieces of text a model outputs) **into code**. That is, it writes or edits a text file. The rest (tools, hooks, many agents) is built around that action.

Coding got ahead because that core action was already solid, for three reasons:

- Code is text, and text is what a model produces most naturally.
- Code **is** the product. Once written, it can run, be diffed, and be tested at once.
- Nobody has to rebuild it in another form before it reaches the user.

That is why automated checks alone could grade the code in the coding row of the check table above.

Interface design differs on all three points. First, the core action is not settled: should the model's output become HTML, a piece of JavaScript that calls a plugin's API, or a canvas's JSON file? Second, the design is **not yet** the product, because it still has to be translated into code. Third, that translation is where pixels get lost: a person (or an agent) looks at the drawing and rebuilds it somewhere else.

The table below puts the two side by side. The last row matters most:

| | Coding | Interface design |
|---|---|---|
| Core action | model tokens → code | model tokens → a drawing (no agreed format) |
| Is the output the product? | Yes | Not yet; it still has to be translated into code |
| What "run" means | Build, run tests | Render an image |
| What an "error" is | A red test, a broken build | Only partly defined: a difference from a reference image, a wrong design token (see goal 2 below), an accessibility failure. "Beautiful" and "what the designer meant" are not defined yet |

None of these gaps is about how many agents you run, so adding more agents and automation will not close them. **Before an agent can design well, the field must settle what the agent writes and how its output is judged.** Judging needs a target, so the next question is what "done" should mean for design.

## What design needs before it can call a job done

A check loop needs a goal to check against. Here are four goals. The first three are about the product, ordered from easy to check by machine to hard. The fourth is about the process:

1. **Pixel perfect.** The code matches the design. This is the hand-off contract between designer and front-end developer: "did you build exactly what I drew?"
2. **Consistent with the design system.** The screen uses the existing **design tokens** (named values for colors, spacing, and type) and components, and invents no stray values.
3. **Right where the mockup is silent.** Screen sizes, real content (long names, translations, empty lists), states (loading, error, hover, focus), and accessibility.
4. **Less work reaches people.** People decide only what needs taste and intent. They stop hunting small mistakes.

The first goal sounds the most concrete, so it is the place to start.

### Pixel perfection comes from removing the translation

My argument is that most pixel differences are born in the translation from design to code. If so, pixel perfection does not come from drawing carefully. **It comes from how you handle the translation step.** There are two ways.

**Way 1, measure and fix.** The difference between two images can be measured. So take a screenshot of the product, lay it over the mockup, find the differences, fix them, and repeat. This diagram shows that loop:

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

**Way 2, remove the translation.** Design and code share one set of design tokens, one set of components, and are drawn by the same rendering engine (the software that turns them into pixels, such as the browser). This diagram shows the path without a translate step. There is no mockup to rebuild and no screenshot to compare:

```mermaid
flowchart TB
    G["Shared design tokens<br/>+ shared components"] --> E["Design directly on code,<br/>drawn by the same rendering engine"]
    E --> P["Product code"]
    P --> X["The design is the product:<br/>nothing to compare"]
```

When design and code share all three (tokens, components, and rendering engine), the design is the product, and there is nothing left to compare.

In practice the two ways work together. A design system gives a team two of the three conditions of way 2: shared design tokens and shared components. The third, the same rendering engine, only exists when you design directly on code. As long as the design lives in a separate drawing tool, you still need way 1, ideally as an automatic image comparison, to catch what slips through.

### Pixel perfection is only the floor

But even a perfect match only covers what was drawn: one screen, at one size, with sample content, in a still state. A screen can match the mockup pixel for pixel and still fail goal 3. And a version that is a few pixels off but handles every state well is often the better product.

**The real target is a product that works the way the designer meant, for real users.** That gap, between matching the mockup and working for real users, is also where designers and front-end developers need to talk the most. So how close do today's tools get to these four goals? First, it helps to see what kinds of tools there are. Then one test run gives part of the answer.

## Today's tools split into four camps

Today's AI design tools fall into four camps. They differ in what the agent writes, and so in how much translation is left. Two are the main roles: **(A) generate a first draft from a brief**, like Open Design, and **(B) let an agent read and write a design canvas over MCP**, like Penpot. Two related groups sit beside them: **(C) tools that go straight to code**, and **(D) a shared file that describes a design**.

### Draft tools stop at a draft

Camp A starts where every design starts, with a brief. These tools turn a written brief into a first design. The table shows which are open source and what each is known for:

| Tool | Open or closed | Main traits |
|---|---|---|
| **[Claude Design](https://claude.com/product/design)** (Anthropic) | Closed | Keeps the project's design system, accepts `DESIGN.md` as the source of truth, and generates design tokens, a UI kit, and a `SKILL.md` (an instruction file an agent loads for one kind of task). In May 2026, Open Design called itself an open-source alternative to it |
| **[Google Stitch](https://stitch.google.com/)** | Closed, free | Good for exploring ideas quickly. Supports `DESIGN.md`. One review complains that the output is mostly view-only: to change it you must write another prompt |
| **Figma Make** | Closed | Builds working prototypes in code from a prompt ("prompt to code"), inside Figma, using the team's design context (design system, images) |
| **Open CoDesign** | Open (MIT) | A desktop app that turns prompts, files and design systems into prototypes, slides and motion videos. Launched April 2026, works with many models (Claude, GPT, Gemini, Kimi, GLM, Ollama) |
| **Open Design** | Open (Apache-2.0) | A workspace where your own coding agent, or its cloud version, turns a brief into a prototype that follows your design system. It is the tool tested in the Agent-Driven Design post. Launched April 2026 and changing very fast: v0.8.0-preview when that post was written (May 2026), v0.27.4 in December 2026 |

All of these produce a draft. None of them produces the product. Camp B goes one step further and carries the draft into a real design file.

### MCP canvases keep a file between agent and product

Camp B picks up the draft. Its tools are canvases with an MCP server, so an agent can edit the design file. The table shows how each one lets the agent write:

| Tool | Open or closed | Main traits |
|---|---|---|
| **Penpot MCP** | Open (MPL-2.0) | Can be self-hosted. The agent writes by running JavaScript inside the plugin sandbox (a walled-off space for plugin code), through a tool called `execute_code`. One analysis names its weak spot: models saw less training data about Penpot's Plugin API than Figma's, so they write wrong commands more often. The Agent-Driven Design run hit something similar: three `execute_code` calls failed on quirks of Penpot's API before the fourth worked |
| **Figma MCP** | Closed | The largest ecosystem. **It can read and write:** the official docs (checked 21 December 2026) list write tools such as `use_figma`, `generate_figma_design`, `create_new_file`, and `html_to_figma`. Sources from before mid-2026, including the Thoughtworks Radar of April 2026, still call it read-only. Note: `html_to_figma` produces plain layers that use none of the design system's components or variables |
| **Pencil** (now called pen.dev) | Commercial, with a free trial | A design canvas built into the IDE and coding agents, also with desktop and web versions. The `.pen` file is open JSON that lives in the repo, so it can be committed to Git. Local MCP server that can read and write. Thoughtworks Radar put it in the Assess ring, meaning worth exploring but not yet recommended (April 2026) |
| **OpenPencil** | Open (MIT) | Reads and writes Figma `.fig` files, and opens `.pen` and `.sketch`. Comes with built-in AI, an MCP server, a CLI, and a Vue SDK. Launched February 2026, latest stable release v0.18.0 (December 2026). Has a `lint` command that checks naming, layout, and accessibility. Do not confuse it with OP Studio, a different project that used to be called OpenPencil and uses `.op` files |

So camp B still keeps a design file between the agent and the product.

### Code-first tools drop the design file

Camp C drops the design file: the agent writes product code directly.

- **[v0](https://v0.app/)** (Vercel) and **[Lovable](https://lovable.dev/)**: the output is code, and changes are made in code. This is the path closest to production.
- **Onlook** (open source, Apache-2.0, about 28K GitHub stars, a Y Combinator company): a desktop app that opens your own Git repo, runs your dev server on a canvas, and lets your agent (Claude Code, Codex) write the code. Its README says that what you design is the real product, not a mockup for someone else to rebuild. This is the opposite direction from the Agent-Driven Design pipeline: it designs directly on code.

Onlook is way 2 from the pixel-perfection section in tool form. But every camp still needs to know the project's taste, which is what camp D stores.

### `DESIGN.md` carries taste across tools

Camp D is not a tool but a file, and it is the trend most worth watching. According to the awesome-claude-design collection, Google Stitch introduced the idea first, and [getdesign.md](https://getdesign.md/what-is-design-md) then gathered examples into a collection. **`AGENTS.md` is the file that tells a coding agent how to work in a repo. `DESIGN.md` tells any agent, coding agents included, how the product should look:**

- [Google's current spec](https://github.com/google-labs-code/design.md) has ten sections, and you can leave any of them out: overview, colors, typography, layout, elevation and depth, shapes, motion, voice and content, components, and do's and don'ts. It can also hold exact values, such as color codes, in a form that a program can read.
- One file works for Claude Design, Stitch, v0, Claude Code, and others.
- It gives every agent the same lasting description of a design system. That also helps with the "two Claudes disagree" gap that the Agent-Driven Design post found: the Claude inside Open Design and the Claude in the user's own chat shared no context, so they can make different taste choices. Instead of leaving the design's DNA (its look and rules) in a chat's context, you store it in a file, such as `DESIGN.md` or your own `dna.yaml`, and give it to every agent. The roughly 150 design systems that ship with Open Design are built around a `DESIGN.md` file too.

A list of camps says what exists, not how well it works. For that, we need a measured run.

## One measured run shows where pixels leak

The only measured run comes from the Agent-Driven Design post. It followed one small design through two of the camps above:

<div class="example">

**Example · A sign-up card, from brief to Penpot**

The task: build a sign-up card with Open Design (camp A), then rebuild the same card in Penpot through MCP (camp B). The table shows each phase. Times are clock time for the whole phase. A turn is one agent step. **Effective tokens** count tokens the way that post did: tokens re-read from the cache count at 10% of their size.

| | Design (Open Design) | Conversion (Penpot MCP) |
|---|---|---|
| Clock time (mostly typing prompts, for the conversion) | 1m58s | 13m24s |
| Agent turns | 4 | 63 |
| Effective tokens | ~171.5K | ~1.81M |

The conversion used about 10 times the tokens of the design. But the post explains that most of this gap came from running the conversion inside a session that was already 4 hours old. Every turn re-reads the whole session history, so 4 hours of earlier work were dragged through each of the 63 turns. For a fresh session, that post estimates (without measuring) 150–200K tokens, close to the design phase.

Of the 63 conversion turns, four were attempts to draw the card with `execute_code`. The first three failed on quirks of Penpot's API, and the fourth worked.

By that post's own eyeball estimate, the Penpot version was missing roughly 3% of the card's visible surface: the grid background, the small logos on the GitHub and GitLab sign-in buttons, and the password strength bar. In the other direction, Open Design built more than the brief asked for: those two sign-in buttons (which the brief had ruled out), a password field, a terms checkbox, a loading state, and a success screen.

</div>

This diagram follows the card along the run. The dotted step at the end is the one nobody measured:

```mermaid
flowchart TB
    B["Brief:<br/>a sign-up card"] --> OD["Open Design<br/>writes HTML"]
    OD --> PM["Agent rebuilds it<br/>in Penpot over MCP"]
    PM --> E{"execute_code<br/>runs?"}
    E -->|"no, 3 times"| PM
    E -->|"4th try"| PF["Penpot file:<br/>about 3% missing"]
    PF -.->|"not measured"| C["Product code"]
```

So pieces went missing at the one translation that was tried, and the run says nothing yet about the leap from Penpot to code. Together with the tool list above, the run shows six weaknesses in the field:

- **The core action is not settled.** Earlier I named three options for what the model could write. The run used two of them:
  - Write code (Open Design, v0, Lovable). This action is solid. But in this run nobody gave Open Design a design system, so it wrote a standalone HTML file that uses none of a real product's design tokens or components. That still has to be translated.
  - Write a script that makes the software draw. Penpot MCP goes model output → JavaScript → plugin API → shapes, and that chain is where three calls failed.
  - Write the design file itself as text (Pencil's `.pen`, OP Studio's `.op`, both JSON). The run did not try it, but it is closest to how coding agents work.
- **Looking back is not the default.** The tools have screenshot tools (`export_shape` in Penpot, `get_screenshot` in Figma). But nothing forces the agent to look at the image before it says it is done.
- **Measures are thin and not built into the workflow.** Some machine checks exist (OpenPencil's `lint`, screenshot comparison, the benchmarks in the model section below). Open CoDesign goes furthest: a design can't count as done while the page fails to run or its design tokens are malformed. But I found no tool here that blocks "done" when the design misses a state or doesn't match a reference, the way a failing test blocks a coding agent.
- **Rules live mostly in the prompt.** Skills and design systems are advice, not rules enforced by code.
- **State lives in the chat's context.** The design's DNA is lost when the session ends, and two different agents can disagree about taste.
- **The projects are very new and change fast.** Open Design, Open CoDesign, and OpenPencil all launched in 2026. Open Design went from v0.8 to v0.27 in seven months. A workflow built today may need rebuilding in a few months.

Held against the four goals, the picture looks like this:

| Goal | How far today's tools reach |
|---|---|
| Pixel perfect | Not yet. The one translation tried (HTML → Penpot) lost roughly 3% of the surface, judged by eye. That step ran from code to a design file, the opposite direction of goal 1, so it only hints at the answer. The Penpot → code step was not measured |
| Consistent with the design system | Partly. `DESIGN.md` and design tokens exist, but nothing forces the agent to use them correctly |
| Right where the mockup is silent | Not measured in this run, and it leans toward "not yet". The Agent-Driven Design post notes that AI rarely designs for long content, right-to-left languages, or accessibility. Yet in the same run, Open Design added a loading state and a success screen on its own |
| Less work reaches people | Not measured in this run. An inference from Little's Law in [Through a Senior's Eyes](https://locchh.github.io/chlog/blog/through_a_seniors_eyes/): **Little's Law** says the work waiting in a queue equals how fast work arrives times how long each item waits. So if drafts are made faster while reviews stay as slow as before, the queue grows longer |

No goal has been shown to be reached. The run gives only a hint about pixels, and it did not measure the last two goals at all.

## Different projects fit different camps

No tool here has been shown to reach all four goals, but a team still has to choose one. The four camps are not ranked, so the choice depends on the project.

### Pick the camp by the project's size and lifetime

Start with what each path costs over time. [When Code Is Cheap](https://locchh.github.io/chlog/blog/when_code_is_cheap/) quotes the Microsoft AI Decision Framework, a practitioner's guide published on Microsoft's GitHub, in two short sentences:

> "Building got cheap. Owning didn't."

So the real choice is between a path that is cheap to build and a path that is cheap to own. The project's size decides which one wins, and lifetime usually matters most. Here size means five things: how long the project lives, how many screens repeat, how often the design changes, how many people edit it, and where the output is handed over and reviewed. For large projects, one thing matters even more than lifetime: where people review the work. This table maps size to a path:

| Project | Path | Why |
|---|---|---|
| Small and short-lived (a landing page, a demo, a prototype) | Generate a draft or code directly (camp A or C), then throw it away | There is no maintenance phase, so this is the cheapest |
| Medium, with an unknown lifetime | Generate directly first. When screens start to repeat, pull them into design tokens, components, and a `DESIGN.md` (camp D) | You pay for structure only once you see the need |
| Large, long-lived, with many people | The AI writes into a design file (camp B), goes through the design system (camp D), and only then becomes code | The design file is the hand-off product: it is measured, and it is where users and stakeholders review, comment, and keep versions. Going straight to code skips that place. The last step is still weak, though: code that models write from a design file is hard to maintain ([Figma2Code](https://arxiv.org/abs/2604.13648)) |

The large-project row holds the main point for big companies. **"Done" is decided by whoever receives the output**, as the tenth of the eleven questions in When Code Is Cheap puts it. In a large company, the receiver is the person who reviews in a design tool such as Figma, not the person who reads code. **So for large companies that review this way, camp B is the one that must mature, not camp C.**

Keeping the design file as the hand-off has a price, because the translation step stays. The sign-up card run showed the same kind of cost in the other direction, from code into a design file: calls that failed and pieces that went missing. Two rules from earlier posts help keep that price down:

- **Let the agent do the cheap, throwaway parts** (screen drafts, prototypes), and **keep people on the parts that are hard to reverse** (design tokens, components, conventions). This follows the fourth question in When Code Is Cheap.
- **Present every choice with its reversal cost**: if we pick this path now and must change it later, what will that cost? This frame comes from [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/).

Once the camp is chosen, a specific tool still has to be picked.

### Then pick a tool inside the camp

Inside a camp, the tool depends on what the team already uses and needs. Some answers span two camps. This table maps a need to a tool:

| Need | Use |
|---|---|
| Self-hosted and fully open source | Open Design → Penpot MCP (as in the Agent-Driven Design post) |
| Developers work in an IDE and want the design in Git | **Pencil (pen.dev)**, because it needs no Docker server to run (self-hosted Penpot does) and `.pen` files can be diffed |
| Design directly on the real codebase | **Onlook** |
| The team already uses Figma | Figma Make + Figma MCP |
| Explore ideas quickly, for free | Google Stitch |

> Note: of the tools named in this post, only Open Design and Penpot MCP have been run by hand (in the Agent-Driven Design post). The others were not installed. Licenses, versions, and star counts were checked against GitHub and official pages on 2026-12-21. Most judgments about quality come from blogs and comparison pages.

Whichever tool a team picks, those four goals stay open. It is tempting to close them by adding more agents and more automation, the way coding did. But coding's own automation is not finished either.

## Coding is not finished either

Coding is solid at the core action, but its **automation layer** (the system that runs many agents at once) is still young. [Gas Town](https://github.com/gastownhall/gastown), an open-source system for running many coding agents together, has all the parts of that layer: watcher agents at three levels, a merge queue (a line that merges finished work one change at a time), and telemetry (logs and metrics sent to a monitoring tool you choose).

But "done" in Gas Town mostly means passing the checks that the project sets up itself: type check, lint, build and tests. If `test_command` (the setting that names the tests) is left empty, that step is skipped, so "done" can mean that no test ran at all. The worker agent also reviews its own changes, and requiring a review from a person is off by default. So nobody else has to confirm that the result is what was wanted.

The watcher agents do not close that gap. Their job is to find and restart stuck agents, not to judge the work. By default they also run on the same model and settings as the worker agents, so they would share the workers' blind spots, although each role can be configured differently.

The Toward an Agent Fleet post put numbers on two problems: the system around the agent, and shared blind spots. First, of the 15 problems that cost points or time, only 4 were the agent failing to follow instructions. The other 11 came from the system built around the agent. Second, a backup agent with the same model and the same brief tended to make the same mistakes as the first, and in the records we could read, it never once turned a wrong answer into a right one before submission.

The score shows what a weak setup costs. Even my team, which won, lost 221 of the final match's 1000 points, and 202 of those came from three faults of our own setup, not from the code. In two of the three, a worker went wrong and nothing around it caught the mistake.

So even in coding, the setup around the agents brings its own faults, and it does not catch what the agents get wrong unless someone builds a check for it. **That suggests getting one agent and its check right before adding more agents around it.**

## Maturity grows from the inside out

That order runs from the inside out, across three layers: the **model**, the **harness** (everything that turns the model into one working agent), and **automation** (the system that runs many harnesses). At best, automation **multiplies** what is inside it. If the inside is right, you get more right results. If it is still wrong, you get more wrong results, faster. The harness is different. It can correct the model, most reliably when its checks do not depend on the model's own eye. This diagram shows the nesting:

```mermaid
flowchart TB
    M["Model<br/>writes text,<br/>reads images"] --> H["Harness<br/>makes one working agent:<br/>action, loop, context, hooks"]
    H --> A["Automation<br/>runs many harnesses:<br/>queue, isolation, watchers"]
    A --> O["Results, multiplied:<br/>right or wrong"]
```

The model section below is about design directly. The two sections after it first describe the coding side, where a working pattern exists, and then ask what design should take from it.

### The model compares images poorly and has no style of its own

The model is what produces the tokens. For coding, a model only needs to read and write text. For design, it must also **look at an image and judge it**, and this is where it is much weaker.

**Seeing is fair; reasoning about what it sees is weak.** The research points the same way across three years:

- The paper "Vision language models are blind" gave four 2024 models seven very simple geometry tasks, like an eye test: do two circles overlap, how many times do two lines cross. In the latest version of the paper (March 2025), the models averaged 58.07% correct answers, and the best, Claude 3.5 Sonnet, reached 77.84%, while people are expected to get 100%. When the shapes were far apart, the models got almost everything right. They failed when shapes overlapped or sat close together.
- FineSightBench (June 2026) tested newer models and separated "seeing" from "reasoning", with targets from 4 to 48 pixels in size. Seeing reaches its ceiling from about 12 pixels up: larger targets are not seen any better. Reasoning (counting, comparing, ordering small targets) stays weak even at larger sizes.
- What follows for pixel perfection (my inference): finding a few pixels of difference between two renders is a task of spatial comparison and location, exactly the kind of task models are still weak at. **So give pixel comparison to code, not to the model's eyes.**

**The same weakness shows when a model turns a screen into code.** Benchmarks for this exist, and the code models write in them is not yet good enough to ship. This table shows the three main ones (the conference names mark peer-reviewed papers):

| Benchmark | Scale | Main finding |
|---|---|---|
| Design2Code (2024, NAACL 2025) | 484 real web pages | Models are weakest at recalling every element on the page and getting the layout right |
| DesignBench (2025, updated March 2026) | 900 samples; React, Vue, Angular, and plain HTML/CSS; three tasks: generate, edit, repair | Generation produces rendering and compile errors. Editing and repair are held back by finding the right place in the code and spotting the visual problem: when asked to point out the visual issues on a page, models correctly named the issues only about 27% of the time on average |
| Figma2Code (ICLR 2026) | 3,055 samples, filtered to 213; 10 models | Commercial models match the image better, but are weak at responsive layout (layout that adapts to screen size) and maintainable code, partly because they copy raw values straight from Figma's metadata |

These benchmarks are the closest thing design has to a **grader**, an automatic judge of the output. But they grade the design → code step (goal 1), not whether the design is good. Figma2Code also touches goals 2 and 3: the code looks like the image but uses hard-coded values and does not adapt to screen size.

**Seeing is not the only gap: the model also has no style of its own.** When nobody steers it, the output drifts to the average of its training data.

Anthropic's article on [improving frontend design through skills](https://claude.com/resources/articles/improving-frontend-design-through-skills) names the typical result: the Inter font and a purple gradient on a white background. Style can also change from one session to the next. The Agent-Driven Design post found that two Claude sessions can disagree about taste: the one inside Open Design and the one in the user's chat (see camp D).

Both style problems can be reduced, because models usually follow a style they are given. A person decides the style, and it comes in from outside through skills, a `DESIGN.md`, or a design system. That is what camp D is for.

The weak eye is harder to fix. **Letting the model look back at its output and correct it helps, but it is costly and has a ceiling:**

- ReLook (ACL 2026) uses a loop of generate, diagnose, fix. During training, a vision model scores screenshots, and a broken render scores zero so the model cannot game the reward. At run time, the vision scorer can be removed and most of the improvement stays.
- Vision-Guided Iterative Refinement (April 2026) uses a vision model as a critic on the rendered page. The quality score rises by up to 17.8% after three rounds, but each round costs more compute. The authors also fine-tuned the code-writing model itself so it does better on the first try, and kept about 25% of the improvement that the critic rounds gave.
- Coding with Eyes, or VF-Coder (March 2026), adds looking at the interface and clicking it into the debug loop for desktop apps. With one model, Gemini-3-Flash, the task success rate rose from 21.68% to 28.29% on 984 tasks, a gain of 6.6 percentage points: useful, but still low in absolute terms.
- GameUIAgent (March 2026) generates editable Figma designs for game interfaces through an intermediate JSON description. It cites earlier results that a language model cannot reliably fix its own work when it is its own judge, so it uses a separate vision model as the critic. It also found that improvement across rounds has a ceiling: the better the first draft, the less the later rounds help.

> Numbers in this section, and in the SVG part of the next one, were checked against the arXiv abstracts on 2026-12-21. DesignBench, LLM4SVG, GameUIAgent, and Vision-Guided Iterative Refinement were also checked against the full text. The other papers were not read in full.

Five lessons follow from this research:

- **The limit of the eye is in the model.** The 2024 numbers are old, but the 2026 benchmark still shows weak reasoning about small details. Do not build a workflow that assumes the model can compare pixels exactly.
- **Style must come from outside the model.** Give it a `DESIGN.md` or skills, or every screen drifts toward the same average look.
- **Today the fix for seeing lives in the harness:** render the output, then show the image to the model. It works, but it is costly and has a ceiling.
- **The checker should differ from the maker.** This matches the Toward an Agent Fleet result above: agents with the same model tend to make the same mistakes. The supervisor there used the same model as the workers, and it almost never sent anything back.
- **Design needs both a better model and a better harness.** In the fleet contest, the strongest model was open to every team, and the lost points came mostly from the setup around the agents (see "Coding is not finished either"). In design, the model still limits seeing, so both must improve.

Since the model will not see perfectly soon, the next layer out has to make up for it.

### The harness has to close the loop

That next layer is the **harness**, everything that turns the model into one working agent. In coding it has six parts:

| Part | In coding |
|---|---|
| Core action | model tokens → code (write, edit files) |
| Environment | working folder, sandbox, permissions |
| Tools | read files, search, run commands |
| Loop | write, run, read the error, write again |
| Context | instructions, project conventions, skills, memory |
| Hooks | rules enforced by code around each step |

The two weak foundations from the start of this post, the core action and the check loop, are both in this table. **So for design, the harness is the layer to build first, and the one with the most missing.** Four of its parts would need to change most:

- **Core action:** what should the agent write so that no translation is needed? The sensible direction is a text format that models write well, that can be diffed, and that shares design tokens and components with the code. Onlook goes furthest, because it writes straight into the real repo. Pencil and OP Studio still keep a design file, but as JSON that is easy to write and compare. This direction suits teams that can review the running screen. Large teams that review in a design tool still need camp B and its translation.
- **Loop:** "run" means rendering an image and showing it back to the agent. An "error" must be defined as something a machine can check: a difference from a reference image, if there is one (compared by code), a value outside the design tokens, a missing state, low contrast, a layout that breaks at some screen size.
- **Context:** the design's DNA lives as `DESIGN.md` or a design-token file in the repo, not in the chat.
- **Hooks:** block the hand-off while hard-coded values remain or a screenshot is missing, instead of telling the agent "remember to use the design system". The Toward an Agent Fleet contest showed why: a message that only asked the agent to act ("take the screenshot now") was sometimes ignored, and the fix was to do that step in code.

This diagram puts those parts into one loop. Each check that fails sends the work back to the agent before a person ever sees it:

```mermaid
flowchart TB
    W["Agent writes the design as text,<br/>with shared design tokens and components"] --> R["Render to an image"]
    R --> C{"Machine checks:<br/>pixel diff, off-token values,<br/>missing states, contrast, breakpoints"}
    C -->|"fail"| W
    C -->|"pass"| G{"Hook: screenshot attached<br/>and no hard-coded values?"}
    G -->|"no"| W
    G -->|"yes"| P["A person reviews<br/>intent and taste"]
```

The first box leaves one question open: **which kind of text should the agent write?** Research on SVG, a text format for vector graphics, gives a hint, because there the model writes the drawing itself:

- SVGenius (2025) and VectorGym (2026) measure understanding, editing, and generating SVG. UniSVG (2025) covers understanding and generating it. VGBench (2024) covers both too, for SVG and for higher-level formats such as TikZ.
- VGBench found that language models do well at both understanding and generating vector graphics, but worse with low-level formats like SVG. SVGenius tested 22 models and found that every model's score drops steadily as images get more complex.
- LLM4SVG (CVPR 2025) fine-tunes a language model just for SVG. On the paper's own benchmark, it beats general-purpose models, and beats optimization-based methods on three of four image-quality measures, while being much faster (12–25 seconds against 5–50 minutes). On the paper's rating scale, human raters scored its image quality 0.92, against 0.95 for SVGs drawn by designers.

LLM4SVG had to be trained just for this job. For a general model, the VGBench result suggests writing at a high level (components, layout) rather than raw coordinates. That fits the shared components in the first box.

Once one agent writes the right kind of text inside a loop like this, it is natural to want many of them. That is the next layer, and for design it can wait.

### Automation can wait

Automation, as defined above, runs many harnesses. In coding it has eight parts:

| Part | In coding |
|---|---|
| Unit of work | each task is a record with an ID, a status, and dependencies |
| Dispatch | split work among agents, cap how many run at once |
| Isolation | each agent gets its own space (a worktree, which is a separate checkout of the repo; ports; data) |
| Saved state | work lives outside the session; if a session dies, the next one continues |
| Check and merge | a check gate before accepting results, a merge queue |
| Watching | detect stuck or dead agents, nudge or restart them |
| Escalation | work an agent cannot unblock goes to a person |
| Observation | logs, telemetry, dashboards, who did what |

Tools such as Gas Town already run many tasks at once, with no person watching each session. **But this layer only makes more, not more right. For design, it is the last step, and it may not be needed yet:**

- Inferring from Little's Law (see the goals table), the bottleneck in design is the person who reviews, once drafts arrive faster than anyone can check them. More agents only add to that person's pile.
- Without a measure, many agents with the same model tend to produce many similar versions that are wrong in the same way, as the fleet post's backup agent showed.
- The only parts worth taking early from this layer are a few cheap ones: work that lives outside the session, and reviews from different points of view instead of repeating the same task.

Even with every layer in place, some work does not move to the machine.

### Taste and intent stay human

Three kinds of work remain with people:

- **Intent:** what users really need, and whether the brief says that.
- **Taste and difference:** as the model section showed, AI pulls results toward the average of its training data.
- **Trade-offs** decided with product and engineering.

A good harness does not replace a person in this work. **It only makes sure that person receives fewer small chores.** Put together, the three layers and the person could look like the demo below.

## A draft architecture for a demo

> **Draft, a suggestion only.** This architecture has not been built or tested. It shows one way the three layers could fit together in a design demo. Every part, and every choice of tool, is open to change.

**Following this post's order, the worker and its check loop matter most. The automation layer can come last, and a demo could start with one worker and no queue at all.** This demo tests the check loop, not the core action, so it still uses a design file. The check gate still has to be there. With one worker, it can run as the hook from the harness section. The layers above are abstract, so this table maps each one onto a suggested part and adds the canvas they work on. It lists each layer's job, a part a demo could use, and what could replace it:

| Layer | Job | Suggested part | Could be replaced by |
|---|---|---|---|
| **Automation layer** | Task queue, dispatch, a check gate (a step that accepts or rejects a result before it moves on), handing passed work and stuck work to a person | A small custom TUI (a text-based app in the terminal) | [Gas Town](https://github.com/gastownhall/gastown) |
| **Worker** (one agent in its harness) | Takes one task and does it over MCP | Claude Code | Codex (OpenAI's coding agent) |
| **Model** | Produces the tokens inside the worker | Claude | GPT |
| **Runtime** (the design canvas) | Where the design file lives | [Penpot](https://penpot.app/penpot-mcp-server), because it is open, self-hosted and already tried in the earlier run, not because its core action is settled | [Figma](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/), [pen.dev](https://www.pencil.dev/) |

Each part can be swapped; the flow between them is what matters. This diagram shows how one task would move between the parts in the full version. A first demo needs only the worker, the check gate, the design canvas and a person to review:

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

The worker sends back a screenshot with every result, so the check gate can run the machine checks from the harness diagram on the design file and the image, not on the agent's word. Work that passes still goes to a person, who reviews intent and taste. Work the gate cannot settle goes to that person too. The demo stops at the design file, so the step from there to product code is still open. You do not need any of this to begin. The first step is much smaller, and it works on code you already have.

## A first step this week

The harness is the layer to build first, and its cheapest part is context plus one hook. So pick one screen your team already ships. Write its design DNA into a `DESIGN.md` in the repo, using the sections from camp D. Then add one machine check before hand-off: a script that fails if the screen's code uses a color or spacing value that is not in your design tokens.

That check is small enough to write in an afternoon. It turns part of goal 2, consistency with the design system, from advice in a prompt into a rule enforced by code. **Start with the check, not with more agents.**

## What I have not tested yet

Some parts of this post are inference from principles, not results from real design work: the comparison with coding, the section on where pixel perfection comes from, and every line marked as an inference. I think they hold. But they have not been tested on a designer's daily work, and before taking this argument to designers, it needs examples from that work. Would a designer agree that the translation step is where most of their pixels go missing?

## References

**Earlier posts on this blog**

- [Agent-Driven Design](https://locchh.github.io/chlog/blog/agent_driven_design/). The measured run from Open Design to Penpot MCP used in this post, and the "two Claudes disagree" gap.
- [Toward an Agent Fleet](https://locchh.github.io/chlog/blog/toward_an_agent_fleet/). A contest of coding-agent teams: full marks on code checks, most lost points from the setup around the agents, and a second same-model agent that never fixed a wrong answer in the records we could read.
- [Through a Senior's Eyes](https://locchh.github.io/chlog/blog/through_a_seniors_eyes/). Uses Little's Law to show that faster output with the same review speed makes the queue longer.
- [When Code Is Cheap](https://locchh.github.io/chlog/blog/when_code_is_cheap/). Quotes "Building got cheap. Owning didn't."; question 4 says to spend people on what is hard to reverse, and question 10 says "done" is decided by whoever receives the output.
- [From Request to Running System](https://locchh.github.io/chlog/blog/from_request_to_running_system/). Presents every design choice with its reversal cost.

**Design tools**

- [Claude Design](https://claude.com/product/design). Anthropic's product page for its design tool that keeps a project's design system.
- [Google Stitch](https://stitch.google.com/). Google's tool for generating interface designs from a prompt.
- [v0](https://v0.app/) and [Lovable](https://lovable.dev/). Tools that generate and edit app code directly from a prompt.
- [What is DESIGN.md (getdesign.md)](https://getdesign.md/what-is-design-md). Explains the `DESIGN.md` format and collects examples.
- [VoltAgent/awesome-claude-design](https://github.com/VoltAgent/awesome-claude-design). A collection of `DESIGN.md` files and design-agent resources; credits Google Stitch with the idea.
- [nexu-io/open-design](https://github.com/nexu-io/open-design). Open Design's repo: an open-source workspace where a coding agent turns a brief into designs, with about 150 bundled design systems.
- [OpenCoworkAI/open-codesign](https://github.com/OpenCoworkAI/open-codesign). Open CoDesign's repo: the same idea as Open Design, with many model providers.
- [Open CoDesign on AlternativeTo](https://alternativeto.net/software/open-codesign/about/). A listing that describes Open CoDesign and its alternatives.
- [Figma Make](https://www.figma.com/make/). Figma's page for its prompt-to-code prototype builder.
- [Figma MCP server: tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/). The official list of Figma MCP tools, including the write tools.
- [Figma: 4 ways we're using our MCP server](https://www.figma.com/blog/4-ways-were-using-our-mcp-server-at-figma/). Figma's own examples of using its MCP server.
- [Mobbin: best design MCPs](https://mobbin.com/compare/best-design-mcps). A comparison of design MCP servers.
- [Penpot MCP server](https://penpot.app/penpot-mcp-server). Penpot's page for its MCP server.
- [Penpot MCP help](https://help.penpot.app/mcp/). Penpot's setup guide for the MCP server and its tools.
- [Smashing Magazine: Penpot experimenting with MCP servers](https://smashingmagazine.com/2026/01/penpot-experimenting-mcp-servers-ai-powered-design-workflows/). How Penpot's MCP work fits AI-powered design workflows.
- [Penpot MCP: when your design tool talks to your AI agent](https://www.buildmvpfast.com/blog/penpot-mcp-ai-agent-design-system-open-source-figma-2026). The analysis that models know Penpot's Plugin API less well than Figma's.
- [pen.dev (formerly Pencil)](https://www.pencil.dev/). Pencil's home page: a design canvas inside the IDE with `.pen` files in the repo.
- [pen.dev docs: AI integration](https://docs.pencil.dev/getting-started/ai-integration). How Pencil's local MCP server lets coding agents read and write designs.
- [Thoughtworks Radar: Pencil](https://www.thoughtworks.com/radar/tools/pencil). The Radar entry that places Pencil in the Assess ring.
- [Claude Code + Pencil MCP (Classmethod)](https://dev.classmethod.jp/en/articles/claude-code-pencil-mcp-web-design/). A hands-on walkthrough of web design with Claude Code and Pencil's MCP server.
- [open-pencil/open-pencil](https://github.com/open-pencil/open-pencil). OpenPencil's repo: reads and writes `.fig`, has an MCP server, a CLI, and a `lint` command.
- [ZSeven-W/op-studio (formerly OpenPencil)](https://github.com/ZSeven-W/op-studio). OP Studio's repo, a different project that uses `.op` files.
- [onlook-dev/onlook](https://github.com/onlook-dev/onlook). Onlook's repo: design on your real codebase, so the design is the product.
- [Fast Company: Google doubles down on vibe design](https://www.fastcompany.com/91512139/google-doubles-down-on-vibe-design). News on Google Stitch and its direction.
- [Claude Design vs Stitch vs v0 vs Lovable vs Figma Make](https://mcp.directory/blog/claude-design-vs-stitch-vs-v0-vs-lovable-vs-figma-make-2026). A comparison of the draft-from-brief and straight-to-code tools.
- [Google Stitch review (designproject.io)](https://designproject.io/blog/google-stitch-review/). The review that finds Stitch output mostly view-only.
- [Claude Design vs Figma Make vs Google Stitch](https://wetheflywheel.com/en/comparisons/claude-design-vs-figma-make-vs-google-stitch/). Another comparison of the three closed draft tools.

**Agents and models**

- [Anthropic: improving frontend design through skills](https://claude.com/resources/articles/improving-frontend-design-through-skills). Unsteered models fall back to an average look (Inter font, purple gradient on white); skills bring style in from outside.
- [Gas Town](https://github.com/gastownhall/gastown). An open-source system that runs many coding agents at once, with watchers and a merge queue.

**Other fields**

- [Anthropic: Claude for Creative Work (28 April 2026)](https://www.anthropic.com/news/claude-for-creative-work). The launch of the Blender and Autodesk Fusion connectors for Claude.
- [The community Blender MCP](https://github.com/ahujasid/blender-mcp). The open-source MCP server that lets an agent drive Blender.
- [From Blender-MCP to 3D-Agent (DEV Community)](https://dev.to/glglgl/from-blender-mcp-to-3d-agent-the-evolution-of-ai-powered-blender-modeling-1m7d). The developer's own account of 3D-Agent, including its speed claims.
- [A Planner–Actor–Critic Framework for Agent Augmented 3D Modeling (arXiv)](https://arxiv.org/abs/2601.05016). A critic agent and a human supervisor beat one-shot prompting through Blender MCP.
- [Claude comes to CAD: Autodesk Fusion (All3DP)](https://all3dp.com/4/claude-comes-to-cad-anthropics-ai-can-now-help-build-3d-models-in-autodesk-fusion/). What the Fusion connector lets Claude do.
- [Zoo introduces Zookeeper agent for CAD design (Digital Engineering 24/7)](https://www.digitalengineering247.com/article/zoo-introduces-zookeeper-agent-for-cad-design/products). The launch of Zoo's CAD agent.
- [CADDesigner (arXiv)](https://arxiv.org/abs/2508.01031). A CAD agent that looks at images of its model to fix it.
- [Fabbaloo: text-to-CAD is getting more real, but it's not there yet](https://www.fabbaloo.com/?p=238331). Text-to-CAD can follow some machining instructions but does not yet act like an experienced engineer.
- [AutoCAD MCP servers (Tresca)](https://tresca.app/tools/autocad). A list of community MCP servers for AutoCAD.
- [Does AutoCAD have an MCP? (Solidboris)](https://solidboris.com/our-blog/tpost/does-autocad-have-an-mcp). The limits of AutoCAD 2027's official preview MCP server.
- [KiCad MCP: design a PCB with Claude Code in KiCad 10 (JLCPCB)](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code). The buck-converter trial where ERC only warned about a wiring mistake.
- [mixelpixx/KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server). A community MCP server for KiCad.
- [oaslananka/kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro). KiCad MCP Pro, which calls itself a first-pass design and review assistant, not an automated sign-off authority.
- [Microsoft: Copilot's agentic capabilities in Word, Excel, and PowerPoint (22 April 2026)](https://microsoft.com/en-us/microsoft-365/blog/2026/04/22/copilots-agentic-capabilities-in-word-excel-and-powerpoint-are-generally-available/). Agent Mode becomes generally available.
- [Microsoft: Vibe working, Agent Mode and Office Agent (29 September 2025)](https://microsoft.com/en-us/microsoft-365/blog/2025/09/29/vibe-working-introducing-agent-mode-and-office-agent-in-microsoft-365-copilot). The launch of Agent Mode in Excel and Word.
- [Excel's AI: 20% of the time, it works every time (Spacebar)](https://www.spacebar.news/excel-ai-twenty-percent-of-the-time-it-works-every-time). Reports Microsoft's own SpreadsheetBench scores: 57.2% for Agent Mode, 71.3% for people.
- [SpreadsheetBench 2 (arXiv)](https://arxiv.org/abs/2606.29955). 321 multi-sheet workflows; the best model scores 34.89%, and 12% on debugging.

**Research on vision and interface generation**

- [Vision language models are blind (arXiv)](https://arxiv.org/abs/2407.06581). Models fail simple geometry tasks when shapes overlap or sit close together.
- [FineSightBench: The Last Visible Pixel (arXiv)](https://arxiv.org/abs/2606.07861). Seeing levels off around 12 pixels; reasoning about small targets stays weak.
- [Design2Code (arXiv)](https://arxiv.org/abs/2403.03163). 484 real web pages; models are weakest at recalling elements and layout.
- [DesignBench (arXiv)](https://arxiv.org/abs/2506.06251). Generate, edit, and repair across four front-end stacks; models find visual issues only about 27% of the time.
- [Figma2Code (arXiv)](https://arxiv.org/abs/2604.13648). Models match the image but write hard-coded, non-responsive code.
- [ReLook (ACL Anthology)](https://aclanthology.org/2026.acl-long.1167/). A generate, diagnose, fix loop with a vision scorer during training.
- [Vision-Guided Iterative Refinement for Frontend Code Generation (arXiv)](https://arxiv.org/abs/2604.05839). A vision critic improves quality by up to 17.8% over three rounds, at extra compute.
- [Coding with Eyes (arXiv)](https://arxiv.org/abs/2604.19750). Visual feedback in the debug loop raises desktop-app success from 21.68% to 28.29%.
- [GameUIAgent (arXiv)](https://arxiv.org/abs/2603.14724). Editable Figma designs for game interfaces through JSON, with a separate vision critic and a ceiling on gains.
- [VectorGym (arXiv)](https://arxiv.org/abs/2603.29852). A benchmark for understanding, editing, and generating SVG.
- [SVGenius (arXiv)](https://arxiv.org/abs/2506.03139). 22 models; every score drops as images get more complex.
- [UniSVG (arXiv)](https://arxiv.org/abs/2508.07766). A dataset and benchmark for SVG understanding and generation.
- [VGBench (arXiv)](https://arxiv.org/abs/2407.10972). Language models handle vector graphics well, but worse in low-level SVG.
- [LLM4SVG (arXiv)](https://arxiv.org/abs/2412.11102). A model fine-tuned for SVG that is fast and rated close to designer-drawn SVGs.
