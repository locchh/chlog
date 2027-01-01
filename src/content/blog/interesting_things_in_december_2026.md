---
title: "Interesting Things in December 2026"
description: "Notes for this month: projects to open first, two ideas for reading text with a decision model, and tools for proofs, voice, video, coding agents and slow jobs."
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

The projects below are separate, so skip to the ones you need. They cover [code](#desktop-interfaces-and-code-ports), [proofs](#machine-checked-proofs), [models](#models-for-data-and-code), [sensors](#everyday-devices-as-sensors), [voice, video and music](#open-tools-for-voice-video-animation-and-music), [web apps for agents](#web-apps-for-agents), [coding agents](#tools-for-coding-agents) and [backends](#backend-tools). For most tools, I say who needs it and how to start. Where I tried something myself, I say so.

## Desktop interfaces and code ports

### <span id="cpui-draws-a-desktop-app-on-the-cpu">Window updates in CPUI</span>

[CPUI](https://cpui.io/) is a toolkit for building native desktop apps in Rust. Many desktop apps carry a whole web browser inside, so even a small one can be big and slow to start. CPUI has no browser inside and doesn't need a graphics card.

It's also **immediate-mode**. You write one function that describes the whole window from the current data, and CPUI runs it again after a change. In a log viewer, that function shows the matching rows and counts them, so the count can't go out of date. CPUI then redraws only the parts that changed, and an idle window does nothing. It's made for small tools, such as settings, tables and editors. For video or 3D, choose a toolkit that uses the graphics card.

To build something, add `cpui = "0.5.0"` to a Rust project and copy the counter example from [its page](https://github.com/DEEIX-AI/cpui).

### <span id="go-anything-replays-a-javascript-search">Search scores in Go Anything</span>

[Go Anything](https://go-anything.com/) helps you or your coding agent move an app, such as one in JavaScript, Python or PHP, to the Go language and check that it still behaves the same. Your agent writes the new version, called a **port**. Go Anything does the checking. It runs the old code, records what each function returns, and then gives the new code the same inputs.

For example, the team [moved the scoring code of Fuse.js](https://github.com/boracomet/go-anything/blob/main/demo/real-world/fuse-go/README.md), a JavaScript search library. Most scores matched. The rest had a tiny difference, because the two languages calculate powers in slightly different ways. After a fix, every score matched.

The [project page](https://github.com/boracomet/go-anything#quick-start) has a short prompt to paste into your coding agent. It installs the tool and starts the move. It doesn't compare emails or database writes, so check those by hand. And Go isn't always faster. If your old app keeps calling a small Go function, it can get slower, because every call has to cross from one language to the other.

### Test inputs in rust-anything

[rust-anything](https://github.com/erkamyaman/rust-anything) helps you move code, such as JavaScript or Python, to Rust and checks it against the original. Go Anything does the same for Go, and it started as a port of this tool.

Rust can be much faster, but moving code is risky, and sometimes the gain is too small to be worth it. So `rust-anything worth-it` can measure your program first and tell you the most you could gain. Install it with `cargo install rust-anything`, then run `rust-anything analyze .` in your project. That suggests what to move first. It uses no AI and doesn't change your code.

Its [first tutorial](https://github.com/erkamyaman/rust-anything/blob/main/docs/examples/first-port.md) includes a wrong version on purpose. The original function checks whether a string **contains** an `@`. The wrong one checks whether it **starts with** one. Test `plain` and `@ab`, and the two versions agree. Only `a@b` shows the mistake. So what matters is finding the inputs that can tell the two versions apart.

## Machine-checked proofs

### List reversal in Lean

[Lean](https://lean-lang.org/) is a programming language where you can also write proofs, and the computer checks them. A test checks only the cases you thought of, but a proof covers every case. Lean checks every step, so you don't have to trust the person or the AI that wrote the proof. You only have to check that the claim is the right one.

That last part is harder than it sounds. I tried it with a function that reverses a list. My first claim was that reversing a list twice gives back the original.

```lean
def flipList (xs : List Nat) := xs.reverse

theorem twice (xs : List Nat) :
    flipList (flipList xs) = xs := by
  simp [flipList]
```

Lean accepted the proof, but the claim is weaker than it looks. Open [the example in Lean's playground](https://live.lean-lang.org/#code=def%20flipList%20%28xs%20%3A%20List%20Nat%29%20%3A%3D%20xs.reverse%0A%0Atheorem%20twice%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28flipList%20xs%29%20%3D%20xs%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A%0Atheorem%20headGoesLast%20%28x%20%3A%20Nat%29%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28x%20%3A%3A%20xs%29%20%3D%20flipList%20xs%20%2B%2B%20%5Bx%5D%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A) and replace `xs.reverse` on the first line with `xs`. Now the function does nothing, and this proof still passes. The playground has a second claim that catches the change. It says that the first item must end up at the back. For me, choosing the right claim took more thought than the proof.

You can write your own in the [online playground](https://live.lean-lang.org/) too, without installing anything.

### Proofs and compilation in Rattle

[Anthropic's Rattle](https://github.com/anthropics/rattle/tree/main) is an experimental language that looks like Rust. Each function declares what its callers must guarantee and what it promises in return. For example, if the caller proves that a position in a list is in range, the function doesn't have to check it again while the program runs. The project aims to carry those guarantees down to the program you run.

You still have to ask for the right promise. A program can be proved never to read past the end of a message, and still return half a message as if it were whole. Rattle is a research preview. It isn't maintained, and the team says not to deploy it.

## <span id="models-for-data-and-code">Models for tables, choices and documents</span>

### <span id="how-tabpfn-scales-across-custom-datasets">Predicting from a table with TabPFN</span>

[TabPFN](https://github.com/PriorLabs/tabpfn) is a model for tables that is already trained. You give it rows with known answers, such as how long past parcels took, and it predicts the answers for new rows.

Normally you have to choose, train and tune a model for each new table. Say my software serves a hundred shops. With a conventional model like XGBoost, I'd have to train and check one model per shop. With TabPFN, I'd only change the examples. But by default, it goes back through those examples each time it predicts. So send all your new rows together. If they arrive one at a time, XGBoost may be cheaper.

After `pip install tabpfn`, use `fit` with your known rows and `predict` with the new ones. Without a graphics card, stay under 5,000 rows. The first time, you log in and accept the license. The version you can download, 3.5, is free to test, but a paid service needs a commercial [license](https://github.com/PriorLabs/TabPFN#license).

### Semantic tokens and parsing with Jev

[Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a System One model, which decides instead of writing. I give it a question and a fixed list of choices, and it returns a probability for each one. It's an online service, so you need a key from TypeSafe. To let your coding agent use it, run `npx skills add typesafe-ai/skills --skill typesafe-ai`, which adds [TypeSafe's guide](https://github.com/typesafe-ai/skills).

A program reads a text in two steps. A **lexer** cuts it into pieces called tokens and labels each one. A **parser** joins the tokens into a tree. Both follow exact rules, and I'd use Jev in each step when those rules aren't enough.

**Use 1: label a token by its meaning.** A normal lexer goes by spelling. A **semantic token** is labeled by what it means, so very different words can get the same label. Jev would pick the label from a list that I write.

Here's COBOL from two programs in [CardDemo](https://github.com/aws-samples/aws-mainframe-modernization-carddemo), a sample credit card system from AWS. I shortened both, and the second shows one of its two branches.

```cobol
*> Post the day's transactions
COMPUTE WS-TEMP-BAL
  = ACCT-CURR-CYC-CREDIT
  - ACCT-CURR-CYC-DEBIT
  + DALYTRAN-AMT
IF ACCT-CREDIT-LIMIT >= WS-TEMP-BAL
  CONTINUE
ELSE
  MOVE 'OVERLIMIT TRANSACTION'

*> Approve a card payment
COMPUTE WS-AVAILABLE-AMT
  = ACCT-CREDIT-LIMIT
  - ACCT-CURR-BAL
IF WS-TRANSACTION-AMT
     > WS-AVAILABLE-AMT
  SET INSUFFICIENT-FUND TO TRUE
```

Both `IF` lines check the credit limit, but they share no names. By meaning, they get the same token. The same works for ordinary words.

| Text | Semantic token |
| --- | --- |
| The first `IF` | `credit_limit` |
| The second `IF` | `credit_limit` |
| “wants their money back” | `refund_request` |
| “if she's quiet for a day” | `timeout` |

With one label on both, you'd compare them and notice a difference. The first counts only this billing cycle, and the second uses the full balance. So the same payment can pass one check and fail the other.

**Use 2: choose between two readings.** Sometimes every token is clear, but they still fit together in more than one way. Take this message.

> If someone wants their money back, check the order. Under $50, just pay it. Otherwise ask Anna, and if she's quiet for a day, ask Tom. Either way, tell the customer.

“Either way, tell the customer” fits in two places, A and B.

```text
on refund_request
├─ check_order
├─ if amount < 50
│  ├─ yes: refund
│  └─ no: ask anna
│     ├─ she says yes: refund
│     ├─ after 1 day: ask tom
│     │  └─ A: notify customer
│     └─ she says no: ???
└─ B: notify customer
```

Both follow the rules. A parser made with a tool such as [ANTLR](https://github.com/antlr/antlr4/blob/master/doc/predicates.md) takes the first rule that fits, even when it's the wrong one. Jev should pick B, because the customer needs an answer every time. The tree also shows a gap that's easy to miss in the message. Nobody said what happens if Anna refuses.

Jev isn't the only way to make these choices. This chart goes from **explicit**, where you write the rules, to **implicit**, where the model decides. The costs are my own estimate. LLM is a large language model, and SLM is a [small one](https://arxiv.org/abs/2506.02153) that can run on your own computer. In LLM + code, code checks the model's answer. In LLM + SLM, the small model does the easy work.

<figure class="cost-map" role="img" aria-label="Cost per choice for six ways to work, ordered from explicit to implicit. Code costs almost nothing. Code plus Jev is low. LLM plus code is high. SLM plus instruction is low. LLM plus SLM is medium. LLM alone is high.">
<div class="cost-map-title">Cost per choice</div>
<div class="cost-map-plot">
<span class="level" style="grid-row:1">High</span><i style="grid-row:1"></i>
<span class="level" style="grid-row:2">Medium</span><i style="grid-row:2"></i>
<span class="level" style="grid-row:3">Low</span><i style="grid-row:3"></i>
<span class="level" style="grid-row:4">Near 0</span><i style="grid-row:4"></i>
<b style="grid-area:4/2">Code</b>
<b style="grid-area:3/3">Code + Jev</b>
<b style="grid-area:1/4">LLM + code</b>
<b style="grid-area:3/5">SLM + instruction</b>
<b style="grid-area:2/6">LLM + SLM</b>
<b style="grid-area:1/7">LLM</b>
</div>
<div class="cost-map-axis"><span>Explicit</span><span>Implicit</span></div>
</figure>

I'd start on the right while I don't know the rules, and move left when the same choice keeps coming back.

You can also combine them. A **model cascade** tries the cheapest way first and moves up only when it isn't sure.

```mermaid
flowchart TD
    R["Try the exact rules"] -->|"One answer"| U["Use the answer"]
    R -->|"Several, or none"| J["Ask Jev"]
    J -->|"Sure"| U
    J -->|"Not sure"| L["Ask a larger<br/>model"]
    L -->|"Sure"| U
    L -->|"Not sure"| P["Ask a person"]
```

I haven't tried either use of Jev yet, and I found no paper that covers both. These cover parts of the idea.

| Paper | The useful part |
| --- | --- |
| [Word meanings](https://arxiv.org/abs/2511.16577) | For use 1. Rules list the possible meanings, and a language model picks one |
| [Sentence structure](https://arxiv.org/abs/2602.12170) | For use 2. A grammar builds the trees, and a language model helps choose the right one |
| [SGLang](https://arxiv.org/abs/2312.07104) | A program can make a model pick from a fixed list |
| [Meaning-typed programming](https://arxiv.org/abs/2405.08965) | The names in your code tell the model what you mean |
| [AgentModernize](https://arxiv.org/abs/2605.17535) | Rules from old code go into a graph you can check before new code is written. Tested on eight made-up cases |
| [Limits of Jev](https://arxiv.org/abs/2610.33775) | Larger models repeated almost all of its confident mistakes, so check the result with tests too |

### Document updates in RAG, CAG and KAG

These are three ways to give a language model your documents. They differ most when a fact changes, such as when a service moves to another team.

| Way | How it works | When I'd try it | When a fact changes |
| --- | --- | --- | --- |
| **[Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401)** | Searches for relevant passages as the question comes in | A large collection of team handbooks | Update the passage in the search index |
| **[Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605)** | Loads the material in advance and reuses the model's saved calculations | One short manual that rarely changes | Rebuild the saved calculations |
| **[Knowledge-augmented generation (KAG)](https://arxiv.org/abs/2409.13731)** | Connects a graph of facts, a map of what belongs to what, to the source passages | The answer takes two steps, such as from a service to its team and then to that team's rules | Update the link in the graph |

## Everyday devices as sensors

### Movement from one phone

[phyphox](https://phyphox.org/) is a free app from RWTH Aachen University that uses your phone's sensors for physics experiments. It can measure things like motion, sound and magnetic field. So you can find out how much a machine shakes, for example, and you don't have to buy a sensor.

Install the app, open an experiment and press play. If you turn on remote access, you can see the values on a computer on the same network. The app warns you to do this only on a trusted network. A program can read those values too, so you can build something of your own on top.

**What if a small script passed those values to ChatGPT or Claude?** The script would do the math, and the model would say what the numbers mean. The values in this picture are made up.

![Three made-up motion readings over two seconds, each with what a model could say. A tap is one short spike, "One quick tap." A shake goes up and down many times, "Someone is shaking it." A drop falls to zero for 0.4 seconds and then spikes, "It fell about 80 cm."](./interesting-things-in-december-2026/phone-sensors.svg)

I'd start with my washing machine. Is it shaking more than usual? A model that also takes sound and video, such as [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), might go further. What number did I roll, judging by the sound of the dice? What am I saying in a video with no sound?

### Earthquakes from many phones

One phone can't tell an earthquake from a passing truck. Many phones together can check. [Android's earthquake alerts](https://www.science.org/doi/10.1126/science.ads4779) use this idea, and so does [MyShake](https://arxiv.org/abs/1909.08136), an app from UC Berkeley. Each phone notices shaking by itself, and a server checks whether other phones nearby felt it too.

![Two maps of the same phones. When one phone feels shaking, the answer is "Probably a passing truck." When many phones around one point feel it, the answer is "Probably an earthquake."](./interesting-things-in-december-2026/many-phones.svg)

I'd try a small version at home, with a sensor app on three phones. Could they tell a slammed door from someone walking past?

### Sound from a silent video

[Side Eye](https://arxiv.org/abs/2301.10056) is a research project that finds traces of sound in a silent video. A phone's camera reads each picture one line at a time. A loudspeaker on the same table shakes the lens a little, so each line lands in a slightly different place. Side Eye used those shifts to recognize spoken digits from the loudspeaker, and the camera only needed to film a ceiling.

![With no sound, straight lines in the picture stay straight. When sound plays, the lines bend. Reading the bend from top to bottom gives part of the sound.](./interesting-things-in-december-2026/silent-video.svg)

So removing the sound from a video may not remove all of it.

### Body poses from Wi-Fi

People change the Wi-Fi signals in a room when they move. [Researchers trained a model](https://arxiv.org/abs/2301.00250) to turn those changes into body poses. It learned from video and Wi-Fi together. After that, it needed only the Wi-Fi.

![Three made-up Wi-Fi signals. A flat signal means nobody is there. A signal that goes up and down means someone is walking. A signal that moves to a new level means someone raised both arms.](./interesting-things-in-december-2026/wifi-pose.svg)

The model did worse in a room layout it hadn't seen before. To try Wi-Fi sensing at home, I'd look at [RuView](https://github.com/ruvnet/RuView), an open-source project that uses small Wi-Fi boards to detect people, movement and breathing. The cheapest way to start is one ESP32-S3 board, which costs about $9. Its README says that body poses from a single board don't work well yet.

## Open tools for voice, video, animation and music

**Open** here means that the code is public. Some of the tools still limit paid use. I read each project's page, but I haven't installed any of them yet.

Some tools start with the command `npx skills add`, which needs Node.js. It gives a coding agent, such as Claude Code or Codex, the tool's instructions, called a **skill**. After that, you ask for what you want in plain words.

### How many tools there are

On December 27, I searched GitHub for public projects that started in the past 12 months and have at least 1,000 stars. I kept the 249 that make or edit voice, video, animation, music or sound, and sorted them by hand.

![A dot chart of 249 projects by number of GitHub stars. Video has 118 tools, animation has 64, voice has 46, and music and sound has 21. Most have fewer than 5,000 stars. HyperFrames and VoiceStudio have more than 100,000. ACE Music leads music with about 8,300.](./interesting-things-in-december-2026/creative-tools.svg)

**Video has almost half of the tools. Music and sound has the fewest.** Stars show attention. They don't show that a tool works well. So I used them only to choose the first tool in each table below. I chose the other two because they work differently.

### Voices from text

These help when you want a voice for a video or an audiobook and can't record every line yourself. All three can copy a voice. Pocket TTS has a demo you can try in the browser.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Copies a voice, reads text aloud, dubs videos and types what I say. One free app does all of it on my own computer | Install the desktop app | [Windows guide](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/windows.md) |
| **[Mimvox](https://github.com/tarpetos/mimvox)** | Copies my own voice from about 10 seconds of speech, then reads any text with it in 70 languages. It can also train on more recordings, so it sounds closer to me | Install the app, press **Run setup** and add a recording. A graphics card or an Apple Silicon Mac is recommended | [Usage guide](https://github.com/tarpetos/mimvox/blob/master/docs/usage.md) |
| **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | Reads text aloud and copies a voice on a normal computer, with no graphics card. It knows seven European languages | Try the demo in a browser. Then run `uvx pocket-tts generate`, which needs [uv](https://docs.astral.sh/uv/), a tool for running Python programs | [Demo](https://kyutai.org/pocket-tts) |

**Copy only your own voice, or a voice whose owner has said yes.** For paid work, Mimvox sells a license. VoiceStudio's default voice model is for noncommercial use.

### Videos from a prompt

Each of these makes a video for someone who doesn't know how to edit one.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | An agent writes a web page, and the tool turns it into a video. So I can change one title without making the whole video again | Use the [browser version](https://hyperframes.studio/agent) with a free account, or run `npx skills add heygen-com/hyperframes` | [Quickstart](https://hyperframes.heygen.com/quickstart), [examples](https://hyperframes.heygen.com/examples) |
| **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** | Plans the video, writes the script, makes the pictures and adds a voice and music. It asks me before each big choice and tells me the cost first. It also works with only free tools | Download the Studio app, or open the code in a coding agent and describe the video | [Project site](https://openmontage.video/) |
| **[LumReels](https://github.com/lumtekvn/lumreels)** | Writes a new animated scene for a short text, in one of 160+ styles, with an English or Vietnamese voice. The music and the voice are made on my own computer | Run the installer from the project page, then connect an AI model such as Claude, or a free one with Ollama, which runs models on my own computer | [Project page](https://github.com/lumtekvn/lumreels#readme) |

### Motion from code

You need img2threejs when you have a photo of an object and want a 3D model of it. The other two make explainers and small animations. AI video models often get words and numbers wrong, but here a coding agent writes code that draws the picture. So the text stays exact, and you can change one detail later.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[img2threejs](https://github.com/img2threejs/img2threejs)** | Writes code for a 3D model from one photo, part by part, and compares each step with the photo. It has to guess the back, because the photo doesn't show it | On macOS or Linux, paste its setup prompt into the agent, then add a photo | [Install guide](https://github.com/img2threejs/img2threejs/blob/main/docs/INSTALL.md) |
| **[Explainer Video](https://github.com/doorlessai/explainer-video)** | Makes short explainers in the styles of popular YouTube channels. There's no bill from a video model | Run `npx skills add doorlessai/explainer-video`, then name a style from the gallery | [Style gallery](https://doorlessai.github.io/explainer-video/) |
| **[Text-to-Lottie](https://github.com/diffusionstudio/lottie)** | Makes small moving pictures for apps and websites. They're saved as Lottie, a small animation file that I can still edit in After Effects | Run `npx skills add diffusionstudio/lottie`, then describe the animation. Adding an SVG picture gives better results | [Prompt guide](https://github.com/diffusionstudio/lottie#prompt-guide) |

With Explainer Video, I'd change the style enough that nobody thinks a real channel made my video. Text-to-Lottie has had no update since July, so I'd first check that it still works.

### Songs and sheet music

Maybe you want music for your own video. Or you want to learn a song that you only have as a recording. One writes a song, one listens to a song, and one lets you build a song in code.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)** | Writes a whole song, with or without singing, from a short description. I can edit the melody and chords too | Install the desktop app. A graphics card or an Apple Silicon Mac is best. Without one, it can use an online service | [Samples](https://ace-music.github.io/ACE-Music-V1-Flash/), [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md) |
| **[MuScriptor](https://github.com/muscriptor/muscriptor)** | Listens to a recording with several instruments and writes the sheet music, or a MIDI file you can edit | Use the [web version](https://muscriptor.kyutai.org) and add a recording | [Paper](https://arxiv.org/abs/2607.08168) |
| **[Walzer](https://github.com/DominikScholz/walzer)** | Plays a song written in a few lines of JavaScript, in the browser or inside your own app. So a game can carry a small text file instead of a big audio file. It's new, and the language may still change | Open the [browser editor](https://dominikscholz.github.io/walzer/), change a note and listen | [Language guide](https://github.com/DominikScholz/walzer/blob/main/docs/API.md) |

MuScriptor's model is for noncommercial use. ACE Music's [license](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE) allows paid work, but not everything. For example, you need a separate license to sell music generation as a service.

## Web apps for agents

### Browser tools with WebMCP

[WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser feature that lets a website offer its functions to an AI agent. Today, an agent that uses your site has to look at the page and click like a person. If you move a button, it can get lost. With WebMCP, the agent calls a function, and the site's own code does the work.

For example, [Aisle](https://devpost.com/software/aisle-ai-wedding-seating) gives a host and an agent a shared wedding seating chart. This is how a site like that could work.

```mermaid
%%{init: {"sequence": {"width": 100, "actorMargin": 30}}}%%
sequenceDiagram
    participant P as Person
    participant A as Agent
    participant S as Website
    S-->>A: Offers "move"
    P->>A: Move Anna to Tom
    A->>S: Calls "move"
    S-->>P: Shows the new chart
```

[JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html) does something similar for code in a notebook. Both entered the [OpenAI WebMCP Challenge](https://openai.com/webmcp-challenge/).

The usual way to give an agent tools is MCP, a separate program. By itself, it doesn't know who is logged in or what's on the screen. WebMCP runs inside the open page, which already knows both.

In your page's JavaScript, you describe a function and its inputs with `window.toolManager.registerTool`, as in [this example](https://github.com/webmachinelearning/webmcp#quick-start). It works in ChatGPT's desktop app and in Opera's AI browsers. In Chrome, you need to turn on a test setting first. The page can change while the agent is thinking, so I'd start with a function that only shows a preview, and let the person confirm it.

### Website usability for agents with Ora

[Ora](https://ora.ai/) has a scanner that checks how well AI agents can find and use your website. Some of your visitors are now agents, and a site can look fine to people and still be impossible for them. Most other checks look at speed or at how people use a page.

Type your address into the scanner on the homepage. After about 30 seconds, you get a score out of 100 and a list of what to fix first. The scan is free and needs no account, but it can't see pages behind a login. To learn more, take Ora's DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction).

A good score doesn't prove that an agent can finish a real job, so I'd also try one by hand. If my site sold software plans, I'd ask an agent to select the cheapest plan that includes data export, and stop before buying.

### Command approval in Codex App Server

[Codex App Server](https://learn.chatgpt.com/docs/app-server) is the interface for building your own app around Codex, OpenAI's coding agent. With it, Codex can work inside your own product, such as an editor in the browser, and not in a separate terminal. You install Codex and start the server with `codex app-server`. Your app then sends it messages to start a conversation and show the progress.

The part I like most is that Codex can stop and ask your app before it runs a command. If your app only started Codex in the background and read its output, you'd have to build that yourself. Here's one possible run with approval turned on. A **turn** is one request to Codex.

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

The developer needs enough information to decide. If the request includes the folder, I'd show it next to the command, because the same command can do very different things in two folders. I'd build the **decline** button first and check that the command really didn't run.

## Tools for coding agents

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Beads and Gas Town</span>

[Beads](https://beads.gascity.com/) is an issue tracker for coding agents. An agent usually keeps its plan in the conversation or in a text file. When the session ends, it forgets what's done and what has to wait.

In Beads, you record which task has to wait for another, and `bd ready` lists only the tasks you can start right now. To use it, run `brew install beads`, then `bd init` in your project. This also tells your coding agent how to use it. The tasks live in a small database in your project, so they're still there after a crash. If several agents will work at once, use `bd init --server`, because the normal setup lets only one program write at a time.

[Gas Town](https://github.com/gastownhall/gastown) is built on Beads. It coordinates many coding agents and keeps track of their work, even when an agent restarts. Steve Yegge explains the idea in [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04). The team now recommends its newer tool, [Gas City](https://github.com/gastownhall/gascity), which includes Gas Town and lets you mix different coding agents. Install it with `brew install gascity`. With one or two agents, Beads alone is enough.

### A Beads replay in four tasks

I tried `bd ready`, the Beads command that lists the tasks you can start now. My test project, a small upload feature, had four tasks: agree on the API, build the client, build the server and test the upload. The client and the server wait for the API, and the test waits for both.

I closed one task at a time and recorded the list. I did this twice, once finishing the client first and once the server first. The replay below shows both runs. Press **Step** three times. Then switch to **Server first** and do the same.

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

In both runs, at most two tasks were ready at once. So in this little project, **ten coding agents have exactly as much ready work as two**. Before adding agents, I'd look at how often `bd ready` shows work that nobody has taken.

### <span id="comparing-designs-with-archify">Diagrams from a description with Archify</span>

[Archify](https://github.com/tt-a1i/archify) is a skill, a set of instructions for a coding agent. You describe something, and your agent turns it into an interactive diagram. You don't need a codebase, so you can draw a system before anyone builds it.

The agent doesn't draw the picture itself. It writes a small JSON file that says, for example, that the API calls the database. Archify's own code draws and checks it, so a mistake comes back as an error the agent can fix. At the end, you have one HTML file to open.

To install it, give your agent the one-line prompt from the [project page](https://github.com/tt-a1i/archify#start). Then say what to draw, as in this example from the project.

```text
Use Archify to draw:
Browser -> API -> Redis cache
-> PostgreSQL fallback.
```

You can name one of the ten types below, or let the agent choose. The [gallery](https://archify.si/gallery) has examples.

| To show | Ask for |
| --- | --- |
| Parts of a system | Architecture |
| Steps and approvals | Workflow |
| Who calls whom, in order | Sequence |
| Where data moves | Data flow |
| How a status changes | Lifecycle |
| Database tables | ERD |
| Classes and interfaces | Class |
| What contains what | Tree |
| When things happened | Timeline |
| Where the time went | Waterfall |

Keep each diagram small. For classes, [Archify's guide](https://github.com/tt-a1i/archify/blob/main/archify/references/authoring-defaults.md) suggests four to six main ones, so name one module. To learn a whole codebase, I'd use [Understand Anything](https://github.com/Egonex-AI/Understand-Anything), which maps every file and answers questions about them.

Archify can also answer a question as one page, and one user made a [four-day trip plan](https://archify.si/cases/community/shanghai-citywalk.html) with it. I used it to compare two ways to import an uploaded file. It showed that one could start before the upload had finished.

### Review coverage in Codex Security

[Codex Security](https://github.com/openai/codex-security) finds security problems in code, checks that they're real and helps fix them. Many scanners look for known patterns and give you a long list of warnings, and somebody has to work out which ones are real. Here, an AI model reads the code and tries to prove each problem before it reports it.

There are three commands to start with. Run `npm install --global @openai/codex-security`, then `cs login`, and `cs scan .` in your project. You get a report as a Markdown file. The model's work costs money or uses up your plan, so for daily work, `cs scan . --diff origin/main` checks only what you changed.

It also [saves which code it was asked to check](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#understand-scan-scope-and-follow-up-work). That matters when you compare two scans. Suppose ten problems in one scan fall to two in the next. Were the other eight fixed, or was their folder just not scanned?

## Backend tools

### Job batches in Laravel

[Laravel](https://laravel.com/) is a PHP framework for building web apps. Here I look at its [job batching](https://laravel.com/php/docs/queues#job-batching). Say a user uploads a list of orders. If the page has to wait until every row is saved, a big file can time out. With a batch, you split the import into jobs, small background tasks, and Laravel keeps count of them.

That count is the difference from an ordinary background job. You can show real progress and tell the user when it's done. In a Laravel project, `php artisan make:queue-batches-table` and `php artisan migrate` create the table it needs. Then send your jobs with `Bus::batch`.

Decide early what one bad row should do. By default, one failed job marks the whole batch as cancelled. The waiting jobs still run, though, unless each one checks for that. With `allowFailures`, the batch isn't cancelled. A job can also stop halfway and run again, so I'd use the order ID as a unique key. Then a repeated row can't create a second order.

### Workflow recovery in Temporal

[Temporal](https://temporal.io/) is a platform for code that has to carry on after a crash. You write a job as ordinary code, called a **workflow**, and Temporal records its history. If the program crashes, another copy runs the workflow again from the start, but takes the results of finished steps from the history. So it gets back to the same place without doing them twice.

That matters for jobs that last for days, such as one that waits for a person's approval. With a normal program, you'd have to save and restore every step yourself.

On a Mac, `brew install temporal` and then `temporal server start-dev` give you a test server. You can run one of the [samples](https://github.com/temporalio/temporal#run-the-samples) on it.

Because it runs again, the workflow must make the same choices every time. So anything that can change, such as a web request or a question to an AI model, goes into a separate step called an **activity**. If the crash comes before its result is saved, [an activity can run twice](https://docs.temporal.io/activity-definition), so give what it sends a unique key. Then the other system can ignore a repeat.

### Small files in SeaweedFS

[SeaweedFS](https://seaweedfs.com/) is a file system that spreads files over many servers. The whole thing is a single program called `weed`. You download it and start it with the short command on the [project page](https://github.com/seaweedfs/seaweedfs#quick-start). It accepts the same requests as Amazon S3, a common file storage service, so you can test it with the tools you already have.

A small team can stay with ordinary storage until that gets slow or expensive. That happens with millions of small files, such as screenshots and logs, because opening each one takes several steps on the disk. SeaweedFS packs many of them into a few big files and keeps a small list in memory that says where each one starts. So it needs only one read from the disk. If you mostly store a few very large files, you don't need this.

## Why I'd start with Beads

If I had only one afternoon, I'd pick **Beads**. It can tell me what I can start next, and when more agents won't help. In the [coding contest I joined this year](/chlog/blog/toward_an_agent_fleet/), I watched our score, how many credits we spent on model calls and how much time we had left. Finding out what to start next uses some of that time, and Beads could save it.

I could ask a language model to work that out each time. But the tracker already knows which task waits for which, so I'd let it apply those rules. A person would still choose which job matters most.

This week I'd take four tasks from a real project, record what depends on what and run `bd ready`. Then I'd compare the list with what my teammates say they can start.
