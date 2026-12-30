---
title: "When a Smaller Model Wins"
description: "A small model beat a larger one on 500 math problems. In the appendix it lost. What changed, what a looped transformer saves, and what you still pay for."
pubDate: "2026-12-26"
updatedDate: "2026-12-30"
draft: false
---

A small language model beat a larger one on 500 math problems. Then I got to the appendix and found a result where it lost.

Same 500 problems. Same small model. Nobody trained it again.

What changed was how they ran it: how many times the model worked over each word, and what it handed on to the next one. That matters to me because whenever I see a smaller model win, my first question is always the same. Can I run it for less?

To size up a model, I'm used to asking how many **parameters** it has, the numbers it learns during training. This year's papers keep making me ask one more question. **How many times does it use what it learned to answer one question?**

Before I could price that math result, I had to ask what counted as a win. Another paper I read this month, about photo captions, made me realize how easily I get that wrong.

## What did the caption model learn?

In [the caption study's first figure](https://arxiv.org/pdf/2610.39302#page=1), a text model with 109 million parameters beat Qwen2.5 with 72 billion. What could the little one do better? The answer starts with what it was trained to do. Imagine two captions for the same photo.

- A boy in a yellow coat jumps over a puddle.
- A child lifts both feet off the ground on a wet street.

Most language models learn to predict the next **token**, a word or piece of a word. After “yellow”, such a model has a good reason to care about “coat”. The second writer didn't even mention it. What would a model learn if you gave it both captions and asked it to find what they have in common?

That's roughly what [Randall Balestriero and Yann LeCun tried](https://arxiv.org/abs/2610.39302). Their model turns each caption into a list of numbers. Training pushes the lists for different descriptions of the same photo close together. The model never sees the photos.

So how do you tell if it learned anything about the scene? Take one photo out of a collection of 1,024 and ask a vision model to pick the ten other photos most like it. Then give the text model the photo's caption and ask it to pick the ten closest captions. The score is how many of its picks match.

| Text model | Average matches out of ten |
|---|---:|
| 109 million parameters, trained on different descriptions of the same photo | 1.84 |
| Qwen2.5, 72 billion parameters | 1.54 |
| 109 million parameters, trained on copies of one description with parts hidden | 0.88 |

The numbers come from [Table 3 of the paper](https://arxiv.org/pdf/2610.39302#page=12), which I converted to matches per photo. The first row is the win. The last row shows where it came from. Give a model of the same size different pieces of **one caption** instead of different accounts of **one scene**, and it comes last. What the team chose to pair mattered enough to reverse the result.

But the win only means agreeing with another model more often, and on fewer than two picks out of ten. If I were building a photo search, I'd still have to test whether people found the photos they wanted.

So I'd ask two things about any win: what the score counts, and how the model was set up. Back to the 500 math problems. There we know what a correct answer looks like, so that leaves the setup.

## How the same model won and lost

The model that won and lost was [Recurloop-1.3B](https://arxiv.org/abs/2612.03907), a language model with 1.3 billion parameters. On MATH-500, a set of 500 math problems, it beat Qwen3.5-2B-Base, a model with about 2 billion.

[Wenjun Feng and colleagues](https://arxiv.org/pdf/2612.03907#page=11) gave each model the same prompts and one attempt per problem. Their main comparison used two passes for Recurloop. [Table F.1 in the appendix](https://arxiv.org/pdf/2612.03907#page=27) shows what happened with one and three.

| Model and setting | Correct out of 500 |
|---|---:|
| Qwen3.5-2B-Base | 175 (35.0%) |
| Recurloop, one pass | 168 (33.6%) |
| Recurloop, two passes | 206 (41.2%) |
| Recurloop, three passes | 176 (35.2%) |

With one pass, Recurloop got seven fewer right than Qwen. That's a narrow loss. With two, it got 31 more. With three, it finished one problem ahead, and I wouldn't pick a winner on one problem.

The two teams also trained their models on different data. So the comparison I trust more is between the last three rows. **What does it mean to give the same model another pass?**

## How a model reuses its blocks

A model is built from layers, also called **blocks**. Each one takes a list of numbers that describes the text so far, the **hidden state**, and updates it. The learned numbers that tell the block how to do this are its **weights**.

In Recurloop, a pass is one run through the model for a token. There are two loops, one inside the other. **Inside every pass**, the model runs its middle blocks eight times. Around that, it can make one, two or three passes. The math runs changed only the outer loop, and I'll come back to it.

To see how the inner loop works, start with a simpler model that has only that one. In July 2026, the Nanbeige team [released Nanbeige4.2-3B](https://huggingface.co/Nanbeige/Nanbeige4.2-3B), which runs all 22 of its blocks twice.

### Where the weights get reused

To make a model twice as deep, you could add 22 new blocks, each with its own weights. Nanbeige sends the hidden state back to the start instead. Follow the arrow back to the first block. The model gets all the way around twice before it picks a single new token.

```mermaid
flowchart TB
    A["Input as numbers"] --> B["Run blocks 1 to 22"]
    B --> C{"Done twice?"}
    C -->|"No, loop back"| B
    C -->|"Yes"| D["Score possible next tokens"]
    D --> E["Choose one token"]
```

Step 23 uses block 1 again. The weights are the same, but the input has already been through 22 blocks. Think of applying the same function twice. If it adds one, starting from three gives you four the first time and five the next. A model that reuses its blocks this way is a **looped transformer**.

What does that save? Compared with 44 separate blocks, Nanbeige stores half as many block weights. But it still runs 44 block calculations for each prediction, so there's no reason to expect an answer to cost half as much.

The memory it needs while writing doesn't shrink either. A language model saves information about earlier tokens so it can look back at them cheaply. This is the **key-value cache**, or KV cache. The [Nanbeige team](https://arxiv.org/pdf/2607.22083#page=3) tried sharing one cache across both trips. That halved the cache, but the model did worse.

### When extra steps help

The Nanbeige team settled on two trips for every question, because [going further bought little and made training slower and less stable](https://arxiv.org/abs/2607.22083). What if you could decide how much work to do when the question arrives? I'd spend very little on a simple lookup and much more on a hard bug.

One way to spend that time is to write intermediate steps, a **chain of thought**. Each extra token gives the model another round of computation. Another way is **latent reasoning**. The model does extra work on its hidden state before it writes the next token, so you never see that work.

Does the hidden work help? [Jonas Geiping and colleagues](https://arxiv.org/abs/2502.05171) trained a model called Huginn that can repeat its middle blocks a variable number of times, like Recurloop's inner loop. On a set of science questions, going from four repetitions to 16 raised its score from about 28% to 38%. Doubling that to 32 [added almost nothing](https://arxiv.org/pdf/2502.05171#page=7).

So extra steps help up to a point, and I'd like to spend them only on questions that benefit. For that, I'd want to know what kind of mistake I'm trying to fix.

## What a model remembers and what it can work out

When the model gets an extra answer right, did it remember a fact or get better at using the facts it had?

Suppose a warehouse packs 24 mugs in a carton. Ask a model that studied the warehouse manual how many mugs go in a carton. That tests **recall**. Now give it the packing rule in the question and ask how many cartons it needs for 250 mugs. Ten cartons hold 240, so the last ten mugs need an eleventh. That tests **reasoning**. A model could forget the packing rule and still get the second answer right.

[Ruike Zhu and colleagues](https://arxiv.org/abs/2506.18233) tested the two abilities in separate experiments with models that reuse their layers.

- **How much could the model store?** They trained models on random sequences, where the only way to do well is to remember. Models with more parameters stored more. [Repeating layers barely changed it](https://arxiv.org/pdf/2506.18233#page=9).
- **What could the model work out?** On math word problems, an ordinary model got 46.3% right. A model of the same size that repeated its layers the most [got 70.7%](https://arxiv.org/pdf/2506.18233#page=7).

That changes what I'd pay for. If the model forgets the carton size, I'd give it the manual. If it knows the size and still orders ten cartons, I'd test whether more steps help.

And once the model has worked out that ten mugs are left, how much of that work can it carry into the next token?

## What reaches the next token?

So far this was about the inner loop, the one that repeats blocks. The math runs changed the outer one, Recurloop's passes, and passes are about carrying work forward. An ordinary transformer already has the KV cache. Recurloop carries something **in addition**. It can take the hidden state from the end of a pass and feed it directly into the work on the next token.

How far that extra information travels [depends on the number of passes](https://arxiv.org/pdf/2612.03907#page=8). Oddly enough, one pass gives you the longest chain, and it still got the lowest score.

- **One pass.** Each new token gets the previous token's final state. The chain can keep going for the whole answer.
- **Two passes.** The first pass starts without that extra state. The second takes the state saved by the previous token's first pass, so it crosses just one gap between tokens.
- **Three passes.** Now the information can cross two gaps.

Follow the solid arrow in the two-pass version. By the time the model gets to the current token, the state it needs for the second pass is already there.

```mermaid
flowchart TB
    P1["Previous token<br/>Pass 1"]
    P2["Previous token<br/>Pass 2"]
    C1["Current token<br/>Pass 1"]
    C2["Current token<br/>Pass 2"]
    P1 -->|"Saved state"| C2
    P1 -.->|"Cache 1"| C1
    P2 -.->|"Cache 2"| C2
    C2 --> D["Next token"]
```

So while the model is writing, both passes for the current token can run together, each with its own cache.

Why did two passes do best? The team trained mostly with two, so a third one is less familiar to the model. And in training, the first pass only prepares a state for the next one. [It isn't trained directly to predict the next token](https://arxiv.org/pdf/2612.03907#page=12). That helps explain why one pass scored so far below two.

### How much more would I pay?

The third pass lost most of the gain, so what I'd price is the second one. The two-pass run solved 206 problems against 168 for one pass. Divide 206 by 168 and you get about 1.226. **Two passes could cost 22.6% more in total and still cost the same per correct answer.**

Did they? The paper doesn't give the bill for those 500 problems, so I'll use time instead. It has [a separate speed test](https://arxiv.org/pdf/2612.03907#page=14) on one graphics card, one request at a time. With two passes I'd wait about twice as long for the first token, 220 milliseconds instead of 111. The model reads the whole prompt at once, and there the second pass has to wait for what the first one saved. After that, the text comes out at 148.1 tokens a second instead of 159.5. I could easily miss the difference watching it type.

So in time, the second pass stays under that 22.6% once an answer is longer than about 90 tokens, for prompts as long as theirs. By my estimate, an answer of 1,024 tokens takes about 9% longer. The cost I'd watch is memory, because two passes need twice the cache. With many requests on one machine, that could matter more than the time.

## What a shorter reasoning trace can tell us

With Recurloop I can count the passes, because the code is open. With a closed model like OpenAI's GPT-6 Astra I can't. Can I work backwards from the number of tokens it writes?

[Sebastian Raschka examined the idea that Astra uses a looped transformer](https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and). On the tests he showed, Astra could reach a given accuracy with fewer output tokens than GPT-5.6 Sol, another OpenAI model. Maybe it did more work inside each token. Maybe it made fewer mistakes and spent less time correcting them. OpenAI hadn't confirmed the architecture when he wrote the article.

So no, I can't work backwards from the token count alone. The count leaves out the work inside each token.

The steps a model writes can leave out other things too. In [OpenAI's own tests](https://deploymentsafety.openai.com/gpt-6-astra/takeaways-for-monitorability-under-non-adversarial-conditions), a monitor generally had a harder time spotting concerning behavior in Astra's shorter steps than in Sol's. So I'd check what a model does, and not only what it writes about its reasoning.

## What changes when the model can act?

Go back to the 250 mugs. If the model answers “11”, I can check the arithmetic. Now suppose the warehouse asks an agent to update the packing plan and prepare the dispatch slides. What counts as a correct answer now?

An agent is a model plus the software around it, the **agent harness**. The harness performs the model's actions, decides what it can open and says when to stop for approval. Those choices matter as soon as the right number has to land in the right place.

<div class="example">

**Example · The warehouse dispatch plan**

The agent finds the rule of 24 mugs per carton and enters 11 cartons in the dispatch spreadsheet.

The sheet now shows capacity for 264 mugs. The agent copies 264 into the slide labelled “Mugs to ship”. The arithmetic is fine. Anyone packing from that slide would send 14 extra mugs.

Before anyone shares the slides, the harness asks the agent to compare the slide with the original order. The agent catches the mismatch and changes the slide to 250 mugs in 11 cartons. A dispatcher approves it.

</div>

The arithmetic was right, so better math alone wouldn't have helped. The check did. That's why I want to [test the whole agent](/chlog/blog/how_to_evaluate_ai_agents/), including the tools and the person who signs off.

## What I'd pay for a finished job

These models spent their effort in different places. The caption model got more out of its training data by learning from different descriptions of one scene. Nanbeige reused weights. Recurloop did more work per token. In my warehouse example, the extra work worth paying for sat outside the model: checking the slide against the order one last time.

So would I run the smaller model? I'd test it, but I can't promise it's cheaper. None of the numbers here put its running cost next to Qwen's. With two passes, Recurloop solved 31 more math problems than Qwen and **38 more than it solved with one pass**. That second comparison changed what I'd test first: the number of passes, before the size of the model.

This week, take one job you already pay for. Run the same cases with two settings, such as low and high reasoning effort. Keep the tools and checks the same, and record the bill, review time and how long people waited. For each setting, add the cost of review to the bill for all attempts, including the failures. Divide by the number of jobs that passed your checks.

That's the number I wanted when I first saw the smaller model win.
