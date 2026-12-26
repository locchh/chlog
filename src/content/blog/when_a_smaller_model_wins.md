---
title: "When a Smaller Model Wins"
description: "A small model beat a larger one on 500 math problems. In the appendix it lost. What changed, what a looped transformer saves, and what you still pay for."
pubDate: "2026-12-26"
draft: false
---

A small language model beat a larger one on 500 math problems. Then I got to the appendix and found a result where it lost.

Same 500 problems. Same small model. Nobody trained it again.

I wanted to know what changed. Whenever I see a smaller model win, my first question is always the same. Can I run it for less?

I'm used to asking how many parameters a model has, how much data it saw and how much computing power went into training it. This year's papers keep making me ask one more question. **How many times does it use what it learned to answer one question?**

Before I could price that math result, I had to ask what counted as a win. Another paper I read this month, about photo captions, made me realize how easily I get that wrong.

## What did the smaller model learn?

In [the caption study's first figure](https://arxiv.org/pdf/2610.39302#page=1), a text model with 109 million parameters beat Qwen2.5 with 72 billion. Parameters are the numbers a model learns during training. What could the little one do better?

Imagine two captions for the same photo.

- A boy in a yellow coat jumps over a puddle.
- A child lifts both feet off the ground on a wet street.

Stop the first sentence after “yellow” and a model trained to predict the next **token**, a word or piece of a word, has a good reason to care about “coat”. The second writer didn't even mention it. What would a model learn if you gave it both captions and asked it to find what they have in common?

That's roughly what [Randall Balestriero and Yann LeCun tried](https://arxiv.org/abs/2610.39302). Their **JEPA**, short for Joint-Embedding Predictive Architecture, turns each caption into a list of numbers. Training pushes the lists for different descriptions of the same photo close together while keeping the model from giving everything the same list.

The text model never sees the photos. Someone still has to describe them. For the large run, each photo came with its original web description and two more written by a model that did see it.

So how do you tell if it learned anything about the scene? Bring the photos back for the test.

Take one photo out of a collection of 1,024. Ask a vision model called DINOv2 to pick the ten other photos most like it. Give a text model the corresponding caption and ask it to pick the ten closest captions. How many of those captions belong to the photos DINOv2 picked?

For each row in [Table 3 of the paper](https://arxiv.org/pdf/2610.39302#page=12), the authors picked the pair of layers, one in each model, where the two models agreed most. I've converted the scores to the average number of matching picks per photo. All three small models trained on 900 million examples each from the same collection.

| Text model | Average matches out of ten |
|---|---:|
| 109 million parameters, trained on different descriptions of the same photo | 1.84 |
| Qwen2.5, 72 billion parameters | 1.54 |
| 109 million parameters, trained to predict the next token | 1.11 |
| 109 million parameters, trained on masked copies of one description | 0.88 |

The row I like is the last one. Train another JEPA of the same size, but give it different pieces of **one caption** instead of different accounts of **one scene**. Now it comes last. The choice of what to pair mattered enough to reverse the result.

### Where the factor of 42 came from

The paper also reports a big saving in training examples. It's easy to read that as the cost of beating Qwen. It's a separate comparison between two models of the same size.

In [section 4.2](https://arxiv.org/pdf/2610.39302#page=11), the small JEPA averaged 1.09 matching picks after 21.6 million training examples. The small next-token model averaged 1.11 after 900 million. Divide 900 by 21.6 and you get about 42.

Two details change what I'd put in a budget. Each JEPA example used three texts. The authors report that the next-token run read about 14 times as many tokens as the JEPA run. And they didn't score an earlier version of that next-token model. We don't know when it first reached the same level.

For a photo search project, I'd want to try that little model. I'd still have to test whether people found the photos they wanted. Agreeing with another model on fewer than two picks out of ten leaves a lot of room for questions.

Back to the 500 math problems. At least here we know what a correct answer looks like.

## How the same model won and lost

The model that won and lost was [Recurloop-1.3B](https://arxiv.org/abs/2612.03907), a language model with 1.3 billion parameters. On MATH-500, a set of 500 math problems, it beat Qwen3.5-2B-Base, a model with about 2 billion.

[Wenjun Feng and colleagues](https://arxiv.org/pdf/2612.03907#page=11) gave each model the same prompts, four worked examples and room to write up to 1,024 new tokens per problem. Each got one attempt. Their main comparison used two passes for Recurloop. [Table F.1 in the appendix](https://arxiv.org/pdf/2612.03907#page=27) shows what happened with one and three.

| Model and setting | Correct out of 500 |
|---|---:|
| Qwen3.5-2B-Base | 175 (35.0%) |
| Recurloop, one pass | 168 (33.6%) |
| Recurloop, two full passes | 206 (41.2%) |
| Recurloop, three full passes | 176 (35.2%) |

With one pass, Recurloop got seven fewer right than Qwen. With two, it got 31 more. With three, it finished one problem ahead.

I wouldn't pick a winner on one problem. And the two teams trained their models on different data. Qwen's training budget wasn't available to the Recurloop authors. The comparison I trust more is between the last three rows. **What does it mean to give the same model another pass?**

## How 22 blocks do 44 steps

In Recurloop, a pass is one run through the model at a token position. **Inside every pass**, it runs its middle blocks eight times. That stayed the same in all three math runs. What changed was how many passes it made and what it carried from one token to the next.

To see how a model can reuse its blocks, start with a simpler design. In July 2026, the Nanbeige team [released the weights of Nanbeige4.2-3B](https://huggingface.co/Nanbeige/Nanbeige4.2-3B). Its [configuration](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json) shows that it runs all 22 of its layers twice.

The model splits the text into tokens and looks up a list of numbers for each one, its **embedding**. Each layer, also called a **transformer block**, updates those numbers. The learned numbers that tell the block how to do this are its **weights**. The changing numbers that describe the text so far are its **hidden state**.

What's inside a block? Go back to the boy jumping over a puddle. When the model gets to “jumps”, **attention** lets it draw on earlier words like “boy”. A **feed-forward network** then works on the updated numbers for each token separately.

Two other parts help those updates accumulate. **Normalization** keeps the numbers on a manageable scale. A **residual connection** adds each update to what was there before. You can see both additions in [Nanbeige's code](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py#L1914).

### Where the weights get reused

Line up 22 blocks and you have a **stack**. To make it twice as deep, you could add 22 new blocks, each with its own weights. Nanbeige sends the hidden state back to the start instead.

Follow the arrow back to the first block. The model gets all the way around twice before it picks a single new token.

```mermaid
flowchart TB
    A["Input as numbers"] --> B["Run blocks 1 to 22"]
    B --> C{"Done twice?"}
    C -->|"No, loop back"| B
    C -->|"Yes"| D["Score possible next tokens"]
    D --> E["Choose one token"]
```

Step 23 uses block 1 again. The weights are the same, but the input has already been through 22 blocks. Think of applying the same function twice. If it adds one, starting from three gives you four the first time and five the next.

The model normalizes the state after each trip. After the second, the output layer scores the possible next tokens. Those scores turn into probabilities. Only then does the model pick a token.

That's a **looped transformer**. Reusing the weights to go deeper is called **recurrent depth**. The [Universal Transformer](https://arxiv.org/abs/1807.03819) explored the idea with one repeated block back in 2018.

Compared with 44 separate blocks of the same size, Nanbeige stores half as many block weights. The “3B” counts about 3 billion parameters outside the embeddings. [Count everything](#whats-inside-nanbeige42-3b) and you get about 4 billion. The model still runs 44 block calculations for each prediction. There's no reason to expect training or answering to take half the time or cost half as much.

As it writes, a language model saves information about earlier tokens so it can look back at them cheaply. This working memory is the **key-value cache**, or KV cache. Block 1 saw a different input on its second visit, so it has different information to save. The [Nanbeige team](https://arxiv.org/pdf/2607.22083#page=3) tried sharing one cache across both trips. That halved the cache, but the model did worse. They kept separate entries.

### When extra steps help

The Nanbeige team [trained the model from scratch on 28 trillion tokens](https://arxiv.org/abs/2607.22083). In their experiments, going beyond two trips bought little extra performance, slowed training and made it less stable. They settled on two for every question.

What if you could decide how much work to do when the question arrives? That's **test-time compute scaling**. I'd spend very little on a simple lookup. For a coding task I'd allow time to run tests and fix failures. For a research question I'd want the agent to compare several sources.

Inside the model, one way to spend that time is to write intermediate steps, a **chain of thought**. A model can break a problem down, try a solution, check it, catch a mistake and try again. Each extra token gives it another round of computation.

How do you teach it which attempts worked? In [reinforcement learning with verifiable rewards](https://arxiv.org/pdf/2411.15124#page=30), or **RLVR**, a program can check a final answer and reward a correct one during training. For a math problem, the program can compare the answer with a known result. It doesn't need an answer key for every intermediate step.

That's the part I find most interesting. If we can check the result, how much of the work needs to be written out at all?

With **latent reasoning**, the model can do extra work directly on the lists of numbers in its hidden state before writing the next token. It can still write intermediate steps. The two ways of spending compute can work together.

[Jonas Geiping and colleagues](https://arxiv.org/abs/2502.05171) trained a model called Huginn to run its middle blocks a variable number of times. It had 3.5 billion parameters and trained on 800 billion tokens. They could give the same trained model more steps at test time.

In [their first table](https://arxiv.org/pdf/2502.05171#page=7), Huginn scored 27.99% on ARC-Challenge, a set of science questions, with four repetitions. With 16 it reached 37.71%. Doubling that to 32 only took it to 38.23%. On SciQ, another science test, the same doubling took it from 93.90% to 93.50%.

I'd like to spend those extra steps only on questions that benefit. Before I pay for them, I'd want to know what kind of mistake I'm trying to fix.

## What a model remembers and what it can work out

Those science scores leave me with a question. When the model gets an extra answer right, did it remember a fact or get better at using the facts it had?

Suppose a warehouse packs 24 mugs in a carton. Ask a model that studied the warehouse manual how many mugs go in a carton. Now give it the packing rule in the question and ask how many cartons it needs for 250 mugs. Ten cartons hold 240. The last ten mugs need an eleventh carton.

The first question tests **recall**. The second tests **reasoning**. A model could forget the packing rule and still get the second answer right.

[Ruike Zhu and colleagues](https://arxiv.org/abs/2506.18233) separated those abilities in two experiments. They called their way of reusing layers **virtual logic depth**. Unlike the Huginn test, they trained separate models from scratch with different amounts of repetition.

**How much could the weights store?** The team trained models on random sequences of tokens. There's no rule for working out what comes next, so they used the drop in uncertainty on those same sequences to estimate **knowledge capacity** in bits per token. This is different from the KV cache, which holds information about the current request.

In [Figure 4](https://arxiv.org/pdf/2506.18233#page=9), models with more parameters stored more. When the team held the size at 5 million or 20 million parameters and repeated layers, the estimate barely moved.

**What could the model work out?** The team trained four-layer models with about 50 million parameters each on math word problems. They tested them on a different set of 500 computer-generated problems called iGSM. Each took 15 arithmetic operations to solve.

[Table 1](https://arxiv.org/pdf/2506.18233#page=7) reports 46.3% correct for the ordinary model and 70.7% for the version that cycled through the layers the most. That's a gain of **24.4 percentage points**. Each score averages two or three saved versions of the model near the end of training.

The memory test used random tokens, and the math test used different models. We can't tell from this how many facts about a warehouse the math models would remember. But the distinction changes what I'd pay for. If the model forgets the carton size, I'd give it the manual. If it knows the size and still orders ten cartons, I'd test whether more steps help.

And once the model has worked out that ten mugs are left, how much of that work can it carry into the next token?

## What reaches the next token?

An ordinary transformer already has the KV cache. The interesting part of Recurloop is what it carries **in addition** to that cache. It can feed the final state from one position directly into the work at the next position.

The [first attempt](https://arxiv.org/pdf/2612.03907#page=4) at mixing that state into the new token did worse than a plain looped model at the same training budget. The old information made it harder to tell which new token had just arrived. The researchers kept one copy of the new token's numbers untouched and mixed a filtered share of the old state into a second copy.

That's where Recurloop's [second loop](https://arxiv.org/pdf/2612.03907#page=8) comes in. It changes which state the next token gets. Oddly enough, one pass gives you the longest chain.

- **One pass.** After reading the prompt once, the model gives each new token the previous token's final state. The chain can keep going for the whole answer.
- **Two full passes.** At each position, the first pass starts without that extra feedback. The second takes the state saved by the previous token's first pass. That state crosses just one gap between tokens.
- **Three full passes.** The third takes the state saved by the previous token's second pass. Now the information can cross two gaps directly.

Those limits apply only to the extra feedback. Each pass can still look further back through its cache.

Here's the trick in the two-pass version. By the time the model gets to the current token, the information it needs for the second pass is already there. Follow the solid arrow between the tokens.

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

Both passes for the current token can run together. Each keeps its own cache. The team trained mostly with two passes, so this also gets closer to how the model learned. That makes the fall from 206 correct answers to 176 with a third pass less surprising to me.

### How much more would I pay?

The two-pass run solved 206 problems against 168 for one pass. If every correct answer is worth the same, the break-even point is 206 divided by 168, about 1.226. **Two passes could cost 22.6% more in total and still cost the same per correct answer.**

Did they? The paper doesn't give the bill for those 500 problems. [Table 5](https://arxiv.org/pdf/2612.03907#page=14) gives us a separate speed test on one Nvidia H100. The team used prompts of median length from four tasks, one request at a time. After a warm-up, they timed three runs of 128 new tokens each.

The paper doesn't say how it combined those timings. Watch what happens before the first token and after it.

| Recurloop 1.3B and KV cache | First token, then speed |
|---|---|
| One pass, 1× cache | 111.4 ms, then 159.5 tokens/s |
| Two full passes, 2× cache | 220.1 ms, then 148.1 tokens/s |
| Three full passes, 3× cache | 329.9 ms, then 146.1 tokens/s |

With two passes I'd wait about twice as long for the first token. Once the text started coming out, I'd get about 93% of the one-pass speed. I could easily miss the difference watching it type. I'd notice the doubled cache if I were trying to fit a second request on the same machine.

### What SMELT estimated for training

A team training a model has a different bill. In a separate study, the [SMELT researchers](https://arxiv.org/abs/2609.01343) compared a looped model with one that ran each layer once. They kept three things about equal. Both models did similar work per token, needed similar cache space and had about the same number of weights outside the embeddings, the lists of numbers each token starts with.

They used a **mixture of experts**, where each token goes through only some of the available networks. To pay for running the middle half of the layers twice, they made the layers narrower. They added more experts to bring the total number of weights back up.

In their September 2026 paper, the researchers [fitted curves to their training runs](https://arxiv.org/pdf/2609.01343#page=11). Within the range they studied, they estimated that the looped design needed 6.8% to 18% fewer floating-point operations (FLOPs) than their unlooped design to reach the same loss, a measure of prediction error on text kept out of training. The saving varied with the training budget and the number of available experts.

That's an estimate of training work. It leaves me with the same question about what I'd pay per request.

## What a shorter reasoning trace can tell us

With Recurloop I can read the code and count the passes. With GPT-6 Astra I can't. Can I work backwards from the number of tokens it writes?

[Sebastian Raschka examined the idea that Astra uses a looped transformer](https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and). On the tests he showed, Astra could reach a given accuracy with fewer output tokens than GPT-5.6 Sol. His charts don't break that count down into private reasoning and the final answer.

Maybe Astra did more work inside each token. Maybe it made fewer mistakes and spent less time correcting them. OpenAI hadn't confirmed the architecture when he wrote the article. I couldn't verify which blocks, if any, Astra repeats.

I think three questions get mixed up here.

- **What do I see?** A one-word answer can follow pages of intermediate steps. [OpenAI already kept the raw chain of thought private with o1](https://openai.com/index/learning-to-reason-with-llms/).
- **How much did the model write?** Fewer tokens for the same accuracy can mean the model used text more efficiently. The token count leaves out the work inside each token.
- **What influenced the answer?** Even a full transcript can leave something out. In [Anthropic's experiments](https://www.anthropic.com/research/reasoning-models-dont-say-think), a hint sometimes changed a model's answer without the model mentioning the hint in its reasoning.

That last question matters if a team relies on another model to read the intermediate steps and flag a problem.

In [OpenAI's tests without deliberate attempts to evade monitoring](https://deploymentsafety.openai.com/gpt-6-astra/takeaways-for-monitorability-under-non-adversarial-conditions), a monitor reading the chain of thought generally had a harder time spotting concerning behavior in Astra than in Sol. Astra's shorter traces often left out useful clues. A monitor looking at actions and outputs instead did better with Astra than with Sol.

That comparison can't tell us whether Astra repeats any layers. It does make me wonder which actions I'd want to record, and which ones I'd want someone to approve.

## What changes when the model can act?

Go back to the 250 mugs. If the model answers “11”, I can check the arithmetic. Now suppose the warehouse asks an agent to update the packing plan and prepare the dispatch slides. What counts as a correct answer now?

[Raschka's account of computer use](https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and) explains how a model can learn to operate software. It sees a screenshot and chooses an action, such as clicking a cell or typing a number. The software around the model, the **agent harness**, performs the action and shows it what changed. During training, a check on the finished task can supply the reward.

The harness also decides what the agent can open, what information it sees and when to stop for approval. Those choices matter as soon as the right number has to land in the right place.

<div class="example">

**Example · The warehouse dispatch plan**

The agent opens the order in a browser and checks the packing manual. It finds the rule of 24 mugs per carton and enters 11 in the dispatch spreadsheet.

The sheet now shows capacity for 264 mugs. The agent copies 264 into the slide labelled “Mugs to ship”. The arithmetic is fine. Anyone packing from that slide would send 14 extra mugs.

Before anyone shares the slides, the harness asks the agent to compare the quantities on the slide with the original order. The agent catches the mismatch, changes the slide to 250 mugs in 11 cartons and opens the saved file to check the correction. A dispatcher approves it.

</div>

I'd keep the original files, compare the changed cells and check the slide against the order. I'd also count how long the dispatcher spent reviewing it. That's why I want to [test the whole agent](/chlog/blog/how_to_evaluate_ai_agents/), including the tools and the person who signs off.

## What I'd pay for a finished job

The caption model got more out of its training data by learning from different descriptions of one scene. Nanbeige reused weights. Recurloop did more work per token. In the warehouse, the extra work worth paying for might be opening the slide one last time.

So would I run the smaller model? With two passes, Recurloop solved 31 more math problems than Qwen and **38 more than it solved with one pass**. That second comparison changed what I'd test first.

This week, take one job you already pay for. Run the same cases with two settings, keep the tools and checks the same, and record the bill, review time and how long people waited. For each setting, add the cost of review to the bill for all attempts, including the failures. Divide by the number of jobs that passed your checks.

That's the number I wanted when I first saw the smaller model win.

## What's inside Nanbeige4.2-3B

Here are the details I'd check if I wanted to run the model. The [configuration file](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/config.json) gives the sizes. The [implementation](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) shows how the blocks use them.

| Setting | What it means |
|---|---|
| Vocabulary | 166,144 possible token IDs. |
| Context | Up to 262,144 token positions in one sequence. |
| Embedding | Each token starts as a vector of 3,072 numbers. |
| Feed-forward network (FFN) | The intermediate projections expand to 10,752 numbers. A gate uses the SiLU activation function to control how much of each signal gets through. |
| Grouped-query attention (GQA) | 48 query heads share eight sets of keys and values. Six queries can look up information in the same set. Each head uses 128 numbers. |
| Rotary position embeddings (RoPE) | The model rotates queries and keys according to token position so attention can use the distance between tokens. |
| Normalization (RMSNorm) | The model uses the root mean square of the numbers in a vector to rescale it. |
| Recurrent depth | 22 blocks with distinct weights run twice, for 44 block applications. |

One detail explains the name. The model uses separate sets of weights to turn tokens into numbers and turn numbers back into token scores. Each has 166,144 × 3,072 weights. Together that's just over a billion of the [4.17 billion parameters in the released model](https://huggingface.co/Nanbeige/Nanbeige4.2-3B). Leave those out and you get about 3.15 billion.
