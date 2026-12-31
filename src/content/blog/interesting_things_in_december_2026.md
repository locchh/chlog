---
title: "Interesting Things in December 2026"
description: "Notes for this month: projects to open first, three ideas for using a decision model, and tools for proofs, voice, video, coding agents and slow jobs."
pubDate: "2026-12-02"
updatedDate: "2026-12-31"
author: "locchh"
tags: ["ai-agents", "tooling", "security", "openai", "2026"]
draft: false
---

Which of this month's projects would I open first? It depends on how much time I have.

- **One minute:** [CPUI](#cpui-draws-a-desktop-app-on-the-cpu), a toolkit for desktop apps. Its homepage has a demo you can type into.
- **Five minutes:** [Go Anything](#go-anything-replays-a-javascript-search), a tool for moving code to the Go language. Its homepage shows one small mistake and the fix.
- **An afternoon:** [Beads](#gas-town-and-beads-coordinate-coding-agents), a task list for coding agents, the AI programs that write and run code. You can try a [four-task replay](#a-beads-replay-in-four-tasks) in this post first.

If you build models that make predictions from tables, I'd also make time for [TabPFN](#how-tabpfn-scales-across-custom-datasets). It's a model that is already trained. You give it rows with known answers, and it predicts the answers for new rows without a new training run. It made me ask when I still need to train a model of my own.

The rest is a tour. It starts with [code](#desktop-interfaces-and-code-ports) and [models](#models-for-data-and-code), moves on to [sensors](#everyday-devices-as-sensors) and [voice, video and music](#open-tools-for-voice-video-animation-and-music), and ends with [tools for agents](#web-apps-for-agents) and [slow jobs](#backends-for-slow-jobs).

## Desktop interfaces and code ports

The first project here is a toolkit for building desktop apps. The next two help you move code to another language and check that it still works.

### <span id="cpui-draws-a-desktop-app-on-the-cpu">Window updates in CPUI</span>

[CPUI](https://cpui.io/) is a toolkit for building native desktop apps in Rust. The top of its homepage looks like a screenshot, but it's a working demo. Click the little window and type into it.

The part that interests me most is its **immediate-mode** interface. You write one function that describes the whole window from the current data, and CPUI runs it again on each update. That makes some apps simpler to write. In a log viewer, for example, the function finds the matching rows, shows them and counts them. There's no separate counter that I could forget to update when the filter changes.

The cost can be speed. If the log has a million lines, the function could scan all of them every time I type a letter. So I'd time the filtering before building anything big in it.

### <span id="go-anything-replays-a-javascript-search">Search scores in Go Anything</span>

CPUI is for a new app. Sometimes the slow part is in an app you already have, written in a language like JavaScript or Python. You can move only that part to another language and leave the rest alone. [Go Anything](https://go-anything.com/) helps you or your coding agent do this with Go.

How do you know the new code still does the same thing? The tool records what the original returns for a set of inputs. Then it runs the same inputs through the Go version and compares the answers. The new version is called a **port**, and it's done only when every answer matches.

Here's a real example. Fuse.js is a JavaScript library that finds a word even when you misspell it, and it scores how well each result matches. The Go Anything team [moved that scoring code to Go](https://github.com/boracomet/go-anything/blob/main/demo/real-world/fuse-go/README.md). Most scores matched. The rest had a tiny difference, because the two languages calculate powers in slightly different ways. The team changed that calculation, and then every score matched. You can see it on the homepage by switching between **First port** and **After the fix**.

Every score matched, but only for the inputs the team recorded. What if an input is missing?

### Test inputs and speed in rust-anything

[rust-anything](https://github.com/erkamyaman/rust-anything) shows what can go wrong. It's a tool that helps you move code to Rust and checks it against the original. (Go Anything is itself a port of this tool.) Its [first port tutorial](https://github.com/erkamyaman/rust-anything/blob/main/docs/examples/first-port.md) includes a wrong version on purpose.

The original TypeScript function checks whether a string **contains** an `@`. The first Rust version checks whether it **starts with** one. Test `plain` and `@ab`, and both versions give the same answers. Now try `a@b`. TypeScript says yes, and Rust says no. What matters is finding the inputs that can tell the two versions apart.

Once the answers agree, is the port any faster? Not always. The team also moved an animation function from Three.js, a graphics library, and [measured it when JavaScript calls it](https://github.com/erkamyaman/rust-anything/blob/main/website/content/three-rs-sweeps.json). Each call from JavaScript into Rust has a cost of its own. With one small calculation in each call, Rust was much slower than the original. With hundreds of calculations in one call, it was faster. So for a port like this, I'd send the work over in big batches.

## Machine-checked proofs

Go Anything and rust-anything can only check the inputs they run, and `a@b` showed how one missing input can hide a bug. What would it take to check a claim about **every** input? It takes a proof, and a computer can check the proof for you.

### List reversal in Lean

[Lean](https://lean-lang.org/) is a programming language where you can also write such proofs. You write a claim precisely enough for a computer to check it. Checking matters more as AI makes proofs easier to produce.

If AI can write the proof and Lean can check it, what's left for me to do? I tried a small example with a function that reverses a list. My first claim was that reversing a list twice gives back the original.

```lean
def flipList (xs : List Nat) := xs.reverse

theorem twice (xs : List Nat) :
    flipList (flipList xs) = xs := by
  simp [flipList]
```

Lean accepted the proof. But the claim is weaker than it looks. Open [the example in Lean's playground](https://live.lean-lang.org/#code=def%20flipList%20%28xs%20%3A%20List%20Nat%29%20%3A%3D%20xs.reverse%0A%0Atheorem%20twice%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28flipList%20xs%29%20%3D%20xs%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A%0Atheorem%20headGoesLast%20%28x%20%3A%20Nat%29%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28x%20%3A%3A%20xs%29%20%3D%20flipList%20xs%20%2B%2B%20%5Bx%5D%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A) and replace `xs.reverse` on the first line with `xs`. Now the function does nothing, and this proof still passes, because doing nothing twice also gives back the original.

The playground has a second claim that catches the change. It says that the first item must end up at the back. So what was left for me was choosing the right claim, and that took more thought than the proof.

### Proofs and compilation in Rattle

Lean checked a small function on its own. A real program also has to be compiled, which means translated into something the computer can run. Does the proven claim still hold after that step?

[Anthropic's Rattle](https://github.com/anthropics/rattle/tree/main) is an experimental language that works on this. Its syntax looks like Rust. Each function declares what its callers must guarantee and what it promises in return, and the project aims to carry those guarantees down to the program you run. For example, the caller can prove that a position in a list is in range, so the function doesn't have to check it again while the program runs. For now, nothing proves the first step, from the source code into the compiler's own form, and the team warns against using Rattle in production.

You still have to ask for the right promise. Say a program decodes messages. The proof can show that it never reads past the end of a message. But unless I also ask for a length check, it could return half a message as if it were whole.

So a proof can cover every input, which recorded examples can't. It covers only the claim I wrote down.

## <span id="models-for-data-and-code">Models for tables, choices and documents</span>

With ports and proofs, an answer is right or wrong, and a computer can check it. The next tools are models. They make predictions, and no computer can tell me on the spot whether a prediction is right. Which one I'd use depends on what I start with: a table, a list of choices or a pile of documents.

### <span id="how-tabpfn-scales-across-custom-datasets">Predicting from a table with TabPFN</span>

I'll start with the table. [TabPFN](https://github.com/PriorLabs/tabpfn) is a model for tables that is already trained. So when would I use it instead of training my own?

I think it helps most when I'd otherwise have to train many models. Here's an example of my own. Imagine my delivery software serves a hundred shops, and each one wants to know how long a parcel will take. Every shop has different columns and only a little history. With a conventional model like XGBoost, which combines many small decision trees, I'd have to train and check one model per shop.

With TabPFN, I'd only change the examples. During [pretraining on synthetic tables](https://docs.priorlabs.ai/overview), it learned to predict missing answers from the rows it's given. This is called **in-context learning**. **The expensive step, pretraining, happens once, and every shop can reuse it.**

Two things could still stop me. By default, TabPFN goes back through the examples each time it predicts, so a small XGBoost model may be cheaper for a busy shop. The [license](https://github.com/PriorLabs/TabPFN#license) matters too. The newest version you can download, 3.5, is free to test, but a paid service like mine would need a commercial license. [TabPFN-4](https://docs.priorlabs.ai/changelog/tabpfn-4) came out on December 1 and for now runs only on the servers of Prior Labs, the company behind it.

To try it, I'd take version 3.5, hide one shop's last month and see whether it predicts those deliveries better than XGBoost.

### Three ideas for using Jev

TabPFN needs a table of examples. Sometimes I have no table, only a list of possible answers. [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a model made for that kind of decision. It can do more, but here I only need one thing. I give it a question and a fixed list of choices, and it returns a probability for each one.

[In September](/chlog/blog/interesting_things_in_september_2026/) I was interested in how quickly models like Jev could make a decision. This time I'm asking where in a program that decision belongs. I have three ideas. The first is a use its makers describe. Others have built parts of the other two with large language models, and I'd like to try them with Jev. I haven't built any of them yet. They differ in who makes the list of choices, and in what Jev decides.

| Idea | Who makes the list | What Jev decides |
| --- | --- | --- |
| **General classifier** | I write it | Which label fits |
| **Language tools**, such as a compiler | The tool's exact rules find it | Which one was meant |
| **Hybrid language**, ordinary code that can ask Jev | The programmer writes it in the code | What the program does next |

#### Jev as a general classifier

I first thought of Jev as a **bug classifier**. A test fails and I ask whether the cause is a bad test setup or a product bug, or whether there's too little evidence to tell. Then I noticed that nothing in that question is special to tests. With a different list, the same idea can sort customer messages, pull requests or lines from a server log. TypeSafe's [own first example](https://pypi.org/project/typesafe-sdk/) sorts a support ticket.

Each time, I write the list, ask Jev, and use its top choice only if it passes a **cutoff**, the lowest probability I'll accept. Every list also needs a way out, such as "none of these". Without one, Jev can only choose between answers that may all be wrong.

```mermaid
flowchart TD
    A["Anything I can describe in text"] --> B{"Jev: which choice fits?"}
    L["My list of choices"] --> B
    B -->|"The top choice passes my cutoff"| C["Use that label"]
    B -->|"It doesn't, or a way out wins"| D["Ask a person"]
```

A label can pass my cutoff and still be wrong. So before trusting a new list, I'd compare Jev's labels with some that a person made.

#### Jev inside a lexer, parser or compiler

For the classifier, I have to write the list myself. Some tools already have one. A **lexer** cuts text into words and labels them. A **parser** works out how the words fit together. A **compiler** turns code into a program. All three follow exact rules, and sometimes the rules leave more than one option.

| Tool | Example | The options |
| --- | --- | --- |
| **Lexer** | `show bugs from May` | May is a person, or a month |
| **Parser** | `close tickets from customers with no reply` | The tickets have no reply, or the customers don't |
| **Compiler** | Rust code that uses `Error` without saying which one | Three fixes, because the compiler finds three items with that name |

I ran these examples without Jev. For the first two, I wrote a few rules for [Lark](https://github.com/lark-parser/lark/blob/master/docs/parsers.md), a Python library that does the work of both a lexer and a parser. It found both readings each time. The Rust compiler stopped with an error and listed all three fixes, but it didn't say which one I meant.

That's the question I'd give to Jev, because the answer depends on meaning.

- **Lexer.** Jev labels a word by what it means in the sentence. I call this a **semantic lexer**. The rules say which labels the word could have, and Jev picks one. The example is an ordinary sentence, so this isn't only for code.
- **Parser.** Jev picks which way to read the sentence.
- **Compiler.** Jev puts the most likely fix first, and the programmer still chooses.

For the lexer and the parser, the steps look like this.

```mermaid
flowchart TD
    A["Text"] --> B["Exact rules find every valid option"]
    B --> C{"How many are there?"}
    C -->|"None"| D["Show an error"]
    C -->|"One"| E["Use it"]
    C -->|"Several"| F{"Jev: which one was meant?"}
    F -->|"The top choice passes my cutoff"| E
    F -->|"It doesn't"| G["Ask the person"]
```

Jev can still pick the wrong option, but never one that the rules forbid. So I'd keep it away from the rules themselves, such as checking whether a program is correct.

Using a model to settle what the rules can't isn't new. In [a 2025 paper](https://arxiv.org/abs/2511.16577), exact rules list the possible meanings of a word and a language model chooses one. In [a 2026 paper](https://arxiv.org/abs/2602.12170), a model labels the words first, and later ranks the readings that a grammar finds.

What I'd like to add is a fast model that can say when it isn't sure. Jev's makers say it's both, but I haven't tested that. For this idea, I'd start with Lark, because it can return every reading.

#### Jev inside a hybrid language

In those tools, Jev only picks what someone meant, and ordinary code decides what to do about it. What if each of Jev's answers led **straight to the next step** in the program? It would be the classifier again, but built into the language.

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

Two of these branches are ways out. `none` means Jev thinks the message is something else, and `unsure` means no choice passed the cutoff, which the programmer sets. Every line outside `decide` follows exact rules.

Others have built parts of this too. [SGLang](https://arxiv.org/abs/2312.07104) lets a Python program ask a model to pick from a list. [Jac](https://arxiv.org/abs/2405.08965) is a language with a keyword, `by`, that hands work to a model.

So why not just call Jev from a library? For one program, I would. The keyword helps because the compiler can check that every choice has a branch, so nobody forgets `unsure`.

I'd try the three ideas in the order of the table. The classifier needs only a list, and the language would need a whole new compiler.

### Document updates in RAG, CAG and KAG

Jev needs a short list of choices. Many questions have no such list, and the answer sits somewhere in a pile of documents. For those I'd use a large language model that can read the documents. Here are three ways to get the documents to the model.

- **[Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401)** searches for relevant passages as the question comes in. I'd try it first for a large collection of team handbooks.
- **[Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605)** loads the material in advance and reuses the model's saved calculations across questions. I'd try it with one short manual that rarely changes.
- **[Knowledge-augmented generation (KAG)](https://arxiv.org/abs/2409.13731)** connects a graph of facts, a map of what belongs to what, to the source passages. I'd try it when the answer takes two steps, such as from a service to its team and then to that team's rules.

The difference shows when a fact changes. Say a service moves to another team. I'd update the passage in the search index for RAG, rebuild the saved context for CAG and update the link in the graph for KAG. If the company already keeps a list of who owns what, I'd have the model read that list directly. Then there's no second copy to update.

## Everyday devices as sensors

A table or a document is something I prepare in advance. A phone or a Wi-Fi router can pick up what's happening right now, and a model could use that too. Here are four ideas, starting with one phone.

### Movement from one phone

The sensors are already in your phone. [phyphox](https://phyphox.org/) is a free app from RWTH Aachen University that uses them for physics experiments. It can measure things like motion, sound and magnetic field. With remote access turned on, a computer on the same network can ask the app for its latest values. The app warns you to do this only on a trusted network.

**What if a small script passed those values to ChatGPT or Claude?** The script would do the math, and the model would say what the numbers mean. Here's the idea with three movements. The values are made up.

![Three made-up motion readings over two seconds, each with what a model could say. A tap is one short spike, "One quick tap." A shake goes up and down many times, "Someone is shaking it." A drop falls to zero for 0.4 seconds and then spikes, "It fell about 80 cm."](./interesting-things-in-december-2026/phone-sensors.svg)

The drop shows how the two share the work. A phone lying still feels gravity. While it falls, it feels almost none, so the line drops. The script measures how long that lasts and works out how far the phone fell. The model puts that into words.

A model doesn't have to work from numbers alone. [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) can also take sound and video directly. I haven't built any of this. Here's what else I'd try:

- **Machines.** Is the washing machine shaking more than usual?
- **Dice.** Can it guess the number from the sound and movement of the roll?
- **Lips.** Can it tell what I'm saying in a video with no sound? This one needs only the camera.

### Earthquakes from many phones

In all of these, one phone is enough. An earthquake is different, because one phone can't be sure it isn't a passing truck. Many phones together can check.

[Android's earthquake alerts](https://www.science.org/doi/10.1126/science.ads4779) use this idea, and so does [MyShake](https://arxiv.org/abs/1909.08136) from UC Berkeley. Each phone notices shaking by itself. A server then checks whether other phones nearby felt it too.

![Two maps of the same phones. When one phone feels shaking, the answer is "Probably a passing truck." When many phones around one point feel it, the answer is "Probably an earthquake."](./interesting-things-in-december-2026/many-phones.svg)

**The answer comes from comparing the phones.** I'd try a small version with phyphox on three phones at home. Could it tell a slammed door from someone walking past? All three phones might feel the door, and only the nearest one the footsteps.

### Sound from a silent video

Those phones feel shaking with a motion sensor. A phone's camera can pick it up too, because it reads each picture one line at a time. Sound is a vibration, so a loudspeaker on the same table can shake the lens while the picture is being read. Then each line lands in a slightly different place.

[Side Eye](https://arxiv.org/abs/2301.10056), a research project, used those tiny shifts to recognize spoken digits played by a loudspeaker. The camera only needed to film a ceiling.

![With no sound, straight lines in the picture stay straight. When sound plays, the lines bend. Reading the bend from top to bottom gives part of the sound.](./interesting-things-in-december-2026/silent-video.svg)

This is a privacy lesson too. If a loudspeaker was playing on the same table, removing the sound from the video may not remove all of it.

### Body poses from Wi-Fi

The last idea works without a phone. Wi-Fi fills a room with radio waves, and people change those waves when they move. [Researchers trained a model](https://arxiv.org/abs/2301.00250) to turn the changes into body poses. It learned from video and Wi-Fi together. After that, it needed only the Wi-Fi.

![Three made-up Wi-Fi signals. A flat signal means nobody is there. A signal that goes up and down means someone is walking. A signal that moves to a new level means someone raised both arms.](./interesting-things-in-december-2026/wifi-pose.svg)

The model has a limit. It did worse in a room layout it hadn't seen before, so your own room would be a real test. To try Wi-Fi sensing at home, I'd look at [RuView](https://github.com/ruvnet/RuView), an open-source project that uses small Wi-Fi boards to detect people, movement and breathing. Its README says that body poses from a single board don't work well yet.

**In all four ideas, the signal was already there. Someone had to find a way to read it.** I'd start with phyphox, because it needs only a phone and a laptop.

## Open tools for voice, video, animation and music

The sensors in the last section turn the real world into signals a program can read. Most of the tools here go the other way. I give them some text, and they give back a voice, a video, a moving picture or a song. **Open** here means that the code is public. Some of the tools still limit paid use.

### How many tools there are

Before picking any, I wanted to see how many there are of each kind. On December 27, I searched GitHub for public projects that started in the past 12 months and have at least 1,000 stars. A **star** is a bookmark that a GitHub user gives a project. I kept the 249 that make or edit voice, video, animation, music or sound, and sorted them by hand.

![A dot chart of 249 projects by number of GitHub stars. Video has 118 tools, animation has 64, voice has 46, and music and sound has 21. Most have fewer than 5,000 stars. HyperFrames and VoiceStudio have more than 100,000. ACE Music leads music with about 8,300.](./interesting-things-in-december-2026/creative-tools.svg)

**Video has almost half of the tools. Music and sound has the fewest.** Stars show attention. They don't show that a tool works well. So I used them only to choose the first tool in each group. Then I added two that work in a different way. I read each project's page, but I haven't installed any of them yet.

### Voices from text

I'll start with voice. All three tools can copy a voice, and the third is the easiest to try.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Copies a voice, reads text aloud, dubs videos and types what I say | Install the desktop app | [Windows guide](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/windows.md) |
| **[Mimvox](https://github.com/tarpetos/mimvox)** | Copies my own voice, then reads any text with it in 70 languages | Install the app, press **Run setup** and add a recording. A graphics card or an Apple Silicon Mac is recommended | [Usage guide](https://github.com/tarpetos/mimvox/blob/master/docs/usage.md) |
| **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | Reads text aloud and copies a voice on a normal computer, with no graphics card | Try the demo in a browser. Then run `uvx pocket-tts generate`, which needs [uv](https://docs.astral.sh/uv/), a tool for running Python programs | [Demo](https://kyutai.org/pocket-tts) |

Because all three can copy a voice, permission matters. **Copy only your own voice, or a voice whose owner has said yes.** Check the terms before paid work too. Mimvox is free for personal use and sells a license for paid work. VoiceStudio's app is free, but its default voice model is for noncommercial use. Pocket TTS has a list of prohibited uses.

### Videos from a prompt

A voice is often one part of a video. The next three tools make the whole video. HyperFrames and OpenMontage work with a coding agent, such as Claude Code or Codex. Some tools here start with the command `npx skills add`, which needs Node.js. It gives my agent the tool's instructions, called a **skill**. After that I can ask for what I want in plain words.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | An agent writes a web page, and the tool turns it into a video | Use the [browser version](https://hyperframes.studio/agent) with a free account, or run `npx skills add heygen-com/hyperframes` | [Quickstart](https://hyperframes.heygen.com/quickstart), [examples](https://hyperframes.heygen.com/examples) |
| **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** | Plans the video, writes the script, makes the pictures and adds a voice and music | Download the Studio app, or open the code in a coding agent and describe the video | [Project site](https://openmontage.video/) |
| **[LumReels](https://github.com/lumtekvn/lumreels)** | Turns a short text into a video in one of 160+ styles, with an English or Vietnamese voice | Run the installer from the project page, then connect an AI model such as Claude, or a free one with Ollama, which runs models on my own computer | [Project page](https://github.com/lumtekvn/lumreels#readme) |

### Motion from code

The next three are from the animation group, and they also use a coding agent. Each one makes something different: a 3D model, a short explainer or a small moving picture.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[img2threejs](https://github.com/img2threejs/img2threejs)** | Builds a 3D model from one photo, ready to animate on a web page | On macOS or Linux, paste its setup prompt into the agent, then add a photo | [Install guide](https://github.com/img2threejs/img2threejs/blob/main/docs/INSTALL.md) |
| **[Explainer Video](https://github.com/doorlessai/explainer-video)** | Makes short explainers in the styles of popular YouTube channels | Run `npx skills add doorlessai/explainer-video`, then name a style from the gallery | [Style gallery](https://doorlessai.github.io/explainer-video/) |
| **[Text-to-Lottie](https://github.com/diffusionstudio/lottie)** | Makes small moving pictures for apps and websites | Run `npx skills add diffusionstudio/lottie`, then describe the animation. Adding an SVG picture gives better results | [Prompt guide](https://github.com/diffusionstudio/lottie#prompt-guide) |

With Explainer Video, I'd change the style enough that nobody thinks a real channel made my video. Text-to-Lottie has had no update since July, so I'd first check that it still works.

### Songs and sheet music

Music and sound is the smallest group in the chart, and the three I picked do very different jobs. One writes a song, one listens to a song, and one lets me build a song in code.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)** | Writes a whole song, with or without singing, from a short description | Install the desktop app. It needs a graphics card | [Samples](https://ace-music.github.io/ACE-Music-V1-Flash/), [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md) |
| **[MuScriptor](https://github.com/muscriptor/muscriptor)** | Listens to a recording and writes the sheet music | Use the [web version](https://muscriptor.kyutai.org) and add a recording | [Paper](https://arxiv.org/abs/2607.08168) |
| **[Walzer](https://github.com/DominikScholz/walzer)** | Plays a song written in a few lines of JavaScript, in the browser or inside your own app | Open the [browser editor](https://dominikscholz.github.io/walzer/), change a note and listen | [Language guide](https://github.com/DominikScholz/walzer/blob/main/docs/API.md) |

Check the terms here too. MuScriptor's model is for noncommercial use. ACE Music's [license](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE) allows paid work, but you need a separate one once your yearly revenue passes $500,000, or if you sell music generation as a service.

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

I'd make the voice first, because the pictures and the music have to match its length. HyperFrames builds the video from code, so I could fix a wrong word without making everything again. ACE Music needs a graphics card. Without one, I'd leave the music out.

## Web apps for agents

With the tools above, I ask for something and get back a finished file. What changes when an agent uses an app itself? The next three projects look at that from three sides: what a page offers the agent, whether the agent can find it, and how the agent asks me for permission.

### Browser tools with WebMCP

An agent needs to know what a page can do. [WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser feature for that. A site can describe a JavaScript function and the inputs it takes, and make it available to an agent. The site's own code performs the action and updates the page.

Two entries in the [OpenAI WebMCP Challenge](https://openai.com/webmcp-challenge/) show what this looks like.

- **[JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html)** lets an agent work with the code you've selected in a notebook, a page where you write and run code in blocks. You can review a proposed edit right where the code runs.
- **[Aisle](https://devpost.com/software/aisle-ai-wedding-seating)** gives a host and an agent a shared wedding seating chart. The action to finalize the chart appears only when everyone attending has a seat and all the rules are satisfied.

Why does this have to happen in the browser? In the notebook, my selection and my unsaved edit exist only there. But the page can change while the agent is thinking. So I'd start with a function that only shows a preview, and check that nothing has changed before I accept it.

### Website usability for agents with Ora

WebMCP helps once the agent is on the right page. Can the agent find that page and use it? [Ora](https://ora.ai/) studies how agents discover and use web services, and its homepage can scan your site. Its DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction), goes from scoring a real site to changing it and testing the result.

Say my own site sells software plans. I'd scan it first. Then I'd ask an agent to select the cheapest plan that includes data export, and stop before buying. It could miss the pricing page, misread which plan has the feature or select the wrong plan. Each mistake points to a different change in the site.

### Command approval in Codex App Server

In the Ora test, the agent works on a site that already exists. You can also build your own app around an agent. [Codex App Server](https://learn.chatgpt.com/docs/app-server) is the interface for building a custom Codex client. For example, a browser-based editor can start a conversation, stream progress into a panel and ask the developer to approve a command.

The approval is the most useful part, because the agent has to stop and wait for a person. Here's one possible run with approval turned on. A **turn** is one request to Codex.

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

The developer needs enough information to answer. If the request includes the folder, I'd show it next to the command, because the same command can do very different things in two folders. The developer also needs a safe way to say no, so I'd build the **decline** path first and check that the command really didn't run.

## A toolkit for coding agents

Approval decides whether an agent may run a command. It doesn't say which job should come next. That's the first question for a team with many agents.

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Gas Town and Beads</span>

Steve Yegge's [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) is a tour of what happens when you have more coding agents than you can comfortably follow in terminal tabs. [Gas Town](https://github.com/gastownhall/gastown) is the tool he describes there. It coordinates many coding agents and keeps track of their work, even when an agent restarts. The team now recommends running it as part of its newer tool, [Gas City](https://github.com/gastownhall/gascity).

Underneath Gas Town is [Beads](https://beads.gascity.com/), an issue tracker for coding agents that you can also use on its own. In Beads, each task is called an **issue**. A **dependency** means that one task has to wait for another.

My favorite command in Beads is `bd ready`. It uses those dependencies to answer a question I ask every time I come back to a half-finished project. What can I start right now?

### A Beads replay in four tasks

To see how `bd ready` works, I tried it with four issues for a file upload: agree on the API, build the client, build the server and test the upload. The client and server both needed the agreed API. The upload test needed both of them.

I closed one issue at a time and recorded the ready list after each change. I did this twice, finishing the client first and then the server first. The replay below shows those lists, so you see only what the real tool did. Press **Step** three times. Then switch to **Server first** and do the same.

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

After the first step, two people or two agents could work in parallel. In both runs, the test became ready only on the third step, when both parts were done. At most two jobs were ready at once. So in this little project, **ten coding agents have exactly as much ready work as two**. Before adding agents in Gas Town, I'd look at how often `bd ready` shows work that nobody has taken.

### Comparing upload designs with Archify

Beads told me when I could start on the upload test. But the design still has a question. Say the server gives the browser a link, the file goes straight to storage, and then the server imports it. If I close the tab halfway, will the server try to import a file that never came? A diagram makes that easier to see.

[Archify](https://github.com/tt-a1i/archify) is a skill for coding agents that turns an idea, a document or a codebase into an interactive diagram. It can also compare two versions of an architecture diagram and show what changed. I drew two designs for the upload, and the difference was one arrow. In the first design, the server plans the import when it hands out the link, so it could go looking for a missing file. In the second, the storage starts it once the file arrives.

### Review coverage in Codex Security

An upload that works can still be unsafe. [Codex Security](https://github.com/openai/codex-security) finds security problems in code, checks that they're real and helps fix them.

Next to the problems it finds, it [saves which code it was asked to check](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#understand-scan-scope-and-follow-up-work). That matters when I compare two scans. Suppose ten findings in one scan fall to two in the next, just as one folder drops out. Were the other eight fixed, or just not scanned? I'd check that before telling anyone the problems are gone.

## Backends for slow jobs

The previous section planned and reviewed the upload. Now suppose the file is a CSV of orders. I'd need a way to import it in the background, and a way to recover from a crash. A smaller need is somewhere to keep the files that the tests leave behind. Here's one project for each.

### Job batches in Laravel

For the import, I'd try [Laravel](https://laravel.com/), a PHP framework for building web apps. It has queues, so the user can leave the page while a **worker**, a program in the background, processes the file.

How does the user know when it's done? Laravel has [job batching](https://laravel.com/php/docs/queues#job-batching) for this. Split a large import into jobs, and the batch can tell the progress page how many have finished or failed.

A job can also stop halfway and have to run again. So I'd use the order ID from the file as a unique key, and a repeated row can't create a second order. Without the key, one order could turn into two and the progress bar would still reach 100%.

### Workflow recovery in Temporal

A retry is enough for a short job. What if the import takes a day because a person has to approve it? [Temporal](https://temporal.io/) is a platform for code that has to carry on after a crash. It runs a job as a **workflow**, a series of steps, and records its history. If a worker crashes, a replacement can replay that history to work out where the job was waiting.

A step that sends something to another system can still run twice, so it needs a unique key too, like the order ID. [Temporal's docs](https://docs.temporal.io/activity-definition) explain why.

So when is a queue enough, and when do I need Temporal? For me it depends on **who remembers the next step**. With a short job, the orders table might already tell me where to resume. Once I have an approval deadline, reminders and a possible cancellation, I'd try a workflow engine.

### Small files in SeaweedFS

The last need is a place for test files. Each test of that upload leaves a few screenshots and logs behind, and they add up quickly across a team. [SeaweedFS](https://seaweedfs.com/) is a file system that spreads files over many servers. It's built to store billions of files and serve them fast, and it's optimized for small ones like these. A small team can wait with this one. I'd look at it once ordinary storage gets slow or expensive. It accepts the same requests as Amazon S3, a common file storage service, so I could test it with the tools I already have.

## Why I'd start with Beads

I started this post by asking which project to open first. If I had only one afternoon, I'd still start with **Beads**. The replay showed me that it can tell me what to do next, and also when more agents won't help. In the [coding contest I joined this year](/chlog/blog/toward_an_agent_fleet/), I watched our score, how many credits we spent on model calls and how much time we had left. Finding out what to start next uses some of that time, and Beads could save it.

I could ask a language model to work that out each time. But I keep wondering how much structure a model should have to work out for itself. Here I'd let the tracker apply the dependency rules, spend model tokens on the job itself and leave the choice of which job matters to a person.

I don't know yet how much time that would save. So this week I'd take four issues from a real backlog, record what depends on what and run `bd ready`. Then I'd compare the list with what my teammates say they can start. If the two don't match, I've already learned something about the project.
