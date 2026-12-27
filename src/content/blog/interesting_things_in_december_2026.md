---
title: "Interesting Things in December 2026"
description: "Notes for this month: projects to open first, three ideas for using a small decision model, and small tests for agent tools, slow jobs and proofs."
pubDate: "2026-12-02"
updatedDate: "2026-12-27"
author: "locchh"
tags: ["ai-agents", "tooling", "security", "openai", "2026"]
draft: false
---

Which of this month's projects would I open first? [CPUI](#cpui-draws-a-desktop-app-on-the-cpu) if I had a minute, [Go Anything](#go-anything-replays-a-javascript-search) if I had five, and [Beads](#gas-town-and-beads-coordinate-coding-agents) if I had an afternoon and a backlog.

CPUI and Go Anything have demos on their homepages. The longest section is [three ideas of my own](#three-ideas-for-using-jev) for using a small decision model. For Beads, I put a [four-task replay](#a-beads-replay-in-four-tasks) here in the post. If you build software for several customers, I'd also make time for [TabPFN](#how-tabpfn-scales-across-custom-datasets). It made me reconsider which parts of a machine learning project I have to repeat for every customer.

If you're looking for something specific, jump to [data and code](#models-for-data-and-code), [everyday sensors](#everyday-devices-as-sensors), [voice, video and music tools](#open-tools-for-voice-video-animation-and-music), [web apps for agents](#web-apps-for-agents), [coding agents](#a-toolkit-for-coding-agents), [backend infrastructure](#backends-for-slow-jobs) or [machine-checked proofs](#machine-checked-proofs).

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

Once the answers agree, is a port any faster? The rust-anything team also ported a different function, the one that finds points along a curve in the Three.js graphics library. In [that benchmark](https://github.com/erkamyaman/rust-anything/blob/main/website/content/three-rs-sweeps.json), JavaScript called the Rust version on one Apple M4. The team timed each batch size 15 times. When each call asked for one point, Rust was faster than the original in 0 of 15 runs, and it typically took almost five times as long. With 50 points per call, it was faster in 14 of 15, but it typically took only about 10% less time. With 600 points per call, it was faster in all 15 and typically took about 18% less time.

If I were porting a graphics editor, I'd benchmark all the points in one brush stroke. Calling from JavaScript into Rust for every point could make the port slower than the original.

## Models for data and code

What do I have to prepare before a model can help? It depends on what I'm starting with: a table, a list of choices or a pile of documents.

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

There's a catch. By default, TabPFN goes back through the example rows, its **context**, each time it predicts, and that takes computing time. The [project's performance notes](https://github.com/PriorLabs/TabPFN#usage-tips) explain how batching or caching can avoid repeated work. I'd keep each shop's examples and cache separate and refresh them as outcomes arrive.

I'd also vary **which rows go into context**. Once the shop with route data has enough history, try the last 500 deliveries completed before the cutoff, then the last 2,000. Keep the test month fixed. Did the extra examples improve estimates for rare routes? Did they bring back old delivery times from before a carrier change?

For a dashboard refreshed once a day, I'd try a batch. For a forecast at each dispatch, I'd time single requests too. A small fitted model may be cheaper to serve.

I'd time how long it takes from upload to a first result on a past month, and check whether it **beats the shop's median baseline**. Then I'd estimate **cost per thousand predictions** at that shop's expected volume, including cache refreshes or retraining.

Those measures could favor different systems. I could start each shop on TabPFN and train a dedicated model only for shops with enough traffic to justify it.

Before charging anyone, I'd check the [weight licenses](https://github.com/PriorLabs/TabPFN#license). The Python code is Apache 2.0. The standard TabPFN 3.5 weights have noncommercial terms, so a paid service would need different terms or different weights.

### Three ideas for using Jev

TabPFN predicts from examples. The next model picks from a list I write myself. [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a small model that makes decisions. It can choose from a list, answer yes or no, or give a score. Here I only need the first kind. I give it a question and a fixed list of choices. It returns a probability for each choice.

[In September](/chlog/blog/interesting_things_in_september_2026/) I was interested in how quickly small models like Jev could make a decision. This time I'm asking where in a program that decision belongs. I have three ideas of my own, and I haven't built any of them yet. In each one, exact rules do what they can and Jev gets the question that's left.

| My idea | What the exact rules do | What Jev decides |
| --- | --- | --- |
| **General classifier** | Ordinary code collects the text and applies my cutoff, the lowest probability I'll accept | Which label from my list fits |
| **Parser helper** | A parser built with ANTLR or Tree-sitter reads the text its rules cover | What the text it can't read means |
| **Hybrid language** | The compiler checks that every choice is handled | Which branch to run |

#### Jev as a general classifier

I first thought of Jev as a **bug classifier**. A test fails and I ask whether the cause is a bad test setup, a product bug or too little evidence to tell. Then I noticed that nothing in that question is special to tests. If I can write the list, I can swap in something else to sort.

| What I give Jev | Choices I write |
| --- | --- |
| A failed test and its log | Bad test setup, product bug, too little evidence |
| A customer message | Refund, bug, question, none of these |
| A pull request description | Feature, fix, cleanup, none of these |
| A line from a server log | Needs a person now, can wait, too little evidence |

Every list has a way out. Without one, Jev can only choose between answers that may all be wrong. The rest of the job looks the same each time.

```mermaid
flowchart LR
    A["Anything I can describe in text"] --> B{"Jev: which choice fits?"}
    L["My list of choices"] --> B
    B -->|"One passes my cutoff"| C["Use that label"]
    B -->|"None does"| D["Ask a person"]
```

Before trusting a new list, I'd have a person label a hundred real examples and compare. I'd look at each label separately. Mixing up two kinds of cleanup costs little. Calling a product bug a bad test setup could hide it for months.

#### Jev as a parser helper

A classifier sorts a whole piece of text. A **parser** has to work out how the pieces fit together. What could Jev do in there?

Take a ticket filter like `status = open AND age > 7`, with age in days. I write the **grammar**, the rules for what counts as a valid filter, and a tool generates the parser. The **lexer** part cuts the text into labeled pieces called tokens, such as a field name or a number. The rest fits those tokens to the rules.

The trouble starts when people type. One person writes `status = open`, another writes `status = pending`, a word my grammar doesn't know, and a third asks for `older than 7 days`. I can add a rule for every phrase I think of. Someone will type the next one.

So I'd let Jev help only where the grammar gets stuck. This is my own proposal and no parser I mention here does it. **Where Jev fits depends on which direction the parser works in.**

- **[ANTLR](https://www.antlr.org/) works top-down.** It starts with the rule it wants, such as "a filter goes here", reads ahead and picks which kind of filter to expect.
- **[Tree-sitter](https://tree-sitter.github.io/tree-sitter/) works bottom-up.** It starts with the tokens and joins them into bigger and bigger pieces until they make a filter.

Give both of them `older than 7 days`. Follow each side and compare the question Jev gets.

```mermaid
flowchart TD
    A["older than 7 days"] --> B["ANTLR: I need a filter, but no kind of filter fits"]
    A --> C["Tree-sitter: I have a 7 and some words I can't join"]
    B --> D{"Jev: which kind of filter should I expect?"}
    C --> E{"Jev: what do these pieces make together?"}
    D -->|"Age filter"| F["Rewrite it as age > 7 and parse again"]
    E -->|"Age filter"| F
    F -->|"Fits"| G["Show the finished filter"]
    F -->|"Does not fit"| H["Ask the user"]
    D -->|"Unsure"| H
    E -->|"Unsure"| H
```

Both can reach the same filter. ANTLR asks Jev for a **prediction** about what comes next. Tree-sitter asks for a **label** on what it already has. In either case ordinary code copies the 7 and checks the unit. The direction also matters in three places where a parser gets stuck.

| Where it gets stuck | Jev in ANTLR, top-down | Jev in Tree-sitter, bottom-up |
| --- | --- | --- |
| **A word is unknown**, like `pending` | By default the lexer runs without knowing the current rule. If I call Jev there, it chooses from every status word and field name | The lexer [only tries tokens that are valid at that spot](https://tree-sitter.github.io/tree-sitter/creating-parsers/3-writing-the-grammar.html), so after `status =` Jev chooses from the status words |
| **No rule fits** | Jev picks a rule inside a [custom error strategy](https://github.com/antlr/antlr4/blob/master/runtime/Java/src/org/antlr/v4/runtime/ANTLRErrorStrategy.java), the code ANTLR calls when it can't choose a path | Jev labels the [`ERROR` node](https://tree-sitter.github.io/tree-sitter/using-parsers/queries/1-syntax.html) that Tree-sitter leaves around text it doesn't recognize |
| **Two readings fit**, like `open last week`, which could mean opened last week or still open last week | ANTLR [takes the first one listed](https://github.com/antlr/antlr4/blob/master/doc/predicates.md), so Jev would have to choose before that | Tree-sitter can [follow both](https://tree-sitter.github.io/tree-sitter/creating-parsers/2-the-grammar-dsl.html) and rank them at the end, so Jev could compare finished readings |

I'd try the `ERROR` node first. The parser has already finished, so I can add Jev afterward without changing it. Comparing two finished readings interests me more, but I'd expect to have to change Tree-sitter itself.

Many questions should never reach Jev, whichever way the parser works. Leave the ticket filters for a moment and ask how many tests a JavaScript file skips. You can check this one in [Tree-sitter's playground](https://tree-sitter.github.io/tree-sitter/7-playground.html). Choose JavaScript and paste these three lines.

```js
// test.skip("old import", () => {})
test.skip("handles a blank row", () => {})
const note = 'test.skip("example")'
```

A text search finds `test.skip` three times. I ran Tree-sitter's JavaScript parser and found one function call, which it labels `call_expression`. The other two matches live in a comment and a string. The rules settle that with no model at all.

The same goes for grouping conditions in a ticket filter. Suppose my grammar also accepts the single words `urgent`, `open` and `old`, and someone types `urgent OR open AND old`. For an urgent ticket that isn't old, `urgent OR (open AND old)` matches while `(urgent OR open) AND old` fails. The grammar should group those conditions the same way for every user, so this question never goes to Jev. `open last week` is different, because no grammar rule can tell me what the person meant.

Matching many phrasings to a fixed list of meanings is known as **intent classification**. What I want to test is whether putting it inside a parser is worth the trouble, when a plain list of synonyms might be enough. I'd collect filters people really typed and have someone write down what each one meant. Then I'd run the synonym list, Jev in ANTLR and Jev in Tree-sitter on the same filters. I'd count **wrong filters** separately from rejected ones. A rejected filter is annoying. A wrong one quietly hides tickets.

#### Jev inside a hybrid language

The parser helper only works out what someone typed. It has no say in what the program does next. What if the language itself could ask Jev a question **while the program runs**?

I'm imagining a mostly ordinary language with one extra keyword, `decide`. Here's how a support inbox might use it. The syntax is made up, and `order` is the order the message is about.

```text
decide message as refund | bug | question | none {
  refund   -> open_refund(order)
  bug      -> create_ticket(message)
  question -> send_to_support(message)
  none     -> ask_person(message)
  unsure   -> ask_person(message)
}
```

Two parts of the language share the work. Before the program runs, the **compiler** checks that every choice has a branch, including `unsure`. While it runs, the **interpreter** asks Jev whenever it reaches a `decide`. `none` means Jev thinks the message is something else. `unsure` means no choice passed the cutoff set by the programmer. Every other line follows exact rules.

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

## Everyday devices as sensors

A table or a document is something I prepare in advance. A phone or a Wi-Fi router can pick up what's happening right now. Here are four ideas, from one phone to a whole room.

### Movement from one phone

[phyphox](https://phyphox.org/) is a free app from RWTH Aachen University that uses the sensors in a phone for physics experiments. It can measure things like motion, sound, light and magnetic field.

It also has a remote access mode. A computer on the same network can ask the phone for its latest values. The app warns you to turn this on only on a trusted network.

**What if a small script passed those values to ChatGPT or Claude?** The script would do the math, and the model would say what the numbers mean. Here's the idea with three movements. The values are made up.

![Three made-up motion readings over two seconds, each with what a model could say. A tap is one short spike, "One quick tap." A shake goes up and down many times, "Someone is shaking it." A drop falls to zero for 0.4 seconds and then spikes, "It fell about 80 cm."](./interesting-things-in-december-2026/phone-sensors.svg)

A phone lying still feels gravity. While it falls it feels almost none, so the line drops. The script measures how long that lasts and works out how far the phone fell. The model puts that into words.

[GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) can also take sound and video directly, so I could give it a recording along with the numbers. I haven't built any of this. Here's what else I'd try:

- **Machines.** Is the washing machine shaking more than usual?
- **Dice.** Can it guess the number from the sound and movement of the roll?
- **Lips.** Can it tell what I'm saying in a video with no sound? This one needs only the camera.

### Earthquakes from many phones

One phone can't tell an earthquake from a passing truck. Many phones together can.

[Android's earthquake alerts](https://www.science.org/doi/10.1126/science.ads4779) use this idea, and so does [MyShake](https://arxiv.org/abs/1909.08136) from UC Berkeley. Each phone notices shaking by itself. A server then checks whether other phones nearby felt it too.

![Two maps of the same phones. When one phone feels shaking, the answer is "Probably a passing truck." When many phones around one point feel it, the answer is "Probably an earthquake."](./interesting-things-in-december-2026/many-phones.svg)

**The answer comes from comparing the phones.** I'd try a small version with phyphox on three phones at home. Could it tell a slammed door from someone walking past?

### Sound from a silent video

A phone camera reads each picture one line at a time. If a loudspeaker on the same table shakes the phone during that time, each line lands in a slightly different place.

[Side Eye](https://arxiv.org/abs/2301.10056), a research project, used those tiny shifts to recognize spoken digits played by a loudspeaker. The camera only needed to film a ceiling.

![With no sound, straight lines in the picture stay straight. When sound plays, the lines bend. Reading the bend from top to bottom gives the sound wave.](./interesting-things-in-december-2026/silent-video.svg)

This is a privacy lesson too. Removing the sound from a video may not remove all of it.

### Body poses from Wi-Fi

Wi-Fi fills a room with radio waves, and people change those waves when they move. [Researchers trained a model](https://arxiv.org/abs/2301.00250) to turn the changes into body poses. It learned from video and Wi-Fi together. After that, it needed only the Wi-Fi.

![Three made-up Wi-Fi signals. A flat signal means nobody is there. A signal that goes up and down means someone is walking. A signal that moves to a new level means someone raised both arms.](./interesting-things-in-december-2026/wifi-pose.svg)

It did worse in a room layout it hadn't seen before. To try the idea at home, I'd look at [RuView](https://github.com/ruvnet/RuView), an open-source project that uses small Wi-Fi boards.

**In all four ideas, the signal was already there. Someone had to find a way to read it.** I'd start with phyphox, because it needs only a phone and a laptop.

## Open tools for voice, video, animation and music

The sensors in the last section turn the real world into signals a program can read. Most of the tools here go the other way. I give them some text, and they give back a voice, a video, a moving picture or a song.

I read the page of every project in the tables below on December 27. I haven't installed any of them yet, so these are notes on what to try and how to start.

### Where the tools are

I searched GitHub for public projects that started since December 27, 2025 and have at least 1,000 stars. A **star** is a bookmark that a GitHub user gives a project. I kept the 249 that make or edit voice, video, animation, music or sound. Music players, downloaders and lists of prompts are out. I sorted the tools by hand, and some could fit in two groups.

![A dot chart of 249 projects by number of GitHub stars. Video has 118 tools, animation has 64, voice has 46, and music and sound has 21. Most have fewer than 5,000 stars. HyperFrames and VoiceStudio have more than 100,000. ACE Music leads music with about 8,300.](./interesting-things-in-december-2026/creative-tools.svg)

**Video has almost half of the tools. Music and sound has the fewest, and none of them has reached 10,000 stars.** In every group, most projects have fewer than 5,000.

Stars show attention. They don't show that a tool works well. I picked three from each group: the one with the most stars, then two that work in a different way.

### Voices from text

All three tools can copy a voice. The third is the easiest to try.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Copies a voice, reads text aloud, dubs videos and types what I say | Install the desktop app | [Windows guide](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/windows.md) |
| **[Mimvox](https://github.com/tarpetos/mimvox)** | Copies my own voice, then reads any text with it in 70 languages | Install the app, press **Run setup** and add a recording. It needs about 13 GB of disk, and a graphics card with 8 GB of memory or an Apple Silicon Mac is recommended | [Usage guide](https://github.com/tarpetos/mimvox/blob/master/docs/usage.md) |
| **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | Reads text aloud and copies a voice on a normal computer, with no graphics card | Try the demo in a browser. Then run `uvx pocket-tts generate`, which needs [uv](https://docs.astral.sh/uv/), a tool for running Python programs | [Demo](https://kyutai.org/pocket-tts) |

**Copy only your own voice, or a voice whose owner has said yes.** Check the terms before paid work too. Mimvox is free for personal use and sells a license for paid work. VoiceStudio's app is free, but its default voice model is for noncommercial use.

### Videos from a prompt

These three make a whole video. The first two can work with a **coding agent**, a program such as Claude Code or Codex that writes and runs code for me.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | An agent writes a web page, and the tool turns it into a video | Use the [browser version](https://hyperframes.studio/agent) with a free account, or run `npx skills add heygen-com/hyperframes` | [Quickstart](https://hyperframes.heygen.com/quickstart), [examples](https://hyperframes.heygen.com/examples) |
| **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** | Plans the video, writes the script, makes the pictures and adds a voice and music | Download the Studio app, or open the code in a coding agent and describe the video | [Project site](https://openmontage.video/) |
| **[LumReels](https://github.com/lumtekvn/lumreels)** | Turns a short text into a video in one of 160+ styles, with an English or Vietnamese voice | Run the installer from the project page, then connect an AI model such as Claude, or a free one with Ollama, which runs models on my own computer | [Project page](https://github.com/lumtekvn/lumreels#readme) |

The command `npx skills add` needs Node.js. It gives my agent the tool's instructions, which are called a **skill**. After that I can ask for a video in plain words.

### Motion from code

The next three also use a coding agent. Each one makes something different.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[img2threejs](https://github.com/img2threejs/img2threejs)** | Builds a 3D model from one photo, ready to animate on a web page | Paste its setup prompt into the agent, then add a photo | [Install guide](https://github.com/img2threejs/img2threejs/blob/main/docs/INSTALL.md) |
| **[Explainer Video](https://github.com/doorlessai/explainer-video)** | Makes short explainers in the styles of popular YouTube channels | Run `npx skills add doorlessai/explainer-video`, then name a style from the gallery | [Style gallery](https://doorlessai.github.io/explainer-video/) |
| **[Text-to-Lottie](https://github.com/diffusionstudio/lottie)** | Makes small moving pictures for apps and websites | Run `npx skills add diffusionstudio/lottie`, then give the agent an SVG picture | [Prompt guide](https://github.com/diffusionstudio/lottie#prompt-guide) |

With Explainer Video, I'd change the style enough that nobody thinks a real channel made my video. Text-to-Lottie has had no update since July 25, so I'd check that it still works before using it in a product.

### Songs and sheet music

These three do very different jobs. One writes a song, one listens to a song, and one lets me build a song in code.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)** | Writes a whole song, with or without singing, from a short description | Install the desktop app. It needs about 13 GB of disk, and a graphics card with 8 GB of memory is enough | [Samples](https://ace-music.github.io/ACE-Music-V1-Flash/), [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md) |
| **[MuScriptor](https://github.com/muscriptor/muscriptor)** | Listens to a recording and writes the sheet music | Use the [web version](https://muscriptor.kyutai.org) and add a recording | [Paper](https://arxiv.org/abs/2607.08168) |
| **[Walzer](https://github.com/DominikScholz/walzer)** | Plays a song written in a few lines of JavaScript | Open the [browser editor](https://dominikscholz.github.io/walzer/), change a note and listen | [Language guide](https://github.com/DominikScholz/walzer/blob/main/docs/API.md) |

MuScriptor's model is for noncommercial use. Walzer is new, and its team says the language may still change.

### A first video with three tools

Three of these groups fit together well. To try that, I'd make one short video from a paragraph I've already written.

```mermaid
flowchart TD
    A["One paragraph"] --> B["Pocket TTS reads it aloud"]
    B --> C["The voice sets the length"]
    C --> D["HyperFrames makes the pictures"]
    C --> E["ACE Music makes a tune without singing"]
    D --> F["HyperFrames joins them into one short video"]
    E --> F
```

I'd make the voice first, because the pictures and the music have to match its length. Then I'd watch for wrong numbers and names on the screen. HyperFrames builds the video from code, so I could fix one word without making everything again.

## Web apps for agents

The tools above hand back a finished file. Letting an agent work in the same window as you is a different job.

### Browser tools with WebMCP

[WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser API. A site can describe a JavaScript function, declare the inputs it takes and make it available to an agent. The site's own code performs the action and updates the page.

Two entries in the [OpenAI WebMCP Challenge](https://openai.com/webmcp-challenge/) made this click for me.

- **[JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html)** lets the agent work with the active cell, selected text and the running Python session in a notebook. You can review a proposed edit right where the code runs.
- **[Aisle](https://devpost.com/software/aisle-ai-wedding-seating)** gives a host and an agent a shared wedding seating chart. The tools available to the agent change as you work. The action to finalize the chart appears only when everyone attending has a seat and all the rules are satisfied.

What would a tool that only reads the saved notebook miss? The code I've highlighted, my unsaved edit and the variables I just created. The browser is the one place all three meet.

I'd start with a tool that previews a replacement for the selection. Give it the cell ID and version number. If I edit the cell while the agent is thinking, ask for a fresh preview. Aisle suggests a second useful trick. Only offer actions that make sense in the current state, then check the rules again when the action runs.

### Website usability for agents with Ora

[Ora](https://ora.ai/) studies how agents discover and use web services. Its DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction), goes from scoring a real site to changing it and testing the result. The [course preview](https://www.youtube.com/watch?v=P63uTynf5kA) gives a quick tour.

Say I run a site that sells software plans. I'd start by scanning it on Ora's homepage. Then I'd try a task that depends on a page it flags, such as the pricing page. Ask an agent to find and select the cheapest plan that includes data export, then stop before purchase. Can it find the pricing page? Can it see which plan includes the feature? Can it select that plan? Each failure points to a different change in the site.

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

What I'd build first is the **decline** path. Open two conversations, start a command in one and switch tabs before the approval arrives. Use the thread and turn IDs to place the prompt and return the decision with the original request ID. The developer should be able to decline it in the right conversation. Because each request carries those IDs, I'd use App Server for an editor that handles several jobs at once.

## A toolkit for coding agents

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Gas Town and Beads</span>

Steve Yegge's [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) is a tour of what happens when you have more coding agents than you can comfortably follow in terminal tabs.

In [Gas Town](https://github.com/gastownhall/gastown), a coordinator called the Mayor assigns issues to workers and tracks groups of issues. A separate worker manages the merge queue. [Beads](https://beads.gascity.com/) is the issue tracker underneath. It remembers dependencies across sessions. You can use it on its own.

My favorite command in Beads' `bd` tool is `bd ready`. It answers a question I ask every time I come back to a half-finished project. What can I start right now?

### A Beads replay in four tasks

I tried Beads in two temporary projects. Each had four issues for a file upload. The client and server both needed an agreed API. The upload test needed both implementations.

I closed one issue at a time and recorded `bd ready --json` after each change. The [replay source](/chlog/december-2026/beads.js) contains the ready lists from both runs.

Press **Step** twice in the replay below. Switch to **Server first** to restart, then step twice again. Which job is ready now? What happens on the third step?

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

After the first step, two people could work in parallel. Finishing either implementation left only the other one ready. The test appeared after both were done. A fresh agent could see it was ready without reading either worker's conversation.

In this little project, **ten coding agents have exactly as much ready work as two** at the busiest point. The two branches set that limit. Before adding workers in Gas Town I'd look at how often `bd ready` shows unclaimed work while everyone is busy. If everyone waits on one decision, I'd put a person on that decision.

I'd also use a replay like this to teach dependencies. [Claude Code desktop](https://code.claude.com/docs/en/desktop#preview-your-app) has a browser preview where you can try the controls as you build. Ask it to make a small JavaScript demo with pause and step controls and an input you can change. In my replay the input changes which implementation finishes first. The dependency stays the same.

I'd check a new demo against lists recorded from the real tool before using it in a lesson. A convincing animation can teach a rule the real tool never followed.

### Comparing upload designs with Archify

Beads told me when I could start on the upload test. What should it check? Say the browser asks the server for a temporary upload URL, then sends a CSV directly to file storage. If I close the tab after getting the URL, will a background worker still try to import the missing file? That depends on who queues the import.

[Archify](https://github.com/tt-a1i/archify) is a skill for coding agents. The agent reads a design or a codebase and describes the components and connections in JSON. Archify checks that description and draws an interactive HTML diagram. In the [project's example](https://archify.si/cases/mco-runtime.architecture.html), click **Command Router** and follow the link to the Python code behind it.

I wrote two versions of the upload in JSON. In the first, the API queues the import when it issues the URL, so the worker would go looking for a file that never came. In the second, file storage queues it once the file arrives, so closing the tab early should leave no job. Both diagrams have the same five components. One arrow starts in a different place.

To try it, unzip `archify.zip` from [release 3.4.0](https://github.com/tt-a1i/archify/releases/tag/v3.4.0). Save [before.json](/chlog/december-2026/archify/before.json) and [after.json](/chlog/december-2026/archify/after.json) beside the extracted `archify` folder. Run this with Node.js 18 or newer.

```sh
node archify/bin/archify.mjs compare architecture before.json after.json upload.html --json
```

Open `upload.html` and switch between **Before**, **Delta** and **After**. Follow the arrow into the import queue. That comparison is the first result below. The other two are smaller edits I tried, each on a fresh copy of `before.json`.

- Moving the sender from the API to storage is the whole difference between the two designs. Archify reported **one changed connection**.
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

SeaweedFS accepts requests in the format Amazon S3 uses, so I'd point an existing S3 client at a test instance. Store the same screenshots twice, individually and as one archive per run. Measure bytes written and time to fetch one failed step. A fast archive upload is a poor bargain if a reviewer has to download the whole run to inspect one image.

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

The second proof now fails. Its claim says the first item must end up at the back. Returning `[1, 2]` unchanged leaves the 1 in front. Writing down what I actually wanted took more thought than the proof.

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

Then I'd ask two teammates who didn't help with that step to find an unblocked task, one with the usual board and one with the ready list. Time how long each takes to pick a task they can actually start. Give both tools the same corrected dependencies. Swap tools on a fresh set of issues. Does the list save time in both rounds?
