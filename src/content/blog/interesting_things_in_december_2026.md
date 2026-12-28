---
title: "Interesting Things in December 2026"
description: "Notes for this month: projects to open first, three ideas for using a decision model, and small tests for agent tools, slow jobs and proofs."
pubDate: "2026-12-02"
updatedDate: "2026-12-28"
author: "locchh"
tags: ["ai-agents", "tooling", "security", "openai", "2026"]
draft: false
---

Which of this month's projects would I open first? It depends on how much time I have.

- **One minute:** [CPUI](#cpui-draws-a-desktop-app-on-the-cpu), a toolkit for desktop apps. Its homepage has a demo you can type into.
- **Five minutes:** [Go Anything](#go-anything-replays-a-javascript-search), a tool for moving code to the Go language. Its homepage shows one small mistake and the fix.
- **An afternoon:** [Beads](#gas-town-and-beads-coordinate-coding-agents), a task list for coding agents, the AI programs that write and run code. You can try a [four-task replay](#a-beads-replay-in-four-tasks) in this post first.

If you build models that make predictions from tables, I'd also make time for [TabPFN](#how-tabpfn-scales-across-custom-datasets). It's a model that is already trained. You give it rows with known answers, and it predicts the answers for new rows without a new training run. It made me ask when I still need to train a model of my own.

The post starts with code: building a desktop app, moving code to another language and [proving that it's right](#machine-checked-proofs). Next come [models for tables, choices and documents](#models-for-data-and-code), with [three ideas](#three-ideas-for-using-jev) for a decision model. After that I look at what models and apps can do with [everyday sensors](#everyday-devices-as-sensors) and with [voice, video and music](#open-tools-for-voice-video-animation-and-music). The last part covers [web apps that agents can use](#web-apps-for-agents), [tools for coding agents](#a-toolkit-for-coding-agents) and the [backends](#backends-for-slow-jobs) behind slow jobs.

## Desktop interfaces and code ports

The first project here is a toolkit for building desktop apps. The next two help you move code to another language and check that it still works.

### <span id="cpui-draws-a-desktop-app-on-the-cpu">Window updates in CPUI</span>

[CPUI](https://cpui.io/) is a toolkit for building native desktop apps in Rust. The top of its homepage looks like a screenshot, but it's a working demo. Click the little window and type into it.

CPUI draws that window on the main processor instead of the graphics card. For things like file dialogs and the clipboard, it uses the operating system. A toolkit that draws its own window also has to handle text in every language, so I'd first check that I can select and copy a long line of Japanese.

The part that interests me most is its **immediate-mode** interface. You write one function that describes the whole window from the current data. CPUI runs it again on each update, and it can skip the work when nothing changes.

That makes some apps simpler to write. Take a log viewer with a filter. I'd keep the log and the filter in one Rust struct. On each update, the function finds the matching rows, shows them and counts them. There's no separate counter that I could forget to update when the filter changes.

The cost is speed. If the log has a million lines, the function could scan all of them every time I type a letter, and that could be painfully slow. So I'd time the filtering separately from the drawing, to see which one is slow.

### <span id="go-anything-replays-a-javascript-search">Search scores in Go Anything</span>

That kind of timing test works for any program. Suppose it finds one slow part. You can move only that part to another language and leave the rest alone. [Go Anything](https://go-anything.com/) helps you or your coding agent do this with Go. It works with JavaScript, Python, Java, PHP and other languages, and it can move a whole app too.

How do you know the new code still does the same thing? The tool records what the original returns for a set of inputs. Then it runs the same inputs through the Go version and compares the answers. The new version is called a **port**, and it's done only when every answer matches. The [repository](https://github.com/boracomet/go-anything) shows how to do this for a single function, a whole command-line app or a server.

Here's a real example. Fuse.js is a JavaScript library for fuzzy search, which finds a word even when you misspell it. It gives each result a score for how well it matches, and 0 is a perfect match. The Go Anything team moved that scoring code to Go, and their first version gave this:

```text
JavaScript    0.12011244339814311
First Go port 0.12011244339814313
```

Only the last digit is different, but the answers must match exactly, so this counts as a mistake. On the homepage, you can switch between **First port** and **After the fix** to see it.

This wasn't the only score with the problem. In the project's [December 3 run with Fuse.js](https://github.com/boracomet/go-anything/blob/main/demo/real-world/fuse-go/README.md), the first build matched 3,343 of 3,422 recorded cases. The other 79 scores had the same kind of tiny difference, because JavaScript and Go calculated powers in slightly different ways. The team changed that calculation, and then all 3,422 matched.

A score is only one step of a search, so the team also checked whole searches. They ran 180 searches over 435 strings. The corrected version and Fuse.js ranked the results in the same order every time.

That gives two different tests: the same scores, and the same order. By default, Go Anything asks for the same scores. For my own port, I would decide which one matters **before** starting. A search box might only promise the same top ten results. But if another service uses the scores, it depends on the exact numbers. A port can pass the order test and still fail the score test.

### Test inputs and speed in rust-anything

Both tests are only as good as their inputs. If no input shows the mistake, the two versions look the same. You can see this in [rust-anything](https://github.com/erkamyaman/rust-anything), a tool that helps you move code to Rust and checks it against the original. (Go Anything is itself a Go version of this tool.) The rust-anything [first port tutorial](https://github.com/erkamyaman/rust-anything/blob/main/docs/examples/first-port.md) includes a wrong version on purpose, with a bug you can find by eye.

The original TypeScript function checks whether a string **contains** an `@`. The first Rust version checks whether it **starts with** one. Test `plain` and `@ab`, and both versions give the same answers. Now try `a@b`. TypeScript says yes, and Rust says no.

Testing `plain` and `@ab` already runs every line of the original function, and it still misses the bug. What matters is finding the inputs that can tell the two versions apart.

Once the answers agree, is the port any faster? Not always. The rust-anything team measured this with a different function, one that works out where an animation curve is at a given moment, from the Three.js graphics library. In [that benchmark](https://github.com/erkamyaman/rust-anything/blob/main/website/content/three-rs-sweeps.json), JavaScript called the Rust version on one Apple M4. The team changed how many curves each call handled, and compared the two versions 15 times at each size. The last column shows the middle one of those 15 results.

| Curves in one call | Runs where Rust was faster | Time for Rust, middle result |
| --- | --- | --- |
| 1 | 0 of 15 | Almost five times as long as the original |
| 50 | 14 of 15 | About 10% less than the original |
| 600 | 15 of 15 | About 18% less than the original |

Rust did better when each call had more work to do. If I were porting an animation tool, I'd benchmark all the curves in one frame together. Calling from JavaScript into Rust for every curve could make the port slower than the original.

## Machine-checked proofs

Go Anything and rust-anything can only check the inputs they run, and `a@b` showed how one missing input can hide a bug. What would it take to check a claim about **every** input? It takes a proof, and a computer can check the proof for you.

### List reversal in Lean

[Lean](https://lean-lang.org/) is a programming language where you can also write such proofs. You write a claim precisely enough for a computer to check it. Checking matters more as AI makes proofs easier to produce. In [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf), the mathematician Terence Tao asks what happens to mathematical understanding when proofs become easy.

If AI can write the proof and Lean can check it, what's left for me to do? I tried a small example in Lean 4, with two claims about reversing a list of natural numbers. The first says that reversing the list twice gives back the original. The second says that reversing a list gives the same result as reversing everything after the first item, then adding the first item at the end.

```lean
def flipList (xs : List Nat) := xs.reverse

theorem twice (xs : List Nat) :
    flipList (flipList xs) = xs := by
  simp [flipList]

theorem headGoesLast (x : Nat) (xs : List Nat) :
    flipList (x :: xs) = flipList xs ++ [x] := by
  simp [flipList]
```

In both proofs, `simp` asks Lean to simplify the two sides until they match. Lean accepted them. But the first claim is weaker than it looks. Open [the example in Lean's playground](https://live.lean-lang.org/#code=def%20flipList%20%28xs%20%3A%20List%20Nat%29%20%3A%3D%20xs.reverse%0A%0Atheorem%20twice%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28flipList%20xs%29%20%3D%20xs%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A%0Atheorem%20headGoesLast%20%28x%20%3A%20Nat%29%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28x%20%3A%3A%20xs%29%20%3D%20flipList%20xs%20%2B%2B%20%5Bx%5D%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A) and replace `xs.reverse` on the first line with `xs`. Now the function returns its input unchanged. The first proof still passes, because doing nothing twice also gives back the original.

The second proof fails, as it should. It says the first item must end up at the back, and returning `[1, 2]` unchanged leaves the 1 in front. So what was left for me was choosing the right claim. Writing down what I actually wanted took more thought than the proof.

### Proofs and compilation in Rattle

Lean checked a small function on its own. A real program also has to be compiled, which means translated into something the computer can run. Does the proven claim still hold after that step?

[Anthropic's Rattle](https://github.com/anthropics/rattle/tree/main) is an experimental language that works on this. The team warns against using it in production. Its syntax looks like Rust. Each function declares what its callers must guarantee and what it promises in return. The project aims to carry those guarantees through compilation down to the executable.

The vector access example in the README shows why that's useful. A vector is a list of values, and reading past its end is a bug. In the example, the caller proves that the position is in range, so the function can skip that check while the program runs.

You still have to trust some of the steps. The proof starts at an intermediate form of the program inside the compiler, so nothing proves the first translation from source code into that form.

You also have to ask for the right promise. Suppose I used Rattle for a program that decodes messages. The proof can show that it never reads past the end of a message. But what if a message arrives incomplete? Unless I also ask for a length check, the program could return half a message as if it were whole. The compiler preserves a weak promise just as faithfully as the right one.

So a proof can cover every input, which recorded examples can't. It covers only the claim I wrote down, and only as far as I trust the steps around it.

## <span id="models-for-data-and-code">Models for tables, choices and documents</span>

With ports and proofs, an answer is right or wrong, and a computer can check it. The next tools are models. They make predictions, and no computer can tell me on the spot whether a prediction is right, so I need my own way to check what comes back. Which model I'd use depends on what I'm starting with: a table, a list of choices or a pile of documents.

### <span id="how-tabpfn-scales-across-custom-datasets">Predicting from a table with TabPFN</span>

I'll start with the table. TabPFN is a model for tables that is already trained. Give it rows with known answers, such as past deliveries and how long each one took, and it predicts the answer for a new row. So when would I use it instead of training my own model?

I think it helps most when I'd otherwise have to train many models. Here's an example of my own. Imagine my delivery software serves a hundred shops. One shop records the carrier, route and parcel weight. Another has a warehouse code, dispatch hour and delivery zone. Both want to predict how long a parcel will take. Do I want to run a hundred model training pipelines?

There are **two different scaling problems** here. The first is one very big table. TabPFN 3.5, the newest version you can download, takes up to a million rows. [TabPFN-4](https://docs.priorlabs.ai/changelog/tabpfn-4), released on December 1, takes up to ten million, but for now it only runs on the servers of Prior Labs, the company behind it. For a table too big for one machine, a conventional model like XGBoost, which combines many small decision trees, can [spread training across machines](https://xgboost.readthedocs.io/en/latest/tutorials/dask.html). The second is the cost of taking on the *next table*, and that's my problem. Each new shop has different columns and only a little history.

XGBoost helps less with the second one. I can reuse the training code across shops. But if each shop has its own table, I still fit a model per shop and have to refresh and check each one. I could pool the rows if the shops agreed on what the fields meant and could share data. That's a much bigger ask than having each shop send its own spreadsheet.

[TabPFN](https://github.com/PriorLabs/tabpfn) reuses something else: the trained model itself. During [pretraining on synthetic tables](https://docs.priorlabs.ai/overview), it learned to predict missing answers from examples. So I give it one shop's completed deliveries and the details of new parcels, and it predicts from those. This is called **in-context learning**. For the next shop I change the examples, and the model's **weights**, the numbers it learned in training, stay the same.

This could be a product. Let a shop choose the column to predict and bring its own history. The shop can get a first prediction before anyone builds a training pipeline just for it. **The expensive step, pretraining, happens once, and every shop can reuse it.** Three questions are still open. Does each shop's data support the prediction? What does each prediction cost? And does the license allow a paid service?

To answer the first question, I'd compare TabPFN with XGBoost and with a plain median guess, and report each shop separately.

1. Pick a past month as the test month. Its first day is the cutoff. Use only deliveries completed before it as examples, with fields known at dispatch. Test on every parcel dispatched during that month, even those delivered after it ended. Otherwise the longest deliveries disappear from the test.
2. Use the **regression** calls from [Prior Labs' notebook](https://colab.research.google.com/github/PriorLabs/TabPFN/blob/main/examples/notebooks/TabPFN_Demo_Local.ipynb) with the time split above. Regression here means predicting a number. Fit the regressor with the earlier rows and their delivery times in hours. For TabPFN, `fit` prepares the examples and leaves the pretrained weights alone. Predict the held-out rows in one batch.
3. Compare TabPFN with a separately fitted XGBoost model and a simple baseline that predicts the shop's median delivery time from before the test month for every parcel. On the same test parcels, measure each model's average absolute error in hours. Report it per shop so a busy shop can't hide poor results at a smaller one.
4. Where shops can share data, try a pooled XGBoost model too. For this comparison, fit both pooled and per-shop XGBoost on only the columns those shops share, with the same cutoff and test parcels. Does the extra history help a new shop enough to justify agreeing on a common format?

This test predicts a number of hours. If a shop only wants a late delivery warning, that's **classification**. Use the classifier with late or on-time labels and count missed delays and false alarms separately.

The second question is cost. By default, TabPFN goes back through the example rows, its **context**, each time it predicts, and that takes computing time. The [project's performance notes](https://github.com/PriorLabs/TabPFN#usage-tips) explain how batching or caching can avoid repeated work. I'd keep each shop's examples and cache separate and refresh them as outcomes arrive.

More rows take more time, so I'd check that they earn it by testing **how many rows go into context**. Once the shop with route data has enough history, try the last 500 deliveries completed before the cutoff, then the last 2,000. Keep the test month fixed. Did the extra examples improve estimates for rare routes? Did they bring back old delivery times from before a carrier change?

The cost also depends on how often the shop needs an answer. For a dashboard refreshed once a day, I'd try a batch. For a forecast at each dispatch, I'd time single requests too, because a small XGBoost model may be cheaper to serve.

So for each shop I'd write down three numbers for TabPFN and for XGBoost. The first is the average error, next to the error of the shop's **median baseline**. The second is what a **thousand predictions** cost at that shop's expected volume, including cache refreshes or retraining. The third is the time from getting the shop's data to a first result, because a quick start is the reason I'd try TabPFN at all.

Those numbers could favor different systems. I could start each shop on TabPFN and keep a dedicated XGBoost model only where this test shows it winning and the shop has enough traffic to justify it.

That leaves the last question, the license. Before using it for real work, I'd check the [weight licenses](https://github.com/PriorLabs/TabPFN#license). The Python code is Apache 2.0. A company can test the standard TabPFN 3.5 weights, but it can't use them for commercial or production work. So a paid service would need a commercial license, an agreement to use Prior Labs' servers, or the older TabPFN-2 weights, which have a more open license.

### Three ideas for using Jev

TabPFN needs a table of examples. Sometimes I have no table, only a list of possible answers. [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a model made for that kind of decision. Prior Labs [draws the line the same way](https://docs.priorlabs.ai/compare/tabpfn-vs-jev): TabPFN for a table with known answers, Jev for text and a fixed list of answers. You call Jev over the internet with an API key. It can choose from a list, answer yes or no, give a score or find something in an image. Here I only need the first kind. I give it a question and a fixed list of choices, and it returns a probability for each choice.

[In September](/chlog/blog/interesting_things_in_september_2026/) I was interested in how quickly models like Jev could make a decision. This time I'm asking where in a program that decision belongs. I have three ideas, and I haven't built any of them yet. The first is what Jev is made for, and the other two are my own. In each one, exact rules do what they can and Jev gets the question that's left.

| Idea | What the exact rules do | What Jev decides |
| --- | --- | --- |
| **General classifier** | Ordinary code collects the text and applies my cutoff, the lowest probability I'll accept | Which label from my list fits |
| **Parser helper** | A **parser**, which works out how a text is structured, reads the text its rules cover | What the text the parser can't read means |
| **Hybrid language** | The compiler checks that every choice is handled | Which branch to run |

Each idea puts Jev deeper inside the program, so I'll take them in this order.

#### Jev as a general classifier

I first thought of Jev as a **bug classifier**. A test fails and I ask whether the cause is a bad test setup, a product bug or too little evidence to tell. Then I noticed that nothing in that question is special to tests. If I can write the list, I can swap in something else to sort. That's what Jev is made for. TypeSafe's [own first example](https://pypi.org/project/typesafe-sdk/) sorts a support ticket.

| What I give Jev | Choices I write |
| --- | --- |
| A failed test and its log | Bad test setup, product bug, too little evidence |
| A customer message | Refund, bug, question, none of these |
| A pull request description | Feature, fix, cleanup, none of these |
| A line from a server log | Needs a person now, can wait, too little evidence |

Every list has a way out, such as "none of these" or "too little evidence". Without one, Jev can only choose between answers that may all be wrong. [TypeSafe's guide](https://github.com/typesafe-ai/skills/blob/main/skills/typesafe-ai/SKILL.md) says a separate yes or no question, such as "does any of these fit?", usually works even better.

From row to row, only the text and the list change. The steps stay the same each time.

```mermaid
flowchart TD
    A["Anything I can describe in text"] --> B{"Jev: which choice fits?"}
    L["My list of choices"] --> B
    B -->|"One passes my cutoff"| C["Use that label"]
    B -->|"None does, or a way out wins"| D["Ask a person"]
```

A label can pass my cutoff and still be wrong. So before trusting a new list, I'd have a person label a hundred real examples and compare. I'd look at each label separately, because some mistakes cost more than others. Calling a cleanup a feature costs little. Calling a product bug a bad test setup could hide it for months.

#### Jev as a parser helper

The classifier gives one label to a whole piece of text. Some programs need to know how the pieces of a text fit together, and that is the job of a **parser**. Could Jev help there too?

Take a ticket filter like `status = open AND age > 7`, with age in days. I write the **grammar**, the rules for what counts as a valid filter, and a tool generates the parser. The **lexer** part cuts the text into labeled pieces called tokens, such as a field name or a number. The rest fits those tokens to the rules.

That works until people type something the rules don't cover. One person writes `status = open`, which is fine. Another writes `status = pending`, a word my grammar doesn't know, and a third asks for `older than 7 days`. I can add a rule for every phrase I think of. Someone will type the next one.

So I'd let Jev help only where the grammar gets stuck. This is my own proposal and no parser I mention here does it. **Where Jev fits depends on which direction the parser works in.** Two common tools work in opposite directions.

- **[ANTLR](https://www.antlr.org/) works top-down.** It starts with the rule it wants, such as "a filter goes here", reads ahead and picks which kind of filter to expect.
- **[Tree-sitter](https://tree-sitter.github.io/tree-sitter/) works bottom-up.** It starts with the tokens and joins them into bigger and bigger pieces until they make a filter.

Here's what would happen if both of them got `older than 7 days`. Compare the question Jev gets on each side.

```mermaid
flowchart TD
    A["older than 7 days"] --> B["ANTLR: I need a filter, but no kind of filter fits"]
    A --> C["Tree-sitter: I have a 7 and some words I can't join"]
    B --> D{"Jev: which kind of filter should I expect?"}
    C --> E{"Jev: what do these pieces make together?"}
    D -->|"Older-than filter"| F["Rewrite it as age > 7 and parse again"]
    E -->|"Older-than filter"| F
    F -->|"Fits"| G["Show the finished filter"]
    F -->|"Does not fit"| H["Ask the user"]
    D -->|"Unsure"| H
    E -->|"Unsure"| H
```

Both can reach the same filter. ANTLR asks Jev for a **prediction** about what comes next. Tree-sitter asks for a **label** on what it already has. In either case ordinary code copies the 7 and checks the unit.

A phrase that fits no rule is one place where a parser gets stuck. There are two others, and the two tools differ in all three.

| Where it gets stuck | Jev in ANTLR, top-down | Jev in Tree-sitter, bottom-up |
| --- | --- | --- |
| **A word is unknown**, like `pending` | By default the lexer runs without knowing the current rule. If I call Jev there, it chooses from every status word and field name, or none of these | The lexer [only tries tokens that are valid at that spot](https://tree-sitter.github.io/tree-sitter/creating-parsers/3-writing-the-grammar.html), so after `status =` Jev chooses from the status words, or none of these |
| **No rule fits** | Jev picks a rule inside a [custom error strategy](https://github.com/antlr/antlr4/blob/master/runtime/Java/src/org/antlr/v4/runtime/ANTLRErrorStrategy.java), the code ANTLR calls when it can't choose a path | Jev labels the [`ERROR` node](https://tree-sitter.github.io/tree-sitter/using-parsers/queries/1-syntax.html) that Tree-sitter leaves around text it doesn't recognize |
| **Two readings fit**. If I add rules for phrases like `open last week`, it could mean opened last week or still open last week | ANTLR [takes the first one listed](https://github.com/antlr/antlr4/blob/master/doc/predicates.md), so Jev would have to choose before that | Tree-sitter can [follow both](https://tree-sitter.github.io/tree-sitter/creating-parsers/2-the-grammar-dsl.html) and rank them at the end, so Jev could compare finished readings |

In each case, Jev's choice fills the gap. It might read `pending` as `open`, for example. Of all these cases, I'd try the `ERROR` node first. The parser has already finished, so I can add Jev afterward without changing it. Comparing two finished readings interests me more, but I'd expect to have to change Tree-sitter itself.

In all three, Jev gets a question only when the rules can't settle on one answer. Many questions should never reach it. Here's one from reading code, another job for a parser. It looks hard but isn't. How many tests does this JavaScript file skip?

```js
// test.skip("old import", () => {})
test.skip("handles a blank row", () => {})
const note = 'test.skip("example")'
```

A text search finds `test.skip` three times. I ran Tree-sitter's JavaScript parser and found one function call, which it labels `call_expression`. The other two matches live in a comment and a string. So the file skips one test, and the rules settle that with no model at all. You can check it in [Tree-sitter's playground](https://tree-sitter.github.io/tree-sitter/7-playground.html). Choose JavaScript and paste the three lines.

Back in the ticket filter, grouping the conditions is another job for the rules. Suppose my grammar also accepts the single words `urgent`, `open` and `old`, and someone types `urgent OR open AND old`. For an urgent ticket that isn't old, `urgent OR (open AND old)` matches while `(urgent OR open) AND old` fails. The grammar should group those conditions the same way for every user, so this question never goes to Jev. People can learn that rule and add brackets when they mean something else. The phrase `open last week` is different. Brackets don't help there, so a rule could pick the wrong reading without anyone noticing. That question can go to Jev, and if it isn't sure, I'd ask the person.

Is Jev worth adding for the questions that are left? Matching many phrasings to a fixed list of meanings is known as **intent classification**, and a plain list of synonyms might be enough. To find out, I'd collect filters people really typed and have someone write down what each one meant. Then I'd run the synonym list, Jev in ANTLR and Jev in Tree-sitter on the same filters. I'd count **wrong filters** separately from rejected ones. A rejected filter is annoying. A wrong one quietly hides tickets.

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

Two of these branches are ways out. `none` means Jev thinks the message is something else. `unsure` means no choice passed the cutoff, which the programmer sets.

Two parts of the language share the work. Before the program runs, the **compiler** checks that every choice has a branch, and that there is an `unsure` branch. While it runs, the **interpreter** asks Jev whenever it reaches a `decide`. Every other line follows exact rules.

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

Keeping these decisions in `decide` could also help when a large language model (LLM) writes the code. The large model could write the program once. Jev would make the narrow decisions each time it runs, and a reviewer could find every one of them by searching for `decide`.

Why not just call Jev from a library? For one program, I would. A new keyword has to earn its place by catching mistakes a library lets through, such as a forgotten `unsure` branch. I'd test that first. Take twenty small programs that call a model through a library and count how many never handle an unsure answer. If almost all of them handle it, I don't need a new language.

### Document updates in RAG, CAG and KAG

Jev needs a short list of choices. Many questions have no such list, and the answer sits somewhere in a pile of documents. For those I'd use a large language model that can read the documents. A [LinkedIn post comparing three approaches](https://www.linkedin.com/posts/%F0%9D%97%A5%F0%9D%97%94%F0%9D%97%9A-%F0%9D%98%83%F0%9D%98%80-%F0%9D%97%96%F0%9D%97%94%F0%9D%97%9A-%F0%9D%98%83%F0%9D%98%80-%F0%9D%97%9E%F0%9D%97%94%F0%9D%97%9A-every-knowledge-share-7532133490025316354-om62/) made me go back to the papers. Each approach gets documents to a model in a different way. Say a developer asks, “Who approves a change to this service?” Here's when I'd try each one.

- **[Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401)** searches for relevant passages as the question comes in. I'd try it first for a large collection of team handbooks.
- **[Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605)** loads the material in advance and reuses the model's saved calculations across questions. I'd try it with one short, stable release manual that the model can read all at once.
- **[Knowledge-augmented generation (KAG)](https://arxiv.org/abs/2409.13731)** connects a graph of facts to the source passages. I'd try it when the answer requires following the service to its owning team and then to that team's approval policy.

The difference shows when a fact changes. The approver depends on which team owns the service. Suppose the handbooks, the manual and the graph all name that team, and then the service moves to another one. What needs updating before the next developer gets the right answer? I'd update the passage in the search index for RAG, rebuild the saved context for CAG and update the ownership link and supporting text for KAG. Then I'd ask the same question again and check that the new team comes back.

In all three, the fact has to be updated in the copy the model reads. If the company already keeps an ownership register, there's a fourth option I'd try first. Look up the team by service ID, then give the language model that team's policy to explain. That way a transfer only has to change one record. The best place for a fact can be the one its owner already updates.

## Everyday devices as sensors

A table or a document is something I prepare in advance. A phone or a Wi-Fi router can pick up what's happening right now, and a model could use that too. Here are four ideas, starting with one phone.

### Movement from one phone

The sensors are already in your phone. [phyphox](https://phyphox.org/) is a free app from RWTH Aachen University that uses them for physics experiments. It can measure things like motion, sound and magnetic field.

Those values don't have to stay on the phone. With remote access turned on, a computer on the same network can ask the app for its latest values. The app warns you to do this only on a trusted network.

**What if a small script passed those values to ChatGPT or Claude?** The script would do the math, and the model would say what the numbers mean. Here's the idea with three movements. The values are made up.

![Three made-up motion readings over two seconds, each with what a model could say. A tap is one short spike, "One quick tap." A shake goes up and down many times, "Someone is shaking it." A drop falls to zero for 0.4 seconds and then spikes, "It fell about 80 cm."](./interesting-things-in-december-2026/phone-sensors.svg)

The drop shows how the two share the work. A phone lying still feels gravity. While it falls it feels almost none, so the line drops. The script measures how long that lasts and works out how far the phone fell. The model puts that into words.

A model doesn't have to work from numbers alone. [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) can also take sound and video directly, so I could give it a recording along with the numbers. I haven't built any of this. Here's what else I'd try:

- **Machines.** Is the washing machine shaking more than usual?
- **Dice.** Can it guess the number from the sound and movement of the roll?
- **Lips.** Can it tell what I'm saying in a video with no sound? This one needs only the camera.

### Earthquakes from many phones

In all of these, one phone is enough. An earthquake is different, because one phone can't be sure it isn't a passing truck. Many phones together can check.

[Android's earthquake alerts](https://www.science.org/doi/10.1126/science.ads4779) use this idea, and so does [MyShake](https://arxiv.org/abs/1909.08136) from UC Berkeley. Each phone notices shaking by itself. A server then checks whether other phones nearby felt it too.

![Two maps of the same phones. When one phone feels shaking, the answer is "Probably a passing truck." When many phones around one point feel it, the answer is "Probably an earthquake."](./interesting-things-in-december-2026/many-phones.svg)

**The answer comes from comparing the phones.** I'd try a small version with phyphox on three phones at home. Could it tell a slammed door from someone walking past? All three phones might feel the door, and only the nearest one the footsteps.

### Sound from a silent video

Those phones feel shaking with a motion sensor. A phone's camera can pick it up too, because it reads each picture one line at a time. Sound is a vibration, so if a loudspeaker on the same table shakes the camera's movable lens during that time, each line lands in a slightly different place.

[Side Eye](https://arxiv.org/abs/2301.10056), a research project, used those tiny shifts to recognize spoken digits played by a loudspeaker. The camera only needed to film a ceiling.

![With no sound, straight lines in the picture stay straight. When sound plays, the lines bend. Reading the bend from top to bottom gives part of the sound.](./interesting-things-in-december-2026/silent-video.svg)

This is a privacy lesson too. Removing the sound from a video may not remove all of it.

### Body poses from Wi-Fi

The last idea works without a phone. Wi-Fi fills a room with radio waves, and people change those waves when they move. [Researchers trained a model](https://arxiv.org/abs/2301.00250) to turn the changes into body poses. It learned from video and Wi-Fi together. After that, it needed only the Wi-Fi.

![Three made-up Wi-Fi signals. A flat signal means nobody is there. A signal that goes up and down means someone is walking. A signal that moves to a new level means someone raised both arms.](./interesting-things-in-december-2026/wifi-pose.svg)

The model has a limit. It did worse in a room layout it hadn't seen before, so your own room would be a real test. To try Wi-Fi sensing at home, I'd look at [RuView](https://github.com/ruvnet/RuView), an open-source project that uses small Wi-Fi boards to detect people, movement and breathing. Its README says that body poses from a single board don't work well yet.

**In all four ideas, the signal was already there. Someone had to find a way to read it.** I'd start with phyphox, because it needs only a phone and a laptop.

## Open tools for voice, video, animation and music

The sensors in the last section turn the real world into signals a program can read. Most of the tools here go the other way. I give them some text, and they give back a voice, a video, a moving picture or a song.

**Open** here means that the code is public. Some of the tools still limit paid use. There are a lot of open tools, so I'll first show where the tools are, then pick three from each group. I read the page of every project in the tables below on December 27. I haven't installed any of them yet, so these are notes on what to try and how to start.

### Where the tools are

I searched GitHub for public projects that started since December 27, 2025 and have at least 1,000 stars. A **star** is a bookmark that a GitHub user gives a project. I kept the 249 that make or edit voice, video, animation, music or sound. Music players, downloaders and lists of prompts are out. I sorted the tools by hand, and some could fit in two groups.

![A dot chart of 249 projects by number of GitHub stars. Video has 118 tools, animation has 64, voice has 46, and music and sound has 21. Most have fewer than 5,000 stars. HyperFrames and VoiceStudio have more than 100,000. ACE Music leads music with about 8,300.](./interesting-things-in-december-2026/creative-tools.svg)

**Video has almost half of the tools. Music and sound has the fewest, and none of them has reached 10,000 stars.** In every group, most projects have fewer than 5,000.

Stars show attention. They don't show that a tool works well. So I didn't choose by stars alone. From each group I took the one with the most stars, then two that work in a different way.

### Voices from text

I'll start with voice. All three tools can copy a voice, and the third is the easiest to try.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Copies a voice, reads text aloud, dubs videos and types what I say | Install the desktop app | [Windows guide](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/windows.md) |
| **[Mimvox](https://github.com/tarpetos/mimvox)** | Copies my own voice, then reads any text with it in 70 languages | Install the app, press **Run setup** and add a recording. It needs about 13 GB of disk, and a graphics card with 8 GB of memory or an Apple Silicon Mac is recommended | [Usage guide](https://github.com/tarpetos/mimvox/blob/master/docs/usage.md) |
| **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | Reads text aloud and copies a voice on a normal computer, with no graphics card | Try the demo in a browser. Then run `uvx pocket-tts generate`, which needs [uv](https://docs.astral.sh/uv/), a tool for running Python programs | [Demo](https://kyutai.org/pocket-tts) |

Because all three can copy a voice, permission matters. **Copy only your own voice, or a voice whose owner has said yes.** Check the terms before paid work too. Mimvox is free for personal use and sells a license for paid work. VoiceStudio's app is free, but its default voice model is for noncommercial use. Pocket TTS has a list of prohibited uses.

### Videos from a prompt

A voice is often one part of a video. The next three tools make the whole video. All three can work with a **coding agent**, such as Claude Code or Codex.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | An agent writes a web page, and the tool turns it into a video | Use the [browser version](https://hyperframes.studio/agent) with a free account, or run `npx skills add heygen-com/hyperframes` | [Quickstart](https://hyperframes.heygen.com/quickstart), [examples](https://hyperframes.heygen.com/examples) |
| **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** | Plans the video, writes the script, makes the pictures and adds a voice and music | Download the Studio app, or open the code in a coding agent and describe the video | [Project site](https://openmontage.video/) |
| **[LumReels](https://github.com/lumtekvn/lumreels)** | Turns a short text into a video in one of 160+ styles, with an English or Vietnamese voice | Run the installer from the project page, then connect an AI model such as Claude, or a free one with Ollama, which runs models on my own computer | [Project page](https://github.com/lumtekvn/lumreels#readme) |

HyperFrames can start with the command `npx skills add`, and so can some of the tools below. The command needs Node.js. It gives my agent the tool's instructions, which are called a **skill**. After that I can ask for a video in plain words.

### Motion from code

The next three are from the animation group, and they also use a coding agent. Each one makes something different: a 3D model, a short explainer or a small moving picture.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[img2threejs](https://github.com/img2threejs/img2threejs)** | Builds a 3D model from one photo, ready to animate on a web page | On macOS or Linux, paste its setup prompt into the agent, then add a photo | [Install guide](https://github.com/img2threejs/img2threejs/blob/main/docs/INSTALL.md) |
| **[Explainer Video](https://github.com/doorlessai/explainer-video)** | Makes short explainers in the styles of popular YouTube channels | Run `npx skills add doorlessai/explainer-video`, then name a style from the gallery | [Style gallery](https://doorlessai.github.io/explainer-video/) |
| **[Text-to-Lottie](https://github.com/diffusionstudio/lottie)** | Makes small moving pictures for apps and websites | Run `npx skills add diffusionstudio/lottie`, then describe the animation. Adding an SVG picture gives better results | [Prompt guide](https://github.com/diffusionstudio/lottie#prompt-guide) |

Two of these need some care. With Explainer Video, I'd change the style enough that nobody thinks a real channel made my video. Text-to-Lottie has had no update since July 25, so I'd check that it still works before using it in a product.

### Songs and sheet music

Music and sound is the smallest group in the chart, and the three I picked do very different jobs. One writes a song, one listens to a song, and one lets me build a song in code.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)** | Writes a whole song, with or without singing, from a short description | Install the desktop app. It needs about 13 GB of disk, and a graphics card with 8 GB of memory is enough | [Samples](https://ace-music.github.io/ACE-Music-V1-Flash/), [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md) |
| **[MuScriptor](https://github.com/muscriptor/muscriptor)** | Listens to a recording and writes the sheet music | Use the [web version](https://muscriptor.kyutai.org) and add a recording | [Paper](https://arxiv.org/abs/2607.08168) |
| **[Walzer](https://github.com/DominikScholz/walzer)** | Plays a song written in a few lines of JavaScript, in the browser or inside your own app | Open the [browser editor](https://dominikscholz.github.io/walzer/), change a note and listen | [Language guide](https://github.com/DominikScholz/walzer/blob/main/docs/API.md) |

Some notes before using them. MuScriptor's model is for noncommercial use. ACE Music's [license](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE) allows paid work, but you need a separate one once your yearly revenue passes $500,000, or if you sell music generation as a service. Walzer is new, and its team says the language may still change.

### A first video with three tools

Three of the groups also work together. To try that, I'd make one short video from a paragraph I've already written. I'd use one tool for the voice, one for the pictures and one for the music.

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

With the tools above, I ask for something and get back a finished file. What changes when an agent uses an app itself? The next three projects look at that from three sides: what a page offers the agent, whether the agent can find it, and how the agent asks me for permission.

### Browser tools with WebMCP

An agent needs to know what a page can do. [WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser API for that. A site can describe a JavaScript function, declare the inputs it takes and make it available to an agent. The site's own code performs the action and updates the page.

Two entries in the [OpenAI WebMCP Challenge](https://openai.com/webmcp-challenge/) show what this looks like. The first one uses a notebook, a page made of blocks of code called **cells**.

- **[JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html)** lets the agent work with the active cell, selected text and the running Python session in a notebook. You can review a proposed edit right where the code runs.
- **[Aisle](https://devpost.com/software/aisle-ai-wedding-seating)** gives a host and an agent a shared wedding seating chart. The tools available to the agent change as you work. The action to finalize the chart appears only when everyone attending has a seat and all the rules are satisfied.

Why does this have to happen in the browser? Take the notebook. A tool that only reads the saved file would miss the code I've highlighted, my unsaved edit and the variables I just created. The browser is the one place all three meet.

But the page can change while the agent is thinking. So I'd start with a tool that only previews a replacement for the selection. Give the tool the cell's ID and version number. If I edit the cell in the meantime, ask for a fresh preview. Aisle suggests a second way to stay safe. Only offer actions that make sense in the current state, then check the rules again when the action runs.

### Website usability for agents with Ora

WebMCP helps once the agent is on the right page. Can the agent find that page and use it? [Ora](https://ora.ai/) studies how agents discover and use web services. Its DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction), goes from scoring a real site to changing it and testing the result. The [course preview](https://www.youtube.com/watch?v=P63uTynf5kA) gives a quick tour.

I'd follow the same steps on my own site. Say it sells software plans. I'd start by scanning it on Ora's homepage. Then I'd try a task that depends on a page it flags, such as the pricing page. Ask an agent to find and select the cheapest plan that includes data export, then stop before purchase. Can it find the pricing page? Can it see which plan includes the feature? Can it select that plan? Each failure points to a different change in the site.

To see which failure it is, run the task again with the pricing page already open. If that fixes it, I'd work on discovery. If the agent can't tell which plan includes data export, I'd rewrite the plan comparison. If it names the right plan and still selects the wrong one, I'd inspect the labels on the purchase controls. One run can be luck, so keep the model and account the same and repeat both runs several times. If the same gap keeps appearing, I have a change to try on the site itself.

### Command approval in Codex App Server

In the Ora test, the agent works on a site that already exists. You can also build your own app around an agent. [Codex App Server](https://learn.chatgpt.com/docs/app-server) is the interface for building a custom Codex client. For example, a browser-based editor can start a conversation, stream progress into a panel and ask the developer to approve a command.

The approval is the most useful part, because the agent has to stop and wait for a person. Here's one possible run with command approval enabled. A **turn** is one request to Codex, and a **thread** is the whole conversation.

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

In the protocol, that request is called `item/commandExecution/requestApproval`. The developer needs enough information to answer it. If the request includes them, I'd put the proposed command and its working directory together in the approval panel, because the same command can do very different things in two folders.

The developer also needs a safe way to say no, so I'd build the **decline** path first. To test it, open two conversations, start a command in one and switch tabs before the approval arrives. Use the thread and turn IDs to show the prompt in the right conversation, and return the decision with the original request ID. Then decline it and check that the command didn't run. Because each request carries those IDs, I'd use App Server for an editor that handles several jobs at once.

## A toolkit for coding agents

An editor like that can keep several jobs apart. It doesn't say which job should come next. That's the first question for a team with many agents.

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Gas Town and Beads</span>

Steve Yegge's [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) is a tour of what happens when you have more coding agents than you can comfortably follow in terminal tabs.

[Gas Town](https://github.com/gastownhall/gastown) is the tool he describes there. It coordinates many coding agents and keeps track of their work, even when an agent restarts. Underneath it is [Beads](https://beads.gascity.com/), an issue tracker for coding agents that remembers dependencies across sessions. In Beads, each task is called an **issue**. A **dependency** means that one task has to wait for another. In Gas Town, a coordinator called the Mayor assigns issues to workers and tracks groups of issues. A separate worker manages the merge queue, the finished changes waiting to be combined. The team now recommends running Gas Town as part of its newer tool, [Gas City](https://github.com/gastownhall/gascity). You can also use Beads on its own.

My favorite command in Beads' `bd` tool is `bd ready`. It uses those dependencies to answer a question I ask every time I come back to a half-finished project. What can I start right now?

### A Beads replay in four tasks

To see how `bd ready` works, I tried Beads in two temporary projects. Each had the same four issues for a file upload: agree on the API, build the client, build the server and test the upload. The client and server both needed the agreed API. The upload test needed both implementations.

I closed one issue at a time and recorded `bd ready --json` after each change. In one project I finished the client first, and in the other the server. The [replay source](/chlog/december-2026/beads.js) contains the ready lists from both runs.

The replay below shows those lists, so you see only what the real tool did. Press **Step** twice. Switch to **Server first** to restart, then step twice again. Which job is ready now? What happens on the third step?

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

After the first step, two people could work in parallel. Finishing either implementation left only the other one ready. The test appeared after both were done. A fresh agent could see it was ready without reading either worker's conversation.

At most two jobs were ready at once. So in this little project, **ten coding agents have exactly as much ready work as two**. Before adding workers in Gas Town I'd look at how often `bd ready` shows unclaimed work while everyone is busy. If everyone waits on one decision, I'd put a person on that decision.

You can make a replay like this for your own project with a coding agent. [Claude Code desktop](https://code.claude.com/docs/en/desktop#preview-your-app) has a browser preview where you can try the controls as you build. Record the lists from the real tool first, because a convincing animation can teach a rule the tool never followed.

### Comparing upload designs with Archify

Beads told me when I could start on the upload test. What should the test check? Say the browser asks the server for a temporary upload URL, then sends a CSV directly to file storage. If I close the tab after getting the URL, will a background worker, the program that imports files later, still try to import the missing one? That depends on who queues the import.

A diagram can show the two possible answers side by side. [Archify](https://github.com/tt-a1i/archify) is a skill for coding agents that turns an idea, a document or a codebase into an interactive diagram. It draws ten kinds, such as sequence, timeline and architecture diagrams. It can also compare two versions of an architecture diagram, which is what I need here. The agent describes the diagram in JSON. Archify checks that description and draws an HTML page. In the [project's example](https://archify.si/cases/mco-runtime.architecture.html), click **Command Router** and follow the link to the Python code behind it.

I wrote both versions of the upload in JSON. In the first, the server's upload API queues the import when it issues the URL, so the worker would go looking for a file that never came. In the second, file storage queues it once the file arrives, so closing the tab early should leave no job. Both diagrams have the same five components. One arrow starts in a different place.

You can compare them yourself. Unzip `archify.zip` from [release 3.4.0](https://github.com/tt-a1i/archify/releases/tag/v3.4.0). Save [before.json](/chlog/december-2026/archify/before.json) and [after.json](/chlog/december-2026/archify/after.json) beside the extracted `archify` folder. From the folder that holds all three, run this with Node.js 18 or newer.

```sh
node archify/bin/archify.mjs compare architecture before.json after.json upload.html --json
```

Open `upload.html` and switch between **Before**, **Delta** and **After**. Follow the arrow into the import queue. That comparison is the first result below. To see what else Archify counts as a change, I also tried two smaller edits, each on a fresh copy of `before.json`.

- Moving the sender from the API to storage is the whole difference between the two designs. Archify reported **one changed connection**.
- I moved the API box down by changing its vertical position in the JSON from 40 to 50. Archify reported **one moved component**.
- I renamed the connection's ID from `start-import` to `enqueue-import` and left the arrow alone. Archify reported **one connection removed and one added**.

The last result matters in a pull request. Nothing changed except the name, but Archify **matches connections by ID**, so it saw a new connection. I'd give the agent the previous JSON to edit. If it invents fresh IDs every time, a reviewer has to sort real changes from renames.

The diagram answers part of the question. The arrow tells me **who** should queue the job. I still need to test **when** it happens. For the second design, I'd log each queued job by file ID. Request one URL, close the tab and check that no job appears, even after the URL expires. Then request a fresh URL, upload the CSV and check that the worker can read it as soon as it gets the job.

### Review coverage in Codex Security

An upload that works can still be unsafe. [Codex Security](https://github.com/openai/codex-security) finds security problems in code, checks that they're real and helps fix them. You can use it inside Codex, from the command line or through a TypeScript library. Its [guide to the results](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#understand-scan-scope-and-follow-up-work) points to three useful files.

I'd start with the summary in `report.md`, open `findings.json` for the evidence, then read `scan-manifest.json` for the requested scope and exclusions. The scope matters, because a review can only find problems in the code it looks at. For the upload, I'd check that both the upload API and the background worker were in scope. I'd still want evidence that the reviewer examined both.

The manifest also helps when I compare two scans, so I'd keep it with each report. Suppose ten findings in one scan fall to two in the next, just as the worker directory drops out of scope. Were the other eight fixed, or just not scanned? I'd match the findings and check coverage before reporting any fixes.

## Backends for slow jobs

The previous section planned and reviewed the upload. Now the background worker has to do its job. Suppose the file is a CSV of orders. I'd need a way to queue the import and recover from a crash. I'd also need somewhere to keep the files that the tests leave behind. Here's one project for each.

### Job batches in Laravel

For the queue, I'd try [Laravel](https://laravel.com/), a PHP framework for building web apps. Queues are one part of it. The [PHP installation guide](https://laravel.com/php/docs/installation) gets a first Laravel app running. In the second Archify design, storage queued the import. Here the app queues the import, so that it can check the file first, for example that it has the right columns. It still waits until storage reports that the file has arrived. The user can leave the page while a worker processes it.

How does the user know when it's done? Laravel has [job batching](https://laravel.com/php/docs/queues#job-batching) for this. Split a large import into jobs, and the batch can tell the progress page how many have finished or failed.

A job can also stop halfway and have to run again. So each job would hold one chunk of rows, and a retry would repeat only that chunk. The order ID from the file would be a unique key, so a repeated row can't create a second order. To test this, kill a worker after it writes a chunk and retry it, then check that each order is still there once. Without the key, one order could turn into two and the progress bar would still reach 100%. The size of a chunk matters too. Smaller chunks reduce how much work has to be retried, at the cost of more queue traffic.

### Workflow recovery in Temporal

A retry is enough for a short job. What if the import takes a day because a person has to approve it? [Temporal](https://temporal.io/) is a platform for code that has to carry on after a crash. It runs a job as a **workflow**, a series of steps, and records its history. If a worker crashes, a replacement can replay that history to reconstruct where the workflow was waiting.

A replay doesn't make every step safe to repeat. Suppose the approved file also goes to another system. Temporal calls a piece of work like that an **activity**. If the receiver saves the file and the worker crashes before reporting success, the activity can run again. The fix is the same idea as the order ID: give the receiver a stable delivery ID so it can recognize a retry. The [Temporal docs](https://docs.temporal.io/) explain this under [Activity Definition](https://docs.temporal.io/activity-definition).

So when is a queue enough, and when do I need Temporal? For me it depends on **who remembers the next step**. With a short queue job, the orders table might already tell me everything I need to resume. Once I have an approval deadline, reminders and a possible cancellation, I'd sketch the recovery code I'd otherwise have to write. That's the case where I'd try a workflow engine.

### Small files in SeaweedFS

The last need is storage. Each test of that upload leaves a few screenshots and logs behind, and they add up quickly across a team. [SeaweedFS](https://seaweedfs.com/) is a file system that spreads files over many servers. It's built to store billions of files and serve them fast, and it's optimized for small ones like these.

Its [storage design](https://github.com/seaweedfs/seaweedfs) groups files into larger units called volumes. A master server keeps track of where those volumes live. The volume servers hold them and locate the individual files inside. That keeps the master's map small even as the file count grows. Individual files still need indexing on the volume servers.

I could also pack each test run into one archive, to avoid storing so many small files. Is that still worth it here? SeaweedFS accepts the same requests as Amazon S3, a common file storage service, so I'd point an existing S3 client at a test instance. Store the same screenshots twice, individually and as one archive per run. Measure bytes written, upload time and the time to fetch one screenshot from a failed test. A fast archive upload is a poor bargain if a reviewer has to download the whole run to inspect one image.

## My notes on Beads

I started this post by asking which project to open first. If I had only one afternoon, I'd start with **Beads**, because it could save time. To know if it does, I first have to decide what to measure. In the [coding contest I joined this year](/chlog/blog/toward_an_agent_fleet/), I watched our score, how many credits we spent on model calls and how much time we had left. On a real project I'd track accepted work, cost including human review, and elapsed time.

One part of elapsed time is finding out what to start next. I could ask a language model to work that out each time. But I keep wondering how much structure a model should have to work out for itself. Here I'd let the tracker apply the dependency rules, spend model tokens on the job itself and leave the choice of which job matters to a person.

I don't know how much time people and agents spend on finding the next task, so I'd measure it. Trying Beads takes an afternoon. Testing whether it saves time takes longer. I'd start with people, because they can tell me when the list is wrong. This week I'd take four issues from a real backlog, record their dependencies and run `bd ready`. I'd compare the list with what my teammates say they can start and fix any missing dependencies.

Then I'd ask two teammates who didn't help with that step to find an unblocked task, one with the team's usual issue board and one with the ready list. Time how long each takes to pick a task they can actually start. Give both tools the same corrected dependencies. Swap tools on a fresh set of issues. Does the list save time in both rounds? That would only show that people choose faster. Accepted work and cost need a longer trial.
