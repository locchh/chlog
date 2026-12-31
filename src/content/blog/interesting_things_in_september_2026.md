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

The other projects are separate, so skip to the ones you need. They cover [improving an agent](#improving-an-agents-harness), [memory and search](#memory-and-search), [models without tokens](#models-without-tokens), [computers and models for agents](#computers-and-models-for-agents), [agent teams](#agent-teams), [looking inside software](#looking-inside-software) and [specs](#specs-before-code). I updated this post in December 2026, and it says where a project has changed.

## Decision models

A **decision model** answers three kinds of question. Is this true? Which option fits? How much, on a scale? It gives a probability with each answer, and your code can use the answer directly. Many teams call this **System One**, after the fast and automatic side of human thinking. A chat model would be the slow side.

| Model | What's different | How to start | Watch out for |
| --- | --- | --- | --- |
| **[Jev](https://docs.typesafe.ai/introduction)** from TypeSafe | An online service. TypeSafe calls it the first public System One model | Read its [agent skill](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md) | You write the code that combines the answers |
| **[CLM](https://github.com/Contrastive-LM/CLM)** | The code and the model are open. It can reuse work when the same situation or choice comes back | Run its server on your own graphics card | It cuts off long texts unless you raise the limit |
| **[Laya](https://github.com/NandhaKishorM/laya)** | Runs on your own computer, in more than 100 languages | Install the Python package | The English version can be very sure and still wrong in other languages, so let Laya choose the version |
| **[Strands Decider](https://github.com/strands-agents/strands-decider)** | A small open model, made for decisions inside agents | Install the command-line tool and ask one question | When it's less than 90% sure, its guide says to check or ask a person |
| **[OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)** | An online service that also reads images. You pay only for the input | Read the guide | It was a public beta in October. Test it on your own examples |

### Question design in TypeSafe's skill

TypeSafe's [skill file](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md) is a guide to asking a decision model good questions, and most of it applies to the other models too. The main advice is to ask small questions and let your code make the decision. Instead of “Should this ticket be escalated?”, ask “Does the customer sound frustrated?” and “Which product is this about?”. Then you write the rule yourself, where you can see it and test it.

The model always picks one of your options, even when none of them fits. So ask a separate yes-or-no question about whether anything fits.

### Tool checks with Strands Decider

[The Strands team](https://strandsagents.com/blog/introducing-strands-decider/) shows a good use for a decision model. Before an agent uses a tool, the model checks two things. Did the user really give these details? Is it too early to use this tool? In their [example](https://github.com/strands-agents/strands-decider/blob/main/examples/strands/README.md), an agent that checks the weather asks which city you mean instead of guessing.

That's [the watcher I keep writing about](/chlog/blog/the_seat_needs_a_watcher/), and it's small enough to run on your own computer. I'd put it in front of one risky tool first, such as sending an email.

### Faster memory with Jev-Mem

[Jev-Mem](https://arxiv.org/pdf/2609.23986) is a research project on memory for AI agents. Many memory systems ask a large model how to file and find every note, and that's slow. Jev-Mem gives those small choices to a decision model. It calls a large model only for hard questions and for writing the answer.

On one benchmark, it answered better than the systems it was compared with, and it built its memory several times faster. The authors ran that test themselves. In your own agent, I'd count how many large-model calls only sort or search notes.

## Improving an agent's harness

A **harness** is the code and the instructions around a model. It decides which tools the model has, when it's called and what it sees.

### Harness learning on new tasks

A paper on [harness learning](https://arxiv.org/pdf/2609.35738) trains one model to improve another agent's harness. It looks at how a run went, changes the harness and tries again. The agent's own model stays the same. Training made these changes better, and that carried over to tasks the first model hadn't seen. The authors tested it only on reasoning and on questions that need several facts.

If your agent keeps failing at one kind of task, I'd change its instructions and tools before paying for a bigger model. I make a similar point about [moving old code](/chlog/blog/migration_is_a_harness/).

### Small lessons in prime-agent

[prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) is an open-source agent for coding and research that I also covered [in August](/chlog/blog/interesting_things_august_2026/). Its `/refine` command looks back at a run and makes small changes to the agent's extra instructions, memories and skills. Each change needs evidence from the run, and you can undo it.

I'd run `/refine` after one job that went badly and read what it wants to change. The agent runs code with your permissions, so I'd give it a separate environment.

### Learned rules in ECC

[ECC](https://github.com/affaan-m/ecc) is a large collection of instructions, rules and small programs for coding agents, mainly Claude Code.

The part I'd look at is its [continuous learning](https://github.com/affaan-m/ECC/blob/main/skills/continuous-learning-v2/SKILL.md). It watches your sessions and writes down small rules, such as something you corrected more than once. Each rule has a score for how sure ECC is, and related rules can become a skill.

The learning is off by default. If you turn it on, read the rules from time to time. A rule with a high score is used without asking you, and [a stale rule is worse than no rule](/chlog/blog/start_at_the_cheap_end/). Install ECC only from its official sources, because the project warns that other copies may contain malware.

## <span id="3-finding-things--memory-documents-code">Memory and search</span>

### Graph memory in Selective Forgetting

The [Selective Forgetting](https://arxiv.org/pdf/2608.28978) paper tests a popular idea. Does an agent remember better if you turn its conversations into a graph of people, things and links? In this test, the graph did worse than a plain search over the text. It was weakest on questions about what the assistant had said earlier, probably because the exact words were lost. Sometimes the raw text is the knowledge, and [memory is not intelligence](/chlog/blog/memory_is_not_intelligence/).

The paper also tests forgetting, and that worked better. The authors removed about a tenth of the items in the graph, mostly old and rarely used ones, and the answers stayed almost as good. They used one small model and one benchmark, so other graphs may do better.

### Long documents in PageIndex

[PageIndex](https://github.com/VectifyAI/PageIndex) finds answers in long documents. Many tools cut a document into small pieces and look for pieces similar to your question. But a similar piece may not hold the answer. PageIndex builds a tree, like a table of contents, and a model works its way down to the right section.

I'd try it on a long report or a manual with clear chapters, and check that the page it gives really has the answer. A model has to think during each search, so a search can cost more than a simple lookup.

### Fast code search with tgrep

[tgrep](https://github.com/microsoft/tgrep), from Microsoft, is a text search for large codebases. It builds an index first, so each search opens only the files that could match. GitHub Copilot CLI already uses it. Coding agents search much more often than people do, so slow searches add up.

I'd time the same search with your usual tool and with tgrep on your biggest project. The index can be behind your latest edits, so also search for a line you just wrote.

### Reference material in XERJ

[XERJ](https://github.com/xerj-org/xerj) is a search engine for AI agents that runs on your own computer. It searches code, documents, logs and tables, by keyword or by meaning.

I'm more interested in its [Corpus Hub](https://hub.xerj.org/), a library of reference material prepared for agents, such as database code and security rules. An agent can look up how another project solved a problem before writing its own code. That's close to [the hub of knowledge](/chlog/blog/how_to_build_knowledgebase/#a-hub-of-knowledge) I described in July.

In the project's [own study](https://xerj.org/case-studies/reference-coding), agents that used XERJ solved the same tasks as agents with a plain text search, and wrote less, which makes each run cheaper. This helps most when the material is new to the model. So I'd try it on a library your model doesn't know well.

## Models without tokens

### Raw bytes in Breaking the Token Ceiling

Most language models read text as **tokens**, which are words or pieces of words. The paper [Breaking the Token Ceiling](https://arxiv.org/pdf/2609.12303) compares them with small models that read raw bytes, the computer's basic units of text. The byte models started out worse, but they kept improving and passed the token models in longer training.

There's nothing to install here. It's worth reading if you wonder [what comes after the transformer](/chlog/blog/what_comes_after_transformer/). Maybe the next change isn't a new design. Maybe it's the end of the tokenizer. The models were small, though, and the biggest gains in the paper are predictions, not measurements.

## Computers and models for agents

### Sandbox copies in forkd

forkd, now called Sandstorm, began as a way to copy a running **sandbox**, a closed-off virtual computer for an agent. A copy took a fraction of a second. So an agent could stop in the middle of a job, make two copies and try two solutions for real. I wrote that [you can't fork yourself](/chlog/blog/you_cant_fork_yourself/), but an agent can.

As [Sandstorm](https://github.com/deeplethe/sandstorm), the project has a different goal. It puts unused sandboxes to sleep, so one computer can hold thousands of them. If you want the copying version, use [the last forkd release](https://github.com/deeplethe/sandstorm/tree/v0.5.3).

### Desktop control in Cua

[Cua](https://github.com/trycua/cua) lets an agent use desktop apps and browsers. It works on macOS, Windows and Linux, often without moving your mouse. Cua can also give the agent its own virtual computer, so it doesn't have to work on yours.

I'd begin with the project's own first example, where the agent opens the calculator and checks the result. Some of Cua's older packages are no longer maintained. Its README lists them, so check there before you install one.

### Local model choice with llmfit

[llmfit](https://github.com/AlexsJones/llmfit) checks your computer and tells you which open AI models will run well on it. It looks at the processor, the memory and the graphics card, and estimates the speed of each model.

It's one command, so I'd run it before paying for a model. That's [starting at the cheap end](/chlog/blog/start_at_the_cheap_end/). The speeds are only estimates until you run its benchmark. After that, your real numbers replace them.

### Model comparison with LLM Stats

[LLM Stats](https://llm-stats.com/) is a website that compares AI models by test scores, price, speed and how much text they can read at once. You can put two models side by side.

I'd use it to make a short list. A high score on a public test doesn't show how a model will do on your work. So I'd try the best two or three on a real task before choosing.

## Agent teams

### Long projects in OpenRig

[OpenRig](https://github.com/mvschwarz/openrig) runs a team of coding agents, such as Claude Code and Codex, on your own computer. You tell a lead agent what you want. It gives work to specialists, and it comes back with results and with decisions only you can make. The team keeps its work and its context from one day to the next, so the agent that already knows a part of the project can work on it again.

The project suggests starting with one useful change, and I'd do the same. The agents use your own accounts, so watch the cost while the team grows.

## Looking inside software

### Feature explanations in REA

[REA](https://github.com/morluto/rea), short for Reverse Engineer Anything, helps a coding agent look inside finished software. That can be an app, a game or a website. The agent explains how a feature works, shows the evidence and says what it couldn't check.

I'd point it at a program I wrote myself, because then I can tell whether the explanation is right. Use it only on software you own or are allowed to examine. For some programs you may also need a tool such as Ghidra, which reads compiled code.

## Specs before code

A **spec** says what to build before an agent writes any code. These two tools do that job in different ways, so I compare them.

### Changes in OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec/) works one change at a time. You explore the problem with the agent, and it writes a proposal, the requirements, a design and a task list. After the code is done, the new requirements become part of the project's main spec. So the spec grows with the code. Its [website](https://openspec.dev/) shows the full process.

### Phases in Spec Kit

[Spec Kit](https://github.com/github/spec-kit), from GitHub, has more structure. You first write a **constitution**, a short list of rules for the whole project. Then each feature goes through fixed steps, from the spec and the plan to the code. The last step compares the code with the spec, and you repeat it until they match. Spec Kit also has processes for fixing bugs and for deciding whether an idea is worth building.

### OpenSpec or Spec Kit

|                 | OpenSpec                             | Spec Kit                                |
| --------------- | ------------------------------------ | --------------------------------------- |
| Unit of work    | A **change**, added to the main spec | A **feature**, carried through steps    |
| Starting point  | Explore the existing code            | Write the project rules first           |
| Best for        | Code you already have                | New projects and a shared team process  |
| Also handles    | Specs shared by several projects     | Bug fixes and checking new ideas        |
| Needs           | Node                                 | Python and uv                           |
| License         | MIT                                  | MIT                                     |

**My pick:** I'd use **OpenSpec** for a codebase I already have, because real work arrives one change at a time. I'd use **Spec Kit** when a whole team has to follow the same steps.

## The fast brain and the slow brain

I keep saying the model is the rented part and the system around it is the job. This month added one more rule for me. **Not every part of the system should be the big model.**

Most of what an agent does all day is small decisions. Which tool? Is this safe? Is it done? A small, fast model can say *yes*, *no* or *this one*, and how sure it is. When it isn't sure, the system should ask the slow one.

One question stays open for me. If the fast model decides which calls reach the slow one, who's really running the agent?
