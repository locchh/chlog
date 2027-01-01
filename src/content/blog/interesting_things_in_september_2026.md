---
title: "Interesting Things in September 2026"
description: "A new kind of model that picks an answer instead of writing one, plus tools for improving agents, memory and search, sandboxes, agent teams and specs."
pubDate: "2026-10-18"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "decision-models", "system-one", "harness", "memory", "retrieval", "knowledge-hub", "sandbox", "tooling", "2026"]
draft: false
---

The biggest news this month is a new kind of model that doesn't write text. You give it a situation and a list of choices, and it picks one. Several teams released one at about the same time, so [decision models](#decision-models) come first.

The other projects are separate, so skip to the ones you need. They cover [improving an agent](#improving-an-agents-harness), [memory and search](#memory-and-search), [models without tokens](#models-without-tokens), [computers and models for agents](#computers-and-models-for-agents), [agent teams](#agent-teams), [looking inside software](#looking-inside-software) and [specs](#specs-before-code). For most tools, I say who needs it and how to start. The research papers have nothing to install, so I only explain the idea. I updated this post in December 2026.

## Decision models

A **decision model** answers three kinds of question. Is this true? Which option fits? How much, on a scale? It gives a probability with each answer, and your code can use the answer directly. Many teams call this **System One**, after the fast and automatic side of human thinking. A chat model would be the slow side.

You need one when your program has to make the same small choice many times, such as “Which team should get this message?” A chat model can do that, but it's slower, and your code has to pull the answer out of a sentence. A few fixed rules are fast, but they miss messages worded in a new way.

This is how it could work for a customer's message. The percentages are made up.

```mermaid
flowchart TD
    A["A customer's message"] --> B["Decision model"]
    B --> C["Billing 91%, bug 6%,<br/>other 3%"]
    C --> D{"Your code: is that<br/>sure enough?"}
    D -->|"Yes"| E["Send it to billing"]
    D -->|"No"| F["Ask a bigger model<br/>or a person"]
```

| Model | What's different | How to start | Watch out for |
| --- | --- | --- | --- |
| **[Jev](https://docs.typesafe.ai/introduction)** from TypeSafe | An online service, so there's no model to run yourself. It also reads images | Get a key from TypeSafe and follow its [introduction](https://docs.typesafe.ai/introduction) | You write the code that combines the answers |
| **[CLM](https://github.com/Contrastive-LM/CLM)** | The code and the model are open. It can reuse work when the same situation or choice comes back | Run its server on your own graphics card | It cuts off long texts unless you raise the limit |
| **[Laya](https://github.com/NandhaKishorM/laya)** | Runs on your own computer, in more than 100 languages | Install the Python package | It has an English version and a multilingual one. The English one can be very sure and still wrong in other languages, so use its `Router`, which chooses for you. It can also say that it shouldn't decide |
| **[Strands Decider](https://github.com/strands-agents/strands-decider)** | A small open model, made for decisions inside agents | Install the command-line tool and ask one question | When it's less than 90% sure, its guide says to check or ask a person |
| **[OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)** | An online service that also reads images. You pay only for the input | Read the guide | It was a public beta in October. Test it on your own examples |

### Question design in TypeSafe's skill

TypeSafe's [skill file](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md) is a guide to asking a decision model good questions. The advice I'd remember is to ask less at once. “Should this ticket be escalated?” hides several choices inside one answer. Ask “Does the customer sound frustrated?” and “Which product is this about?” instead. Then write the rule yourself in code, where you can see it and test it.

Jev always picks one of your options, even when none of them fits. So ask a separate yes-or-no question about whether anything fits.

Most of this also fits the other models, so reading it is already useful. To let your coding agent follow it as a **skill**, a file of instructions, run `npx skills add typesafe-ai/skills --skill typesafe-ai`.

### Tool checks with Strands Decider

[Strands Decider](https://github.com/strands-agents/strands-decider) is an open decision model for agents. The [Strands team](https://strandsagents.com/blog/introducing-strands-decider/) shows how to use it as a check before an agent uses a tool. Agents guess, and a line in the prompt can only ask them to be careful. This check can stop a guess before it does anything. For example, you ask about the weather, and the agent picks a city that you never named. Decider notices, and the agent asks you for the city.

It also asks a second question. Is it too early to use this tool?

Run `pip install strands-decider`, then follow the [weather example](https://github.com/strands-agents/strands-decider/blob/main/examples/strands/README.md). The example also needs an AWS account, because its agent uses a model there. I'd put Decider in front of one risky tool first, such as sending an email. That's [the watcher I keep writing about](/chlog/blog/the_seat_needs_a_watcher/), and it's small enough to run on your own computer.

### Faster memory with Jev-Mem

[Jev-Mem](https://arxiv.org/pdf/2609.23986) is a research project on memory for AI agents. Many memory systems ask a large model how to file and find every note, and that's slow. Jev-Mem gives those small choices to a decision model. It calls a large model only for hard questions and for writing the answer.

On one benchmark, it answered better than the systems it was compared with, and it built its memory several times faster. The authors ran that test themselves. If your own agent uses a large model just to sort and search its notes, this idea could make it cheaper.

## Improving an agent's harness

A **harness** is the code and the instructions around a model. It decides which tools the model has, when it's called and what it sees.

### Harness learning on new tasks

A paper on [harness learning](https://arxiv.org/pdf/2609.35738) trains one model to improve another agent's harness. It looks at how a run went, changes the harness and tries again. The agent's own model stays the same. Training made these changes better, and that carried over to tasks the first model hadn't seen. The authors tested it only on reasoning and on questions that need several facts.

If your agent keeps failing at one kind of task, I'd change its instructions and tools before paying for a bigger model. I make a similar point about [moving old code](/chlog/blog/migration_is_a_harness/).

### Small lessons in prime-agent

[prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) is an open-source agent for coding and research that I also covered [in August](/chlog/blog/interesting_things_august_2026/). Here I look only at its `/refine` command.

Type `/refine` after a job that went badly. It makes small changes to what the agent has saved, such as its extra instructions and memories. Each change needs evidence from the run, and you can undo it. The usual way is to edit the instructions by hand, or to forget and see the same mistake again.

On Mac or Linux, install prime-agent with `curl -fsSL https://app.primeintellect.ai/prime-agent/install.sh | sh`. It runs code with your permissions, so I'd give it a separate environment.

### Learned rules in ECC

[ECC](https://github.com/affaan-m/ecc) is a large collection of instructions, rules and small programs for coding agents, mainly Claude Code. One part helps with corrections you make again and again, such as which test command to use. Type `/learn`, and it saves a pattern from the current session.

It can also do this by itself. Its [continuous learning](https://github.com/affaan-m/ECC/blob/main/skills/continuous-learning-v2/SKILL.md) watches your sessions and writes down small rules, each with a score for how sure it is. Related rules can become a **skill**, a file of instructions. This is off by default. If you turn it on, read the rules from time to time. A rule with a high score is used without asking you, and [a stale rule is worse than no rule](/chlog/blog/start_at_the_cheap_end/).

To install it, run `npx ecc-universal@2.2.3 setup`, or copy the newest version of that command from its page. Use only its official sources, because the project warns that other copies may contain malware.

## <span id="3-finding-things--memory-documents-code">Memory and search</span>

### Graph memory in Selective Forgetting

The [Selective Forgetting](https://arxiv.org/pdf/2608.28978) paper tests a popular idea. Does an agent remember better if you turn its conversations into a graph of people, things and links? In this test, the graph did worse than a plain search over the text. It was weakest on questions about what the assistant had said earlier, probably because the exact words were lost. Sometimes the raw text is the knowledge, and [memory is not intelligence](/chlog/blog/memory_is_not_intelligence/).

The paper also tests forgetting, and that worked better. The authors removed about a tenth of the items in the graph, mostly old and rarely used ones, and the answers stayed almost as good. They used one small model and one benchmark, so other graphs may do better.

### Long documents in PageIndex

[PageIndex](https://github.com/VectifyAI/PageIndex) finds answers in long documents, such as reports, contracts and manuals. Many tools cut a document into small pieces and look for pieces similar to your question. But a similar piece may not hold the answer. PageIndex builds a tree, like a table of contents, and a model works its way down to the right section.

```mermaid
flowchart TD
    Q["When can we cancel?"] --> R["Contract"]
    R --> A["1. Payment"]
    R ==>|"Go here"| B["2. Duration"]
    B --> C["2.1 Start"]
    B ==>|"Go here"| D["2.2 Ending it early"]
    D ==> E["The answer"]
```

So you can see which part of the document the answer came from. Run `pip install -U pageindex`, add a key for a model, give it a long PDF and ask a question. On your own computer, it reads only PDFs with real text. Scanned pages need its online service.

A model has to think during each search, so a search can cost more than a simple lookup. I'd use it for a few long documents, not for thousands of short ones.

### Fast code search with tgrep

[tgrep](https://github.com/microsoft/tgrep), from Microsoft, is a text search for large codebases. A normal search reads all the files each time. tgrep builds an index first, so each search opens only the files that could match. Coding agents search much more often than people do, so on a very big project this saves a lot of waiting. GitHub Copilot CLI already uses it.

After `brew install tgrep`, run `tgrep index .` in your project, then search with `tgrep -- "fn main" .` The index doesn't see later changes, so run the first command again after you edit. Or keep `tgrep serve .` open in a second terminal, and it updates the index for you.

On a small project, your usual search is already fast enough.

### Reference material in XERJ

[XERJ](https://github.com/xerj-org/xerj) is a search engine for AI agents that runs on your own computer. It searches code, documents, logs and tables, by keyword or by meaning, and gives the agent short passages instead of whole files.

It's most useful with a library that your agent doesn't know well. Without help, the agent guesses or opens many files. In the project's [own study](https://xerj.org/case-studies/reference-coding), agents with XERJ solved the same tasks as agents with a plain text search, at about half the cost. It doesn't help with a popular library that the model already knows.

The [project page](https://github.com/xerj-org/xerj) has a prompt that lets your agent set everything up. By hand, install it, connect it to Claude Code or Cursor with `xerj init`, then run `xerj autoindex` on the library's folder.

XERJ also has a [Corpus Hub](https://hub.xerj.org/), a library of material prepared for agents, such as database code and security rules. That's close to [the hub of knowledge](/chlog/blog/how_to_build_knowledgebase/#a-hub-of-knowledge) I described in July.

## Models without tokens

### Raw bytes in Breaking the Token Ceiling

Most language models read text as **tokens**, which are words or pieces of words. The paper [Breaking the Token Ceiling](https://arxiv.org/pdf/2609.12303) compares them with small models that read raw bytes, the computer's basic units of text. The byte models started out worse, but they kept improving and passed the token models in longer training.

There's nothing to install here. It's worth reading if you wonder [what comes after the transformer](/chlog/blog/what_comes_after_transformer/). Maybe the next change isn't a new design. Maybe it's the end of the tokenizer. The models were small, though, and the biggest gains in the paper are predictions, not measurements.

## Computers and models for agents

### Sleeping sandboxes in Sandstorm

[Sandstorm](https://github.com/deeplethe/sandstorm), called forkd until recently, runs **sandboxes**, closed-off virtual computers where agents can work safely. Agents spend much of their time waiting, and a waiting sandbox still takes up memory. Sandstorm first pauses an unused one, and later saves it to the disk, which frees the memory. The project says that a saved one is back in about 0.2 seconds, so one computer can hold thousands.

You need a Linux computer. Download the code and follow the quick start, which opens a page where you create sandboxes.

In September, as forkd, it did something else. It copied a running sandbox in a fraction of a second. So an agent could stop in the middle of a job and try two solutions for real.

I wrote that [you can't fork yourself](/chlog/blog/you_cant_fork_yourself/), but an agent can. To copy sandboxes like that, use [the last forkd release](https://github.com/deeplethe/sandstorm/tree/v0.5.3).

### Desktop control in Cua

[Cua](https://github.com/trycua/cua) lets an agent use desktop apps and browsers on macOS, Windows and Linux. That's for the many programs with no command line, where a person normally has to do the clicking. Cua can often work in the background without moving your mouse, so you can keep using the computer. It can also give the agent its own virtual computer.

Its first example is a good way to see it. The agent opens the calculator and checks the result. To install Cua on a Mac, run `/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"`. The project page has the commands for Windows and Linux.

Some of Cua's older packages are no longer maintained. Its README lists them, so check there before you install one.

### Local model choice with llmfit

[llmfit](https://github.com/AlexsJones/llmfit) checks your computer and tells you which open AI models will run well on it. There are hundreds of models in different sizes, and it's annoying to download 20 GB and then find out that it's too slow.

Install it with `curl -fsSL https://llmfit.axjns.dev/install.sh | sh` and type `llmfit`. It looks at your processor, memory and graphics card, estimates how fast each model will be and ranks them for you. A normal list of models only gives you the sizes, and you have to work out the rest.

I'd run it before paying for a model. That's [starting at the cheap end](/chlog/blog/start_at_the_cheap_end/). The speeds are only estimates until you run its benchmark.

### Model comparison with LLM Stats

[LLM Stats](https://llm-stats.com/) is a website that compares AI models. Put two of them side by side, and you see their test scores, price, speed and how much text they can read at once. Each company usually shows the tests where it does well, so it helps to see many companies in one place. The site also ranks more than 300 models by a score of its own. Price and speed aren't part of that score, so compare them separately.

Use it only to make a short list. A high score on a public test doesn't show how a model will do on your work, so try the best two or three on a real task.

## Agent teams

### Long projects in OpenRig

[OpenRig](https://github.com/mvschwarz/openrig) runs a team of coding agents, such as Claude Code and Codex, on your own computer. When you open several agents yourself, you become the messenger. You copy results between terminals and remember who was doing what. In OpenRig, one agent leads the team. It passes the work around and brings you the results and the questions that only you can answer.

The team stays from one day to the next, so the agent that already knows a part of the project can work on it again.

You can start with two agents. Claude Code builds and leads, and Codex reviews. Run `npm install -g @openrig/cli`, then `rig setup`, and `rig up starter` in your project. The agents use your own accounts, so each extra agent adds to the cost.

## Looking inside software

### Rebuilding a feature with REA

[REA](https://github.com/morluto/rea), short for Reverse Engineer Anything, lets a coding agent take finished software apart, find out how one feature works and build its own version. With a compiled app, you don't get the original source code back. The agent writes new code that should behave the same, so test it against the original.

For example, [a dinosaur game](https://rea.tools/examples/dino-lab/) slowly gets faster. REA showed the rule behind it. The speed goes up a tiny bit each time the game updates, until it reaches a limit. REA's team then built a small version with a speed slider.

Many similar tools connect your agent to one program, such as Ghidra, which reads compiled code. REA covers many kinds of software. It also says where each finding came from and what it couldn't check.

| To look inside | The agent can see | You also need |
| --- | --- | --- |
| A website | Scripts and network requests | A browser like Chrome |
| A JavaScript desktop app | Its modules and how they connect | Nothing extra |
| A compiled app | Its functions, as readable code | Ghidra, Hopper or IDA |
| An Android app | Its classes and methods | JADX and Java |

Run `npx rea-agents setup` in a folder outside the project you want to examine, then restart your agent. Use REA only on software you own or are allowed to examine.

## Specs before code

A **spec** says what to build before an agent writes any code. You need one when a feature is too big for one prompt. Without it, the agent fills the gaps with guesses, and you notice only after the code is written. These two tools do that job in different ways, so I compare them.

### Changes in OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec/) works one change at a time. You don't have to describe the whole old system first, because the project's main spec grows with each change.

Run `curl -fsSL https://openspec.dev/cli/install.sh | sh`, then `openspec init` in your project. In your coding agent, `/openspec-explore` reads your code and discusses the problem with you. When you know what you want, `/openspec-propose` writes a proposal, the requirements, a design and a task list. `/openspec-apply-change` then writes the code. At the end, `/openspec-archive-change` adds the new requirements to the main spec, so that part of the spec stays up to date.

### Phases in Spec Kit

[Spec Kit](https://github.com/github/spec-kit), from GitHub, takes each feature through fixed steps, from the spec to the code. The last step compares the code with the spec, and you repeat it until they match. So everybody on a team follows the same process. There are also processes for fixing bugs and for deciding whether an idea is worth building.

You need uv, a tool for installing Python programs. Run `uv tool install specify-cli`, then `specify init my-project --integration copilot`, or choose another agent. The first thing to write is a **constitution**, a short list of rules for the whole project. `/speckit-constitution` helps you do that.

### OpenSpec or Spec Kit

|                 | OpenSpec                             | Spec Kit                                |
| --------------- | ------------------------------------ | --------------------------------------- |
| Unit of work    | A **change**, added to the main spec | A **feature**, carried through steps    |
| Starting point  | Explore the existing code            | Write the project rules first           |
| Best for        | Code you already have                | New projects and a shared team process  |
| Also handles    | Specs shared by several projects     | Bug fixes and checking new ideas        |
| Needs           | Nothing extra                        | Python and uv                           |
| License         | MIT                                  | MIT                                     |

**My pick:** I'd use **OpenSpec** for a codebase I already have, because real work arrives one change at a time. I'd use **Spec Kit** when a whole team has to follow the same steps.

## The fast brain and the slow brain

I keep saying the model is the rented part and the system around it is the job. This month added one more rule for me. **Not every part of the system should be the big model.**

Most of what an agent does all day is small decisions. Which tool? Is this safe? Is it done? A small, fast model can say *yes*, *no* or *this one*, and how sure it is. When it isn't sure, the system should ask the slow one.

One question stays open for me. If the fast model decides which calls reach the slow one, who's really running the agent?
