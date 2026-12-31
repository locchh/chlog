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

The other projects are separate, so skip to the ones you need. They cover [improving an agent](#improving-an-agents-harness), [memory and search](#memory-and-search), [models without tokens](#models-without-tokens), [computers and models for agents](#computers-and-models-for-agents), [agent teams](#agent-teams), [looking inside software](#looking-inside-software) and [specs](#specs-before-code). For most tools, I say why you'd need it, how to start and what makes it special. The research papers have nothing to install, so I only explain the idea. I updated this post in December 2026.

## Decision models

A **decision model** answers three kinds of question. Is this true? Which option fits? How much, on a scale? It gives a probability with each answer, and your code can use the answer directly. Many teams call this **System One**, after the fast and automatic side of human thinking. A chat model would be the slow side.

You need one when your program has to make the same small choice many times, such as “Which team should get this message?” A chat model can do that, but it's slower, and your code has to pull the answer out of a sentence. A few fixed rules are fast, but they miss messages worded in a new way.

| Model | What's different | How to start | Watch out for |
| --- | --- | --- | --- |
| **[Jev](https://docs.typesafe.ai/introduction)** from TypeSafe | An online service, so there's no model to run yourself. It also reads images | Get a key from TypeSafe and follow its [introduction](https://docs.typesafe.ai/introduction) | You write the code that combines the answers |
| **[CLM](https://github.com/Contrastive-LM/CLM)** | The code and the model are open. It can reuse work when the same situation or choice comes back | Run its server on your own graphics card | It cuts off long texts unless you raise the limit |
| **[Laya](https://github.com/NandhaKishorM/laya)** | Runs on your own computer, in more than 100 languages | Install the Python package | It has an English version and a multilingual one. The English one can be very sure and still wrong in other languages, so let Laya choose |
| **[Strands Decider](https://github.com/strands-agents/strands-decider)** | A small open model, made for decisions inside agents | Install the command-line tool and ask one question | When it's less than 90% sure, its guide says to check or ask a person |
| **[OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)** | An online service that also reads images. You pay only for the input | Read the guide | It was a public beta in October. Test it on your own examples |

### Question design in TypeSafe's skill

TypeSafe's [skill file](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md) is a guide to asking a decision model good questions.

- **Why you need it:** it's easy to ask too much at once. “Should this ticket be escalated?” hides several choices inside one answer.
- **How to use it:** just read it, because most of the advice also fits the other models. Or run `npx skills add typesafe-ai/skills --skill typesafe-ai` so your coding agent follows it as a **skill**, a file of instructions.
- **What's special:** the model only judges, and your code decides. Ask “Does the customer sound frustrated?” and “Which product is this about?”. Then write the rule yourself, where you can see it and test it.

The model always picks one of your options, even when none of them fits. So ask a separate yes-or-no question about whether anything fits.

### Tool checks with Strands Decider

[Strands Decider](https://github.com/strands-agents/strands-decider) is an open decision model for agents. The [Strands team](https://strandsagents.com/blog/introducing-strands-decider/) shows how to use it as a check before an agent uses a tool.

- **Why you need it:** agents guess. If you ask about the weather and don't name a city, the agent may pick one for you.
- **How to use it:** run `pip install strands-decider`, then follow the [weather example](https://github.com/strands-agents/strands-decider/blob/main/examples/strands/README.md). I'd put it in front of one risky tool first, such as sending an email.
- **What's special:** it checks two things before the tool runs. Did the user really give these details? Is it too early to use this tool? A line in the prompt can only ask the agent to be careful, but this check can stop it.

That's [the watcher I keep writing about](/chlog/blog/the_seat_needs_a_watcher/), and it's small enough to run on your own computer.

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

- **Why you need it:** after a bad run, you usually change the instructions by hand, or you forget and see the same mistake again.
- **How to use it:** on Mac or Linux, install it with `curl -fsSL https://app.primeintellect.ai/prime-agent/install.sh | sh`. After a job that went badly, type `/refine` and read what it changed.
- **What's special:** it makes small changes to the agent's extra instructions, memories and skills. Each change needs evidence from the run, and you can undo it.

The agent runs code with your permissions, so I'd give it a separate environment.

### Learned rules in ECC

[ECC](https://github.com/affaan-m/ecc) is a large collection of instructions, rules and small programs for coding agents, mainly Claude Code.

- **Why you need it:** you correct your agent about the same thing again and again, such as which test command to use.
- **How to use it:** run `npx ecc-universal@2.2.3 setup`, or copy the newest version of that command from its page. In Claude Code, `/learn` saves a pattern from the current session.
- **What's special:** it can also do this by itself. Its [continuous learning](https://github.com/affaan-m/ECC/blob/main/skills/continuous-learning-v2/SKILL.md) watches your sessions and writes down small rules, each with a score for how sure it is. Related rules can become a skill.

The automatic part is off by default. If you turn it on, read the rules from time to time. A rule with a high score is used without asking you, and [a stale rule is worse than no rule](/chlog/blog/start_at_the_cheap_end/). Install ECC only from its official sources, because the project warns that other copies may contain malware.

## <span id="3-finding-things--memory-documents-code">Memory and search</span>

### Graph memory in Selective Forgetting

The [Selective Forgetting](https://arxiv.org/pdf/2608.28978) paper tests a popular idea. Does an agent remember better if you turn its conversations into a graph of people, things and links? In this test, the graph did worse than a plain search over the text. It was weakest on questions about what the assistant had said earlier, probably because the exact words were lost. Sometimes the raw text is the knowledge, and [memory is not intelligence](/chlog/blog/memory_is_not_intelligence/).

The paper also tests forgetting, and that worked better. The authors removed about a tenth of the items in the graph, mostly old and rarely used ones, and the answers stayed almost as good. They used one small model and one benchmark, so other graphs may do better.

### Long documents in PageIndex

[PageIndex](https://github.com/VectifyAI/PageIndex) finds answers in long documents, such as reports, contracts and manuals.

- **Why you need it:** many tools cut a document into small pieces and look for pieces similar to your question. But a similar piece may not hold the answer.
- **How to use it:** run `pip install -U pageindex` and add a key for a model. Give it a long PDF and ask a question.
- **What's special:** it builds a tree, like a table of contents, and a model works its way down to the right section. So you can see which part of the document the answer came from.

A model has to think during each search, so a search can cost more than a simple lookup. I'd use it for a few long documents, not for thousands of short ones.

### Fast code search with tgrep

[tgrep](https://github.com/microsoft/tgrep), from Microsoft, is a text search for large codebases.

- **Why you need it:** coding agents search much more often than people do. On a very big project, each normal search reads all the files, and the waiting adds up.
- **How to use it:** run `brew install tgrep`, then `tgrep serve .` in your project. In another terminal, search with `tgrep -- "fn main" .`
- **What's special:** it builds an index first, so each search opens only the files that could match. GitHub Copilot CLI already uses it.

On a small project, your usual search is already fast enough.

### Reference material in XERJ

[XERJ](https://github.com/xerj-org/xerj) is a search engine for AI agents that runs on your own computer. It searches code, documents, logs and tables, by keyword or by meaning.

- **Why you need it:** your agent has to use a library it doesn't know well, so it guesses. Or it opens many whole files to find one example.
- **How to use it:** install it, connect it to Claude Code or Cursor with `xerj init`, then run `xerj autoindex` on the library's folder. The [project page](https://github.com/xerj-org/xerj) has a prompt that lets your agent do all of this.
- **What's special:** the agent gets short passages instead of whole files. In the project's [own study](https://xerj.org/case-studies/reference-coding), agents with XERJ solved the same tasks as agents with a plain text search, at about half the cost. It doesn't help with a popular library that the model already knows.

XERJ also has a [Corpus Hub](https://hub.xerj.org/), a library of material prepared for agents, such as database code and security rules. That's close to [the hub of knowledge](/chlog/blog/how_to_build_knowledgebase/#a-hub-of-knowledge) I described in July.

## Models without tokens

### Raw bytes in Breaking the Token Ceiling

Most language models read text as **tokens**, which are words or pieces of words. The paper [Breaking the Token Ceiling](https://arxiv.org/pdf/2609.12303) compares them with small models that read raw bytes, the computer's basic units of text. The byte models started out worse, but they kept improving and passed the token models in longer training.

There's nothing to install here. It's worth reading if you wonder [what comes after the transformer](/chlog/blog/what_comes_after_transformer/). Maybe the next change isn't a new design. Maybe it's the end of the tokenizer. The models were small, though, and the biggest gains in the paper are predictions, not measurements.

## Computers and models for agents

### Sleeping sandboxes in Sandstorm

[Sandstorm](https://github.com/deeplethe/sandstorm), called forkd until recently, runs **sandboxes**, closed-off virtual computers where agents can work safely.

- **Why you need it:** agents spend much of their time waiting. If each one has its own sandbox, a computer runs out of memory while most of them do nothing.
- **How to use it:** you need a Linux computer. Download the code and follow the quick start, which opens a page where you create sandboxes.
- **What's special:** Sandstorm puts unused sandboxes to sleep and wakes them quickly. The project says that one computer can hold thousands of them.

In September, as forkd, it did something else. It copied a running sandbox in a fraction of a second. So an agent could stop in the middle of a job, make two copies and try two solutions for real. I wrote that [you can't fork yourself](/chlog/blog/you_cant_fork_yourself/), but an agent can. To copy sandboxes like that, use [the last forkd release](https://github.com/deeplethe/sandstorm/tree/v0.5.3).

### Desktop control in Cua

[Cua](https://github.com/trycua/cua) lets an agent use desktop apps and browsers on macOS, Windows and Linux.

- **Why you need it:** many programs have no command line, so an agent can't use them. Somebody has to click.
- **How to use it:** on a Mac, run `/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"`. Then try the project's first example, where the agent opens the calculator and checks the result. The project page has the commands for Windows and Linux.
- **What's special:** it can often work in the background without moving your mouse, so you can keep using the computer. It can also give the agent its own virtual computer.

Some of Cua's older packages are no longer maintained. Its README lists them, so check there before you install one.

### Local model choice with llmfit

[llmfit](https://github.com/AlexsJones/llmfit) checks your computer and tells you which open AI models will run well on it.

- **Why you need it:** there are hundreds of models in different sizes. It's annoying to download 20 GB and then find out that it's too slow.
- **How to use it:** run `curl -fsSL https://llmfit.axjns.dev/install.sh | sh`, then type `llmfit`.
- **What's special:** it looks at your own processor, memory and graphics card, estimates how fast each model will be and ranks them for you. A normal list of models only gives you the sizes, and you have to work out the rest.

I'd run it before paying for a model. That's [starting at the cheap end](/chlog/blog/start_at_the_cheap_end/). The speeds are only estimates until you run its benchmark.

### Model comparison with LLM Stats

[LLM Stats](https://llm-stats.com/) is a website that compares AI models.

- **Why you need it:** new models come out every week, and each company shows only the tests where it wins.
- **How to use it:** open the site and put two models side by side.
- **What's special:** test scores, price, speed and how much text a model can read at once are all in one place, for models from many companies.

Use it only to make a short list. A high score on a public test doesn't show how a model will do on your work, so try the best two or three on a real task.

## Agent teams

### Long projects in OpenRig

[OpenRig](https://github.com/mvschwarz/openrig) runs a team of coding agents, such as Claude Code and Codex, on your own computer.

- **Why you need it:** with several agents open, you become the messenger. You copy results between terminals and remember who was doing what.
- **How to use it:** run `npm install -g @openrig/cli`, then `rig setup`, and `rig up starter` in your project. That starts a small team with a builder and a reviewer.
- **What's special:** in a bigger team, you talk to one lead agent, and it gives work to the others. It comes back with results and with decisions only you can make. The team also stays from one day to the next, so the agent that already knows a part of the project can work on it again.

The agents use your own accounts, so each extra agent adds to the cost.

## Looking inside software

### Feature explanations in REA

[REA](https://github.com/morluto/rea), short for Reverse Engineer Anything, helps a coding agent look inside finished software, such as an app, a game or a website.

- **Why you need it:** you like a feature in some program, or you have an old program without its source code, and you want to know how it works.
- **How to use it:** run `npx rea-agents setup` and restart your agent. Then ask how one feature works. For some programs you also need a tool such as Ghidra, which reads compiled code.
- **What's special:** the answer comes with evidence from the program, and REA says what it couldn't check. Without that, an agent can only guess from the outside.

Use it only on software you own or are allowed to examine.

## Specs before code

A **spec** says what to build before an agent writes any code. You need one when a feature is too big for one prompt. Without it, the agent fills the gaps with guesses, and you notice only after the code is written. These two tools do that job in different ways, so I compare them.

### Changes in OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec/) works one change at a time.

- **How to use it:** run `curl -fsSL https://openspec.dev/cli/install.sh | sh`, then `openspec init` in your project. Start with `/openspec-explore`, which reads your code and discusses the problem with you. When you know what you want, `/openspec-propose` writes a proposal, the requirements, a design and a task list.
- **What's special:** after the code is done, the new requirements become part of the project's main spec. So you don't have to describe the whole old system first. The spec grows with each change.

### Phases in Spec Kit

[Spec Kit](https://github.com/github/spec-kit), from GitHub, takes each feature through fixed steps, from the spec to the code.

- **How to use it:** you need uv, a tool for installing Python programs. Run `uv tool install specify-cli`, then `specify init my-project --integration copilot`, or choose another agent. First write a **constitution** with `/speckit-constitution`. That's a short list of rules for the whole project.
- **What's special:** everybody on the team follows the same process. The last step compares the code with the spec, and you repeat it until they match. It also has processes for fixing bugs and for deciding whether an idea is worth building.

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
