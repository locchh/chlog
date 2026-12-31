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

The projects below are separate, so skip to the ones you need. They cover [code](#desktop-interfaces-and-code-ports), [proofs](#machine-checked-proofs), [models](#models-for-data-and-code), [sensors](#everyday-devices-as-sensors), [voice, video and music](#open-tools-for-voice-video-animation-and-music), [web apps for agents](#web-apps-for-agents), [coding agents](#tools-for-coding-agents) and [backends](#backend-tools). Where I tried something myself, I say so.

## Desktop interfaces and code ports

### <span id="cpui-draws-a-desktop-app-on-the-cpu">Window updates in CPUI</span>

[CPUI](https://cpui.io/) is a toolkit for building native desktop apps in Rust. The top of its homepage looks like a screenshot, but it's a working demo you can type into.

Its interface is **immediate-mode**. You write one function that describes the whole window from the current data, and CPUI runs it again on each update. In a log viewer, that function finds the matching rows, shows them and counts them, so no separate counter can go out of date. The cost can be speed. With a million log lines, I'd time the filtering before choosing it.

### <span id="go-anything-replays-a-javascript-search">Search scores in Go Anything</span>

[Go Anything](https://go-anything.com/) helps you or your coding agent move an app to Go and check that it still behaves the same. It runs the same inputs through the old and the new code, and compares the answers. The new version is called a **port**, and it's done only when every answer matches.

For example, the team [moved the scoring code of Fuse.js](https://github.com/boracomet/go-anything/blob/main/demo/real-world/fuse-go/README.md), a JavaScript search library. Most scores matched. The rest had a tiny difference, because the two languages calculate powers in slightly different ways. The team changed that calculation, and then every score matched. You can see both versions on the homepage, under **First port** and **After the fix**. The tool itself is still being built.

### Test inputs in rust-anything

[rust-anything](https://github.com/erkamyaman/rust-anything) helps you move code to Rust and checks it against the original. Go Anything does the same for Go, and it started as a port of this tool.

Its [first tutorial](https://github.com/erkamyaman/rust-anything/blob/main/docs/examples/first-port.md) includes a wrong version on purpose. The original function checks whether a string **contains** an `@`. The wrong one checks whether it **starts with** one. Test `plain` and `@ab`, and the two versions agree. Only `a@b` shows the mistake. So what matters is finding the inputs that can tell the two versions apart.

## Machine-checked proofs

### List reversal in Lean

[Lean](https://lean-lang.org/) is a programming language where you can also write proofs, and the computer checks them. I tried it with a function that reverses a list. My first claim was that reversing a list twice gives back the original.

```lean
def flipList (xs : List Nat) := xs.reverse

theorem twice (xs : List Nat) :
    flipList (flipList xs) = xs := by
  simp [flipList]
```

Lean accepted the proof, but the claim is weaker than it looks. Open [the example in Lean's playground](https://live.lean-lang.org/#code=def%20flipList%20%28xs%20%3A%20List%20Nat%29%20%3A%3D%20xs.reverse%0A%0Atheorem%20twice%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28flipList%20xs%29%20%3D%20xs%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A%0Atheorem%20headGoesLast%20%28x%20%3A%20Nat%29%20%28xs%20%3A%20List%20Nat%29%20%3A%0A%20%20%20%20flipList%20%28x%20%3A%3A%20xs%29%20%3D%20flipList%20xs%20%2B%2B%20%5Bx%5D%20%3A%3D%20by%0A%20%20simp%20%5BflipList%5D%0A) and replace `xs.reverse` on the first line with `xs`. Now the function does nothing, and this proof still passes. The playground has a second claim that catches the change. It says that the first item must end up at the back. For me, choosing the right claim took more thought than the proof.

### Proofs and compilation in Rattle

[Anthropic's Rattle](https://github.com/anthropics/rattle/tree/main) is an experimental language that looks like Rust. Each function declares what its callers must guarantee and what it promises in return. For example, if the caller proves that a position in a list is in range, the function doesn't have to check it again while the program runs. The project aims to carry those guarantees down to the program you run.

You still have to ask for the right promise. A program can be proved never to read past the end of a message, and still return half a message as if it were whole. Rattle is a research preview. It isn't maintained, and the team says not to deploy it.

## <span id="models-for-data-and-code">Models for tables, choices and documents</span>

### <span id="how-tabpfn-scales-across-custom-datasets">Predicting from a table with TabPFN</span>

[TabPFN](https://github.com/PriorLabs/tabpfn) is a model for tables that is already trained. You give it rows with known answers, and it predicts the answers for new rows without a new training run.

Here's an example of my own. Say my software serves a hundred shops, and each one wants to know how long a parcel will take. With a conventional model like XGBoost, I'd have to train and check one model per shop. With TabPFN, I'd only change the examples.

By default, it goes back through the examples each time it predicts. So XGBoost may be cheaper for a shop that needs many predictions. To find out, I'd hide one shop's last month and compare the two.

The version you can download, 3.5, is free to test, but a paid service needs a commercial [license](https://github.com/PriorLabs/TabPFN#license).

### Three ideas for using Jev

[Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) from TypeSafe is a model that decides instead of writing. I give it a question and a fixed list of choices, and it returns a probability for each one. I'd like to try it in three places.

| Idea | Example | Who makes the list |
| --- | --- | --- |
| **Classifier** | Is this message a refund, a bug or a question? | I write it |
| **Lexer, parser or compiler** | In `show bugs from May`, is May a person or a month? | The tool's exact rules find it |
| **Hybrid language** | Ordinary code plus a `decide` keyword. Jev picks which branch runs | The programmer writes it in the code |

In the second one, a **lexer** labels words and a **parser** works out how they fit together. If their rules leave more than one reading, Jev picks the one that was meant. I call this a **semantic lexer**.

```mermaid
flowchart TD
    A["Text"] --> B["Exact rules find every valid reading"]
    B --> C{"How many are there?"}
    C -->|"None"| D["Show an error"]
    C -->|"One"| E["Use it"]
    C -->|"Several"| F{"Jev: which one was meant?"}
    F -->|"It's sure enough"| E
    F -->|"It isn't"| G["Ask the person"]
```

So far I've tested only the rules, with [Lark](https://github.com/lark-parser/lark/blob/master/docs/parsers.md), a Python library. It found both readings of `show bugs from May`. Jev could still pick the wrong one, but never one that the rules forbid. In a compiler, the rules would list the possible fixes for an error and Jev would rank them.

Others have built parts of this with large language models, which choose [the meaning of a word](https://arxiv.org/abs/2511.16577), [the reading of a sentence](https://arxiv.org/abs/2602.12170) or [one option inside a program](https://arxiv.org/abs/2312.07104). [Jac](https://arxiv.org/abs/2405.08965) is a language with a keyword for calling one. Jev's makers say it's much faster than those models and can say when it isn't sure.

### Document updates in RAG, CAG and KAG

These are three ways to give a language model your documents. They differ most when a fact changes, such as when a service moves to another team.

| Way | How it works | When I'd try it | When a fact changes |
| --- | --- | --- | --- |
| **[Retrieval-augmented generation (RAG)](https://arxiv.org/abs/2005.11401)** | Searches for relevant passages as the question comes in | A large collection of team handbooks | Update the passage in the search index |
| **[Cache-augmented generation (CAG)](https://arxiv.org/abs/2412.15605)** | Loads the material in advance and reuses the model's saved calculations | One short manual that rarely changes | Rebuild the saved calculations |
| **[Knowledge-augmented generation (KAG)](https://arxiv.org/abs/2409.13731)** | Connects a graph of facts, a map of what belongs to what, to the source passages | The answer takes two steps, such as from a service to its team and then to that team's rules | Update the link in the graph |

## Everyday devices as sensors

### Movement from one phone

[phyphox](https://phyphox.org/) is a free app from RWTH Aachen University that uses your phone's sensors for physics experiments. It can measure things like motion, sound and magnetic field. With remote access turned on, a computer on the same network can ask the app for its latest values. The app warns you to do this only on a trusted network.

**What if a small script passed those values to ChatGPT or Claude?** The script would do the math, and the model would say what the numbers mean. The values in this picture are made up.

![Three made-up motion readings over two seconds, each with what a model could say. A tap is one short spike, "One quick tap." A shake goes up and down many times, "Someone is shaking it." A drop falls to zero for 0.4 seconds and then spikes, "It fell about 80 cm."](./interesting-things-in-december-2026/phone-sensors.svg)

I'd start with my washing machine. Is it shaking more than usual? A model that also takes sound and video, such as [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), might go further. What number did I roll, judging by the sound of the dice? What am I saying in a video with no sound?

### Earthquakes from many phones

One phone can't tell an earthquake from a passing truck. Many phones together can check. [Android's earthquake alerts](https://www.science.org/doi/10.1126/science.ads4779) use this idea, and so does [MyShake](https://arxiv.org/abs/1909.08136) from UC Berkeley. Each phone notices shaking by itself, and a server checks whether other phones nearby felt it too.

![Two maps of the same phones. When one phone feels shaking, the answer is "Probably a passing truck." When many phones around one point feel it, the answer is "Probably an earthquake."](./interesting-things-in-december-2026/many-phones.svg)

I'd try a small version at home, with a sensor app on three phones. Could they tell a slammed door from someone walking past?

### Sound from a silent video

[Side Eye](https://arxiv.org/abs/2301.10056) is a research project that finds traces of sound in a silent video. A phone's camera reads each picture one line at a time. A loudspeaker on the same table shakes the lens a little, so each line lands in a slightly different place. Side Eye used those shifts to recognize spoken digits from the loudspeaker, and the camera only needed to film a ceiling.

![With no sound, straight lines in the picture stay straight. When sound plays, the lines bend. Reading the bend from top to bottom gives part of the sound.](./interesting-things-in-december-2026/silent-video.svg)

So removing the sound from a video may not remove all of it.

### Body poses from Wi-Fi

People change the Wi-Fi signals in a room when they move. [Researchers trained a model](https://arxiv.org/abs/2301.00250) to turn those changes into body poses. It learned from video and Wi-Fi together. After that, it needed only the Wi-Fi.

![Three made-up Wi-Fi signals. A flat signal means nobody is there. A signal that goes up and down means someone is walking. A signal that moves to a new level means someone raised both arms.](./interesting-things-in-december-2026/wifi-pose.svg)

The model did worse in a room layout it hadn't seen before. To try Wi-Fi sensing at home, I'd look at [RuView](https://github.com/ruvnet/RuView), an open-source project that uses small Wi-Fi boards to detect people, movement and breathing. Its README says that body poses from a single board don't work well yet.

## Open tools for voice, video, animation and music

**Open** here means that the code is public. Some of the tools still limit paid use. I read each project's page, but I haven't installed any of them yet.

Some tools start with the command `npx skills add`, which needs Node.js. It gives a coding agent, such as Claude Code or Codex, the tool's instructions, called a **skill**. After that, you ask for what you want in plain words.

### How many tools there are

On December 27, I searched GitHub for public projects that started in the past 12 months and have at least 1,000 stars. I kept the 249 that make or edit voice, video, animation, music or sound, and sorted them by hand.

![A dot chart of 249 projects by number of GitHub stars. Video has 118 tools, animation has 64, voice has 46, and music and sound has 21. Most have fewer than 5,000 stars. HyperFrames and VoiceStudio have more than 100,000. ACE Music leads music with about 8,300.](./interesting-things-in-december-2026/creative-tools.svg)

**Video has almost half of the tools. Music and sound has the fewest.** Stars show attention. They don't show that a tool works well. So I used them only to choose the first tool in each table below. The other two work in a different way.

### Voices from text

All three can copy a voice. Pocket TTS has a demo you can try in the browser.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Copies a voice, reads text aloud, dubs videos and types what I say | Install the desktop app | [Windows guide](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/windows.md) |
| **[Mimvox](https://github.com/tarpetos/mimvox)** | Copies my own voice, then reads any text with it in 70 languages | Install the app, press **Run setup** and add a recording. A graphics card or an Apple Silicon Mac is recommended | [Usage guide](https://github.com/tarpetos/mimvox/blob/master/docs/usage.md) |
| **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | Reads text aloud and copies a voice on a normal computer, with no graphics card | Try the demo in a browser. Then run `uvx pocket-tts generate`, which needs [uv](https://docs.astral.sh/uv/), a tool for running Python programs | [Demo](https://kyutai.org/pocket-tts) |

**Copy only your own voice, or a voice whose owner has said yes.** For paid work, Mimvox sells a license. VoiceStudio's default voice model is for noncommercial use.

### Videos from a prompt

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[HyperFrames](https://github.com/heygen-com/hyperframes)** | An agent writes a web page, and the tool turns it into a video | Use the [browser version](https://hyperframes.studio/agent) with a free account, or run `npx skills add heygen-com/hyperframes` | [Quickstart](https://hyperframes.heygen.com/quickstart), [examples](https://hyperframes.heygen.com/examples) |
| **[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** | Plans the video, writes the script, makes the pictures and adds a voice and music | Download the Studio app, or open the code in a coding agent and describe the video | [Project site](https://openmontage.video/) |
| **[LumReels](https://github.com/lumtekvn/lumreels)** | Turns a short text into a video in one of 160+ styles, with an English or Vietnamese voice | Run the installer from the project page, then connect an AI model such as Claude, or a free one with Ollama, which runs models on my own computer | [Project page](https://github.com/lumtekvn/lumreels#readme) |

### Motion from code

All three use a coding agent.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[img2threejs](https://github.com/img2threejs/img2threejs)** | Builds a 3D model from one photo, ready to animate on a web page | On macOS or Linux, paste its setup prompt into the agent, then add a photo | [Install guide](https://github.com/img2threejs/img2threejs/blob/main/docs/INSTALL.md) |
| **[Explainer Video](https://github.com/doorlessai/explainer-video)** | Makes short explainers in the styles of popular YouTube channels | Run `npx skills add doorlessai/explainer-video`, then name a style from the gallery | [Style gallery](https://doorlessai.github.io/explainer-video/) |
| **[Text-to-Lottie](https://github.com/diffusionstudio/lottie)** | Makes small moving pictures for apps and websites | Run `npx skills add diffusionstudio/lottie`, then describe the animation. Adding an SVG picture gives better results | [Prompt guide](https://github.com/diffusionstudio/lottie#prompt-guide) |

With Explainer Video, I'd change the style enough that nobody thinks a real channel made my video. Text-to-Lottie has had no update since July, so I'd first check that it still works.

### Songs and sheet music

One writes a song, one listens to a song, and one lets you build a song in code.

| Tool | What it does | How to start | Learn more |
| --- | --- | --- | --- |
| **[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)** | Writes a whole song, with or without singing, from a short description | Install the desktop app. It needs a graphics card | [Samples](https://ace-music.github.io/ACE-Music-V1-Flash/), [install guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md) |
| **[MuScriptor](https://github.com/muscriptor/muscriptor)** | Listens to a recording and writes the sheet music | Use the [web version](https://muscriptor.kyutai.org) and add a recording | [Paper](https://arxiv.org/abs/2607.08168) |
| **[Walzer](https://github.com/DominikScholz/walzer)** | Plays a song written in a few lines of JavaScript, in the browser or inside your own app | Open the [browser editor](https://dominikscholz.github.io/walzer/), change a note and listen | [Language guide](https://github.com/DominikScholz/walzer/blob/main/docs/API.md) |

MuScriptor's model is for noncommercial use. ACE Music's [license](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE) allows paid work, but not everything. For example, you need a separate license to sell music generation as a service.

## Web apps for agents

### Browser tools with WebMCP

[WebMCP](https://github.com/webmachinelearning/webmcp) is an experimental browser feature. A site can describe a JavaScript function and the inputs it takes, and make it available to an agent. The site's own code still performs the action. The aim is to be more reliable than an agent clicking through the page.

Two entries in the [OpenAI WebMCP Challenge](https://openai.com/webmcp-challenge/) show what this looks like. [JupyterLite WebMCP](https://jupyterlite-web-mcp.vercel.app/lab/index.html) lets an agent work with the code you've selected in a notebook. [Aisle](https://devpost.com/software/aisle-ai-wedding-seating) gives a host and an agent a shared wedding seating chart. The page can change while the agent is thinking, so the agent could act on something old. I'd start with a function that only shows a preview.

### Website usability for agents with Ora

[Ora](https://ora.ai/) studies how agents discover and use web services, and its homepage can scan your site. Its DeepLearning.AI course, [Adapting Web Applications for AI Agents](https://www.deeplearning.ai/courses/adapting-web-applications-for-ai-agents/lesson/ldoxcw/introduction), goes from scoring a real site to changing it and testing the result.

If my site sold software plans, I'd ask an agent to select the cheapest plan that includes data export, and stop before buying. Each mistake would point to something to change in the site.

### Command approval in Codex App Server

[Codex App Server](https://learn.chatgpt.com/docs/app-server) is the interface for building your own app around Codex, OpenAI's coding agent. For example, an editor in the browser can start a conversation, show the progress and ask the developer to approve a command.

The approval is the most useful part, because the agent has to stop and wait for a person. If the request includes the folder, I'd show it next to the command, because the same command can do very different things in two folders. I'd build the **decline** button first and check that the command really didn't run.

## Tools for coding agents

### <span id="gas-town-and-beads-coordinate-coding-agents">Task dependencies in Gas Town and Beads</span>

[Gas Town](https://github.com/gastownhall/gastown) coordinates many coding agents and keeps track of their work, even when an agent restarts. Steve Yegge explains the idea in [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04). The team now recommends installing [Gas City](https://github.com/gastownhall/gascity), its newer tool. It includes Gas Town and lets you mix different coding agents.

Underneath is [Beads](https://beads.gascity.com/), an issue tracker for coding agents that you can also use on its own. You record which task has to wait for another. Then `bd ready` lists the tasks you can start right now.

### A Beads replay in four tasks

I tried `bd ready`, the Beads command that lists the tasks you can start now. My project had four tasks: agree on the API, build the client, build the server and test the upload. The client and the server wait for the API, and the test waits for both. I closed one task at a time and recorded the list. I did this twice, finishing the client first and then the server first. Press **Step** three times. Then switch to **Server first** and do the same.

<beads-replay>Enable JavaScript to replay both runs. The results are described below.</beads-replay>
<script type="module" src="/chlog/december-2026/beads.js"></script>

In both runs, at most two tasks were ready at once. So in this little project, **ten coding agents have exactly as much ready work as two**. Before adding agents, I'd look at how often `bd ready` shows work that nobody has taken.

### Comparing designs with Archify

[Archify](https://github.com/tt-a1i/archify) is a skill, a set of instructions for a coding agent. With it, the agent turns an idea, a document or a codebase into an interactive diagram. It can also compare two versions of an architecture diagram and show what changed.

I used it to compare two designs for importing an uploaded file, and it showed that the only difference was one arrow. In the first design, the server plans the import before the file arrives, so it could go looking for a missing file. In the second, the file storage starts the import once the file is there.

### Review coverage in Codex Security

[Codex Security](https://github.com/openai/codex-security) finds security problems in code, checks that they're real and helps fix them. It also [saves which code it was asked to check](https://github.com/openai/codex-security/blob/main/sdk/typescript/docs/cli.md#understand-scan-scope-and-follow-up-work).

That matters when you compare two scans. Suppose ten problems in one scan fall to two in the next. Were the other eight fixed, or was their folder just not scanned?

## Backend tools

### Job batches in Laravel

[Laravel](https://laravel.com/) is a PHP framework for building web apps. Its queues run slow work in the background, so the user can leave the page. With [job batching](https://laravel.com/php/docs/queues#job-batching), you can split a large import into jobs, and a progress page can show how many have finished or failed.

A job can stop halfway and have to run again. If the import is a list of orders, I'd use the order ID as a unique key, so a repeated row can't create a second order.

### Workflow recovery in Temporal

[Temporal](https://temporal.io/) is a platform for code that has to carry on after a crash. It runs a job as a **workflow**, a series of steps, and records its history. If the program running it crashes, another one can replay that history and work out where the job was waiting.

I'd use it for a job that lasts for days, such as one that needs a person's approval and a reminder. [A step can still run twice](https://docs.temporal.io/activity-definition), so anything it sends to another system needs a unique key. Then that system can ignore a repeat.

### Small files in SeaweedFS

[SeaweedFS](https://seaweedfs.com/) is a file system that spreads files over many servers. It's built to store billions of files and serve them fast, and it's optimized for small ones, such as screenshots and logs. It accepts the same requests as Amazon S3, a common file storage service, so you can test it with the tools you already have. A small team can stay with ordinary storage until that gets slow or expensive.

## Why I'd start with Beads

If I had only one afternoon, I'd pick **Beads**. It can tell me what I can start next, and when more agents won't help. In the [coding contest I joined this year](/chlog/blog/toward_an_agent_fleet/), I watched our score, how many credits we spent on model calls and how much time we had left. Finding out what to start next uses some of that time, and Beads could save it.

I could ask a language model to work that out each time. But the tracker already knows which task waits for which, so I'd let it apply those rules. A person would still choose which job matters most.

This week I'd take four tasks from a real project, record what depends on what and run `bd ready`. Then I'd compare the list with what my teammates say they can start.
