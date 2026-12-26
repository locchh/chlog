---
title: "Interesting Things in December 2026"
description: "Notes for this month: projects to open first, three ideas for using a small decision model, and small tests for agent tools, slow jobs and proofs."
pubDate: "2026-12-02"
updatedDate: "2026-12-26"
author: "locchh"
tags: ["ai-agents", "tooling", "security", "openai", "2026"]
draft: false
---

Which of this month's projects would I open first? [CPUI](#cpui-draws-a-desktop-app-on-the-cpu) if I had a minute, [Go Anything](#go-anything-replays-a-javascript-search) if I had five, and [Beads](#gas-town-and-beads-coordinate-coding-agents) if I had an afternoon and a backlog.

CPUI and Go Anything have demos on their homepages. For Beads, I put a [four-task replay](#a-beads-replay-in-four-tasks) here in the post. If you build software for several customers, I'd also make time for [TabPFN](#how-tabpfn-scales-across-custom-datasets). It made me reconsider which parts of a machine learning project I have to repeat for every customer.

If you're looking for something specific, jump to [data and code](#models-for-data-and-code), [web apps for agents](#web-apps-for-agents), [coding agents](#a-toolkit-for-coding-agents), [backend infrastructure](#backends-for-slow-jobs) or [machine-checked proofs](#machine-checked-proofs).

## Desktop interfaces and code ports

### <span id="cpui-draws-a-desktop-app-on-the-cpu">CPU rendering in CPUI</span>

Open [CPUI](https://cpui.io/) and type into the little window at the top. That apparent screenshot is a working demo.

CPUI is a Rust toolkit for native desktop apps. It draws the interface on the main processor and uses the operating system for things like file dialogs and the clipboard. In its **immediate-mode** interface, a function describes the window from the current application data whenever it needs drawing. That means working out what to show again on each update. When nothing changes, it can skip the work.

I'd try it on a log viewer. Keep the log and a filter in one Rust struct. On each update, show the matching rows and derive the count from that same result. Now there's no separate counter to remember to update when the filter changes.

Recomputing everything is simple, but it can be slow. Scanning a million lines every time I type a letter could make that simple function painfully slow. I'd time filtering separately from drawing, then check that I can select and copy a long line of Japanese text. Those two tests tell me more about a desktop toolkit than watching the row count change.

### <span id="go-anything-replays-a-javascript-search">Search scores in Go Anything</span>

[Go Anything](https://go-anything.com/) helps you or your coding agent move one part of a program to Go at a time. It records what the original does on a set of inputs, then runs those inputs through the new code. The [repository](https://github.com/boracomet/go-anything) shows how to do this for a single function or a whole command-line app.

On the homepage, switch between **First port** and **After the fix**. Look at the last digit of one search score from Fuse.js, a JavaScript library for fuzzy search.

```text
JavaScript    0.12011244339814311
First Go port 0.12011244339814313
```

In the project's [December 3 run with Fuse.js](https://github.com/boracomet/go-anything/blob/main/demo/real-world/fuse-go/README.md), the first build matched 3,343 of 3,422 recorded cases. The other 79 scores differed in the last bit because of how the two runtimes calculated powers. After a change to that calculation, all 3,422 matched.

With the fix in place, did whole searches agree too? The team ran 180 searches over 435 strings. The corrected version and Fuse.js ranked the results in the same order every time.

I would decide which of those two tests matters **before** starting a port. A search box might only promise the same top ten results. An API that exports scores to another ranking service has users who depend on the exact numbers. A rewrite can meet the first contract and break the second.

### Test inputs for rust-anything

Here's the part that made me smile. Go Anything is itself a Go port of [rust-anything](https://github.com/erkamyaman/rust-anything), a tool for moving code to Rust. Its [first port tutorial](https://github.com/erkamyaman/rust-anything/blob/main/docs/examples/first-port.md) gives you a bug you can find by eye.

The original TypeScript function asks whether a string **contains** an `@`. The first Rust version asks whether it **starts with** one. Imagine testing `plain` and `@ab`. Both programs agree twice. Now try `a@b`. TypeScript says yes. Rust says no.

I like this example because you can exercise every line of the original function and still miss the bug. The interesting part of these tools is seeing which inputs can tell two implementations apart.

Once the answers agree, is a port any faster? The team also ported a different function, the one that finds points along a curve in the Three.js graphics library. In [that benchmark](https://github.com/erkamyaman/rust-anything/blob/main/website/content/three-rs-sweeps.json), JavaScript called the Rust version on one Apple M4. When each call asked for one point, Rust was faster than the original in 0 of 15 runs. With 50 points per call, it was faster in 14 of 15.

If I were porting a graphics editor, I'd benchmark all the points in one brush stroke. Calling from JavaScript into Rust for every point could cancel the speed gain.

## Models for data and code

How much work can you do before you ask a model a question? My answer changes depending on whether I'm starting with a spreadsheet, a piece of code or a pile of documents.

### <span id="how-tabpfn-scales-across-custom-datasets">Reusing TabPFN across customer datasets</span>

Imagine my delivery software serves a hundred shops. One shop records the carrier, route and parcel weight. Another has a warehouse code, dispatch hour and delivery zone. Both want to predict how long a parcel will take. Do I want to run a hundred model training pipelines?

There are **two different scaling problems** here. A conventional model like XGBoost can [spread training across machines](https://xgboost.readthedocs.io/en/latest/tutorials/dask.html) for a huge table. What interests me is the cost of taking on the *next table*, especially when each customer has different columns and only a little history.

With XGBoost I can reuse the training code across shops. If each shop has its own table, I still fit a model per shop and have to refresh and check each one. I could pool the rows if the shops agreed on what the fields meant and could share data. That's a much bigger ask than uploading a spreadsheet.

[TabPFN](https://github.com/PriorLabs/tabpfn) is a model for tables that comes already trained. It changes what gets reused. During [pretraining on synthetic tables](https://docs.priorlabs.ai/overview), the model learns to predict missing answers from examples. With **in-context learning**, I give it one shop's completed deliveries and the details of new parcels. For the next shop I change the examples. The pretrained weights stay the same.

That's the product idea I'd try. Let a shop choose a target column and bring its own history. The shop can get a first prediction before anyone builds a training pipeline just for it. **The expensive work I can share is learning how to learn from a table.** I still have to find out whether each shop's data supports the prediction. For a paid service I'd also need to sort out the license, which I come back to below.

Here's how I'd compare the options, one shop at a time.

1. Pick a test month. Its first day is the cutoff. Use only deliveries completed before it as examples, with fields known at dispatch. Test on parcels dispatched during that month and wait for their outcomes. Otherwise the longest deliveries disappear from the test.
2. Use the **regression** calls from [Prior Labs' notebook](https://colab.research.google.com/github/PriorLabs/TabPFN/blob/main/examples/notebooks/TabPFN_Demo_Local.ipynb) with the time split above. Regression here means predicting a number. Fit the regressor with the earlier rows and their delivery times in hours. For TabPFN, `fit` prepares the examples and leaves the pretrained weights alone. Predict the held-out rows in one batch.
3. Compare TabPFN with a separately fitted XGBoost model and a simple baseline that predicts the shop's median delivery time from before the test month for every parcel. On the same test parcels, measure each model's average absolute error in hours. Report it per shop so a busy shop can't hide poor results at a smaller one.
4. Where shops can share data, try a pooled XGBoost model too. For this comparison, fit both pooled and per-shop XGBoost on only the columns those shops share, with the same cutoff and test parcels. Does the extra history help a new shop enough to justify agreeing on a common format?

If a shop only wants a late delivery warning, that's **classification**. Use the classifier with late or on-time labels and count missed delays and false alarms separately.

There's a catch. In the standard in-context path, the model has to go back through the examples when it predicts, and that takes computing time. The [project's performance notes](https://github.com/PriorLabs/TabPFN#usage-tips) explain how batching or caching can avoid repeated work. I'd keep each shop's examples and cache separate and refresh them as outcomes arrive.

I'd also vary **which rows go into context**. Once the shop with route data has enough history, try the last 500 deliveries completed before the cutoff, then the last 2,000. Keep the test month fixed. Did the extra examples improve estimates for rare routes? Did they bring back old delivery times from before a carrier change?

For a dashboard refreshed once a day, I'd try a batch. For a forecast at each dispatch, I'd time single requests too. A small fitted model may be cheaper to serve.

I'd time how long it takes from upload to **beating the shop's median baseline** on a past month. Then I'd estimate **cost per thousand predictions** at that shop's expected volume, including cache refreshes or retraining.

Those measures could favor different systems. I could start each shop on TabPFN and train a dedicated model only for shops with enough traffic to justify it.

Before charging anyone, I'd check the [weight licenses](https://github.com/PriorLabs/TabPFN#license). The Python code is Apache 2.0. The standard TabPFN 3.5 weights have noncommercial terms, so a paid service would need different terms or different weights.

### Three ideas for using Jev

TabPFN predicts from examples. The next model picks from a list I write myself. [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a small model that makes one kind of decision. I give it a question and a fixed list of choices. It returns a probability for each choice.

[In September](/chlog/blog/interesting_things_in_september_2026/) I was interested in how quickly small models like Jev could make a decision. This time I'm asking where in a program that decision belongs. I have three ideas of my own, and I haven't built any of them yet. In each one, exact rules do what they can and Jev gets the question that's left.

| My idea | What the exact rules do | What Jev decides |
| --- | --- | --- |
| **Bug classifier** | Tree-sitter, a code parser, finds the real skipped tests | Why a test was failing |
| **Parser helper** | ANTLR, a tool for building parsers, reads the filters it knows | What an unknown phrase means |
| **Hybrid language** | The compiler checks that every choice is handled | Which branch to run |

#### Jev as a bug classifier

Which skipped tests are hiding a real bug? Before I ask a model, I want to know how many skipped tests there are. Here's a small experiment you can repeat in [Tree-sitter's playground](https://tree-sitter.github.io/tree-sitter/7-playground.html). Choose JavaScript and paste these three lines.

```js
// test.skip("old import", () => {})
test.skip("handles a blank row", () => {})
const note = 'test.skip("example")'
```

A text search finds `test.skip` three times. I ran Tree-sitter's JavaScript parser and found one function call, which it labels `call_expression`. Click that label in the playground and it highlights the real call. The other two matches live in a comment and a string.

[Tree-sitter](https://tree-sitter.github.io/tree-sitter/) turns code into a tree of its parts, so a call, a comment and a string look different. I'd check the name being called before counting a match as a skipped test. Then, for one that failed before it was skipped, I'd ask what might have caused that failure.

That second question goes to Jev. Now suppose the skipped test has a real body and a failure on record. I'd give Jev the test body and the last failure log before the test was skipped. The choices are a bad test setup, a product bug or too little evidence to tell. Follow the one real call through the diagram.

```mermaid
flowchart TD
    A["Three text matches"] --> B{"Tree-sitter: is it a real test.skip call?"}
    B -->|"No"| C["Ignore the comment and the string"]
    B -->|"Yes, and it failed before the skip"| D["Test body and last failure log"]
    D --> E{"Jev: what caused the failure?"}
    E --> F["Bad test setup"]
    E --> G["Product bug"]
    E --> H["Too little evidence"]
```

A confident label for a comment is still wasted work, so the parser goes first. I'd check how many real skips it misses, including renamed calls such as `const t = test; t.skip(...)`. Then I'd check Jev's choices against a developer's labels for those calls. Combining the parser's misses and Jev's wrong labels into one score would make it hard to tell which part to fix.

#### Jev as a parser helper

Tree-sitter already knows JavaScript. What if I get to define the language myself?

For a ticket filter like `status = open AND age > 7`, with age in days, I'd reach for [ANTLR](https://www.antlr.org/). I write the **grammar**, the rules for what counts as a valid filter, and ANTLR generates two parts. The **lexer** cuts the text into labeled pieces called tokens, such as a field name or a number. The **parser** fits those tokens to the grammar's rules.

The trouble starts when people type. One person writes `status = open`, another writes `status = pending`, a word my grammar doesn't know, and a third asks for `older than 7 days`. I can add a rule for every phrase I think of. Someone will type the next one.

So I'd put Jev **inside the lexer and parser steps**, only where the grammar gets stuck. This is my own proposal. It isn't a feature of ANTLR or Jev. The wording is endless, but the tokens and rules it can mean are a short list. That's the kind of question Jev takes. Watch the two places where it steps in.

```mermaid
flowchart TD
    A["Typed filter"] --> B{"Lexer: is each word known?"}
    B -->|"Yes"| D{"Parser: does a rule fit?"}
    B -->|"No, such as pending"| C["Jev picks a known token or leaves the words alone"]
    C --> D
    D -->|"Yes"| H["Show the finished filter"]
    D -->|"No, such as older than 7 days"| E{"Jev: which rule is closest?"}
    E -->|"Clear choice"| F["Rewrite it to fit that rule, such as age > 7"]
    F -->|"Fits"| H
    F -->|"Still does not fit"| G["Ask the user"]
    E -->|"Unsure"| G
```

With `status = pending`, the lexer has no token for `pending`. Jev chooses between `open`, `closed` and no match. If nothing matches, the word stays as typed and the parser step deals with it. With `older than 7 days`, the 7 is a number token but none of the words match one, so the whole phrase goes on to the parser. No rule fits, so Jev chooses between a status filter, an age filter and unclear. Ordinary code copies the 7 and checks the unit. The parser then checks the rewritten filter once. If it still doesn't fit, I'd ask the user.

Some questions should never reach Jev. Suppose the grammar also has the words `urgent` and `old`, and someone types `urgent OR open AND old`. For an urgent ticket that isn't old, `urgent OR (open AND old)` matches while `(urgent OR open) AND old` fails. The grammar should group those conditions the same way for every user.

The technique underneath is known as **intent classification**, matching many phrasings to a fixed list of meanings. What I want to test is whether my way of using it is worth the trouble. A plain list of synonyms might be enough. I'd collect filters people really typed and have someone write down what each one meant. Then I'd compare the synonym list with Jev and count **wrong filters** separately from rejected ones. A rejected filter is annoying. A wrong one quietly hides tickets.

#### Jev inside a hybrid language

The parser helper only works out what someone typed. It has no say in what the program does next. What if the language itself could ask Jev a question **while the program runs**?

I'm imagining a mostly ordinary language with one extra keyword, `decide`. Here's how a support inbox might use it. The syntax is made up, and `order` is the order the message is about.

```text
decide message as refund | bug | question {
  refund   -> open_refund(order)
  bug      -> create_ticket(message)
  question -> send_to_support(message)
  unsure   -> ask_person(message)
}
```

Two parts of the language share the work. Before the program runs, the **compiler** checks that every choice has a branch, including `unsure`. While it runs, the **interpreter** asks Jev whenever it reaches a `decide`. If no choice passes a cutoff set by the programmer, the `unsure` branch runs. Every other line follows exact rules.

```mermaid
flowchart TD
    A["Source code"] --> B{"Compiler: does every choice have a branch?"}
    B -->|"No"| C["Stop with an error"]
    B -->|"Yes"| D["Interpreter runs the next line"]
    D --> E{"Is it a decide?"}
    E -->|"No"| F["Follow the exact rules"]
    E -->|"Yes"| G["Jev scores the choices"]
    G -->|"One passes the cutoff"| H["Run that branch"]
    G -->|"None does"| I["Run the unsure branch"]
```

I like this split now that LLMs write so much of our code. A large model could write the program once. A small one would make the narrow decisions each time it runs, and a reviewer could find every one of them by searching for `decide`.

Why not call Jev from a library? For one program, I would. A new keyword has to earn its place by catching mistakes a library lets through, such as a forgotten `unsure` branch. I'd test that first. Take twenty small programs that call a model through a library and count how many never handle an unsure answer. If almost all of them handle it, I don't need a new language.

### Document updates in RAG, CAG and KAG

Jev needs a short list of choices. Many questions have no such list, and the answer sits somewhere in a pile of documents. A [comparison of three approaches](https://www.linkedin.com/posts/%F0%9D%97%A5%F0%9D%97%94%F0%9D%97%9A-%F0%9D%98%83%F0%9D%98%80-%F0%9D%97%96%F0%9D%97%94%F0%9D%97%9A-%F0%9D%98%83%F0%9D%98%80-%F0%9D%97%9E%F0%9D%97%94%F0%9D%97%9A-every-knowledge-share-7532133490025316354-om62/) made me go back to the papers. Say a developer asks, “Who approves a change to this service?” Here's what I'd try with three ways of getting documents to a model.

- **[Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401)** searches for relevant passages as the question comes in. A good starting point for a large collection of team handbooks.
- **[Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605)** loads the material in advance and reuses the model's saved calculations across questions. I'd try it with one short, stable release manual that fits in the model's context.
- **[Knowledge-augmented generation (KAG)](https://arxiv.org/abs/2409.13731)** connects a graph of facts to the source passages. I'd try it when the answer requires following the service to its owning team and then to that team's approval policy.

Now transfer the service to another team. What needs updating before the next developer gets the right answer? I'd check the search index for RAG, rebuild the saved context for CAG and update the ownership link and supporting text for KAG.

There's a fourth option I'd try first if the company already keeps an ownership register. Look up the team by service ID and use the model to explain the policy. That way a transfer only has to change one record. The best place to put a fact can depend on who is responsible for changing it.

## Web apps for agents

Finding the right answer is one job. Letting an agent work in the same window as you is another.

### Browser tools with WebMCP

[WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser API. A site can describe a JavaScript function, declare the inputs it takes and make it available to an agent. The site's own code performs the action and updates the page.

Two entries in the [OpenAI WebMCP Challenge](https://openai.com/vi-VN/webmcp-challenge/) made this click for me.

- **[JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html)** lets the agent work with the active cell, selected text and the running Python session in a notebook. You can review a proposed edit right where the code runs.
- **[Aisle](https://devpost.com/software/aisle-ai-wedding-seating)** gives a host and an agent a shared wedding seating chart. The tools available to the agent change as you work. The action to finalize the chart appears only when everyone attending has a seat and all the rules are satisfied.

What would a tool that only reads the saved notebook miss? The formula I've highlighted, my unsaved edit and the variables I just created. The browser is the one place all three meet.

I'd start with a tool that previews a replacement for the selection. Give it the cell ID and revision. If I edit the cell while the agent is thinking, ask for a fresh preview. Aisle suggests a second useful trick. Only offer actions that make sense in the current state, then check the rules again when the action runs.

### Website usability for agents with Ora

[Ora](https://ora.ai/) studies how agents discover and use web services. Its DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction), goes from scoring a real site to changing it and testing the result. The [course preview](https://www.youtube.com/watch?v=P63uTynf5kA) gives a quick tour.

I'd start by scanning my own domain on Ora's homepage. Then I'd try a task that depends on a page it flags. Ask an agent to find and select the cheapest plan that includes data export, then stop before purchase. Can it find the pricing page? Can it see which plan includes the feature? Can it select that plan? Each failure points to a different change in the site.

Run it again with the pricing page already open. If that fixes the failure, I'd work on discovery. If the agent can quote the right price and still chooses the wrong plan, I'd inspect the labels on the purchase controls. Keep the model and account the same. Repeat both runs several times. If the same gap keeps appearing, I have a change to try on the site itself.

### Command approval in Codex App Server

[Codex App Server](https://learn.chatgpt.com/docs/app-server) is the interface for building a custom Codex client. A browser-based editor can start a conversation, stream progress into a panel and ask the developer to approve a command.

The useful part of the protocol is the round trip in the middle. Here's one possible run with command approval enabled.

```mermaid
sequenceDiagram
    participant App as Your editor
    participant Codex as Codex App Server
    App->>Codex: Start a turn
    Codex-->>App: Stream progress
    Codex->>App: Request command approval
    App-->>Codex: Return the developer's decision
    Codex-->>App: Report the outcome
```

The server request to look up is `item/commandExecution/requestApproval`. When available, I'd put the proposed command and its working directory together in the approval panel. The same command can do very different things in two folders.

What I'd build first is the **decline** path. Open two conversations, start a command in one and switch tabs before the approval arrives. Use the thread and turn IDs to place the prompt and return the decision with the original request ID. The developer should be able to decline it in the right conversation. That's why I'd use a protocol with explicit requests for an editor that handles several jobs at once.

## A toolkit for coding agents

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Gas Town and Beads</span>

Steve Yegge's [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) is a tour of what happens when you have more coding agents than you can comfortably follow in terminal tabs.

In [Gas Town](https://github.com/gastownhall/gastown), a coordinator called the Mayor assigns issues to workers and tracks groups of issues. A separate worker manages the merge queue. [Beads](https://beads.gascity.com/) is the issue tracker underneath. It remembers dependencies across sessions. You can use it on its own.

My favorite command is `bd ready`. It answers a question I ask every time I come back to a half-finished project. What can I start right now?

### A Beads replay in four tasks

I tried Beads in two temporary projects. Each had four issues for a file upload. The client and server both needed an agreed API. The upload test needed both implementations.

I closed one issue at a time and recorded `bd ready --json` after each change. The [replay source](/chlog/december-2026/beads.js) contains the ready lists from both runs.

Press **Step** twice in the replay below. Switch to **Server first** to restart, then step twice again. Which job is ready now? What happens on the third step?

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

After the first step, two people could work in parallel. Finishing either implementation left only the other one ready. The test appeared after both were done. A fresh agent could pick it up without reading either worker's conversation.

In this little project, **ten coding agents have exactly as much ready work as two** at the busiest point. The two branches set that limit. Before adding workers in Gas Town I'd look at how often `bd ready` shows unclaimed work while everyone is busy. If everyone waits on one decision, I'd put a person on that decision.

I'd also use a replay like this to teach dependencies. [Claude Code desktop](https://code.claude.com/docs/en/desktop#preview-your-app) has a browser preview where you can try the controls as you build. Ask it to make a small JavaScript demo, pause it, step once and change an input. Here the input changes which implementation finishes first. The dependency stays the same.

I'd verify the replay against the recorded lists before using it in a lesson. A convincing animation can teach a rule the real tool never followed.

### Comparing upload designs with Archify

Beads told me when I could start on the upload test. What should it check? Say the browser asks the server for a temporary upload URL, then sends a CSV directly to file storage. If I close the tab after getting the URL, will a background worker still try to import the missing file? That depends on who queues the import.

[Archify](https://github.com/tt-a1i/archify) is a skill for coding agents. The agent reads a design or a codebase and describes the components and connections in JSON. Archify checks that description and draws an interactive HTML diagram. In the [project's example](https://archify.si/cases/mco-runtime.architecture.html), click **Command Router** and follow the link to the Python code behind it.

I wrote two versions of the upload in JSON. In the first, the API queues the import when it issues the URL, so the worker would go looking for a file that never came. In the second, file storage queues it once the file arrives, so there should be no job at all. Both diagrams have the same five components. One arrow starts in a different place.

To try it, unzip `archify.zip` from [release 3.4.0](https://github.com/tt-a1i/archify/releases/tag/v3.4.0). Save [before.json](/chlog/december-2026/archify/before.json) and [after.json](/chlog/december-2026/archify/after.json) beside the extracted `archify` folder. Run this with Node.js 18 or newer.

```sh
node archify/bin/archify.mjs compare architecture before.json after.json upload.html --json
```

Open `upload.html` and switch between **Before**, **Delta** and **After**. Follow the arrow into the import queue. That comparison is the first result below. The other two are smaller edits I tried, each on a fresh copy of `before.json`.

- The second design switches the sender from the API to storage. Archify reported **one changed connection**.
- I moved the API box down by changing its vertical position from 40 to 50. Archify reported **one moved component**.
- I renamed the connection's ID from `start-import` to `enqueue-import` and left the arrow alone. Archify reported **one connection removed and one added**.

That last result matters in a pull request. Archify **matches connections by ID**. I'd give the agent the previous JSON to edit. If it invents fresh IDs every time, a reviewer has to sort real changes from renames.

The arrow tells me **who** should queue the job. I still need to test **when** it happens. For the second design, I'd log each queued job by file ID. Request one URL, close the tab and check that no job appears, even after the URL expires. Then request a fresh URL, upload the CSV and check that the worker can read it as soon as it gets the job.

### Review coverage in Codex Security

[Codex Security](https://github.com/openai/codex-security) reviews code for security issues. You can use it from the command line or through a TypeScript library. Its [guide to the results](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#understand-scan-scope-and-follow-up-work) points to three useful files.

I'd start with the summary in `report.md`, open `findings.json` for the evidence, then read `scan-manifest.json` for the requested scope and exclusions. If a change touched an upload form and a background worker, I'd check that both were in scope. I'd still want evidence that the reviewer examined both.

Why keep the manifest with each report? Suppose ten findings in one scan fall to two in the next, just as the worker directory drops out of scope. Were the other eight fixed, or just not scanned? I'd match the findings and check coverage before reporting any fixes.

## Backends for slow jobs

Suppose the file being uploaded is a CSV of orders. I'd need a way to queue the import, recover from a crash and store the files the tests leave behind.

### Job batches in Laravel

[Laravel](https://laravel.com/) is the PHP framework I'd try for a small import tool. Validate an uploaded file, put the import on a queue, then let the user leave the page while a worker processes it.

The [PHP installation guide](https://laravel.com/php/docs/installation) gets the app running. The part I'd read next is [job batching](https://laravel.com/php/docs/queues#job-batching). Split a large import into jobs and the batch can tell the progress page how many have finished or failed.

I would queue chunks of rows and keep the original order ID as a unique key. Kill a worker after it writes a chunk and retry it, then check that each order is still there once. Without the key, one order could turn into two and the progress bar would still reach 100%. Smaller jobs reduce how much work has to be retried, at the cost of more queue traffic.

### Workflow recovery in Temporal

[Temporal](https://temporal.io/) gets interesting when the import takes a day because a person has to approve it. The service records a workflow's history. A replacement worker can replay that history to reconstruct where the workflow was waiting.

The page I'd bookmark in the [Temporal docs](https://docs.temporal.io/) is [Activity Definition](https://docs.temporal.io/activity-definition). An activity is a piece of work such as sending the approved file to another system. If the receiver saves the file and the worker crashes before reporting success, the activity can run again. I'd give the receiver a stable delivery ID so it can recognize a retry.

The useful distinction for me is **who remembers the next step**. With a short queue job, the orders table might already tell me everything I need to resume. Once I have an approval deadline, reminders and a possible cancellation, I'd sketch the recovery code I'd otherwise have to write. That's the case where I'd try a workflow engine.

### Small files in SeaweedFS

[SeaweedFS](https://seaweedfs.com/) caught my eye for the little files each test of that upload leaves behind. A few screenshots and logs per run add up quickly across a team.

Its [storage design](https://github.com/seaweedfs/seaweedfs) groups files into larger units called volumes. The master keeps track of where those volumes live. A volume server locates individual files inside them. That keeps the master's map small even as the file count grows. Individual files still need indexing on the servers that hold them.

I'd point an existing Amazon S3 client at a test instance. Store the same screenshots twice, individually and as one archive per run. Measure bytes written and time to fetch one failed step. A fast archive upload is a poor bargain if a reviewer has to download the whole run to inspect one image.

## Machine-checked proofs

Go Anything compared thousands of recorded examples. What would it take to check a claim about **every** input?

### List reversal in Lean

In [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf), Terence Tao asks what happens to mathematical understanding as AI makes proofs easier to produce. [Lean](https://lean-lang.org/) lets you write a claim precisely enough for a computer to check the proof.

I tried this in Lean 4. The first claim says reversing a list of natural numbers twice gives you back the original. The second says to reverse the rest of the list and put the first item at the end.

```lean
def flipList (xs : List Nat) := xs.reverse

theorem twice (xs : List Nat) :
    flipList (flipList xs) = xs := by
  simp [flipList]

theorem headGoesLast (x : Nat) (xs : List Nat) :
    flipList (x :: xs) = flipList xs ++ [x] := by
  simp [flipList]
```

Lean accepted both proofs. Open [the example in Lean's playground](https://live.lean-lang.org/#code=def%20flipList%20%28xs%20%3A%20List%20Nat%29%20%3A%3D%20xs.reverse%0A%0Atheorem%20twice%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28flipList%20xs%29%20%3D%20xs%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A%0Atheorem%20headGoesLast%20%28x%20%3A%20Nat%29%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28x%20%3A%3A%20xs%29%20%3D%20flipList%20xs%20%2B%2B%20%5Bx%5D%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A) and replace `xs.reverse` on the first line with `xs`. The function returns its input unchanged. The first proof still passes.

The second claim catches it. It says the first item must end up at the back. Returning `[1, 2]` unchanged leaves the 1 in front. Writing down what I actually wanted took more thought than the proof.

### Proofs and compilation in Rattle

[Anthropic's Rattle](https://github.com/anthropics/rattle/tree/main) is an experimental language with Rust-like syntax. Functions declare what callers must guarantee and what the function promises in return. The project aims to carry those guarantees through compilation down to the executable.

Look at the vector access example in the README. The caller proves the index is in range, so the accessor can skip a runtime check.

Where does the proof start? At an intermediate form of the program inside the compiler. You still have to trust the first translation from source code into that form.

Now suppose I used it for a program that decodes messages. If a message arrives incomplete, what must the caller check before reading the last byte? It needs a length check or a stronger guarantee about its input. A compiler can preserve the wrong promise just as faithfully as the right one. The team warns against production use.

So a proof can cover every input, which Go Anything's recorded examples can't. It covers only the claim I wrote down, and only as far as I trust the steps around it.

## My notes on Beads

If I had only one afternoon, I'd start with **Beads**. The reason is time. In the [coding contest I joined this year](/chlog/blog/toward_an_agent_fleet/), I watched our score, how many credits we spent on model calls and how much time we had left. On a real project I'd track accepted work, cost including human review, and elapsed time.

Beads is interesting to me because waiting is part of that elapsed time. How much of it do workers spend finding out what they can start?

I keep wondering how much structure I should ask a language model to work out for itself. Here I'd let the tracker apply the dependency rules, spend model tokens on the job itself and leave the choice of which job matters to a person.

This week I'd take four issues from a real backlog, record their dependencies and run `bd ready`. I'd compare the list with what my teammates say they can start and fix any missing dependencies.

Then I'd ask two teammates who didn't help with that step to find an unblocked task, one with the usual board and one with the ready list. Time how long each takes to pick a task they can actually start. Swap tools on a fresh set of issues. Does the list still save time?
