---
name: review-blog
description: Review blog posts for coherence, evidence, voice and publication readiness. Use for feedback on a draft, writing or revising a post, and before publishing or committing blog posts under src/content/blog/.
---

# Review blog post

Resolve paths from the repository root. Read the requested post in order before judging individual sections. If the post is unclear from the conversation and working changes, ask which one to review.

- **Review only.** Leave the files, draft status and review stamps untouched. Lead with what question you understood and whether the ending answered it. Give findings in order of impact, each with a heading or line, the effect on the reader and the smallest useful fix. Identify any checks you could not complete.
- **Write or revise.** Apply the guide below within the requested scope. Resolve structural issues before polishing. Keep new posts in draft until reviewed.
- **Prepare to publish or commit.** Follow the independent review and validation steps below. A review request alone gives no permission to publish or commit.

For section reviews and fresh reads in Claude Code, delegate to `blog-reviewer`. In Codex, use a read-only subagent. Start a new session without the writer’s conversation for each independent whole-post read.

If you are the assigned section reviewer or fresh reader, return your observations directly to the writer. Do not start another review or modify files.

## Coherence decides whether a post is ready

Check this before anything else, in every draft, edit and review. The rule is “Coherence comes first” in [AGENTS.md](../../../AGENTS.md). Give each post one of these results, and put it at the top of the review.

| Result | What it means | What to do |
| --- | --- | --- |
| **Coherent** | The reader never gets lost, and the post agrees with itself | It can be published. Small wording points don’t stop it |
| **Mostly coherent** | The main idea is clear, but in one or more places the reader gets lost or would believe something wrong | Fix those places before publishing |
| **Not coherent** | The reader can’t say what the post is about or how it gets to its ending | Rework the outline before the sentences |

A correct, short or well-written post can still fail this check. Run it again after shortening. Two contradictions in one December post appeared when we shortened it.

## First decide what kind of post it is

- **An argument, guide or explanation** answers one question from start to end. Use every check below.
- **A roundup** lists separate tools, like the monthly “Interesting Things” posts. Follow “Keep roundup projects separate” in [AGENTS.md](../../../AGENTS.md). Skip the next section, “A natural reading thread”. In “Check every link”, check only the joins inside each project. Do all of “Check that the post agrees with itself”. Use the roundup prompt for the fresh read.

In a roundup, a new project that starts without a link to the last one is correct. Don’t report it, and don’t add a bridge.

## A natural reading thread

A new reader should be able to follow one line of thought from the opening to the last sentence. Test this before polishing wording or adding material. A collection of accurate, well-written sections can still fail as a post.

- **Start with a question the reader cares about.** Write down what they believe at the start and what they should understand or be able to do by the end.

- **Follow the reader's path.** Organize the post in the order the reader encounters the work. Treat courses, documents and research notes as raw material. For each section, identify the question the last one left open, the evidence that changes the answer and what remains unresolved.

- **Make the connections visible.** Open each section of the argument by picking up the previous point. State the useful insight plainly. Let the last paragraph give the reader a reason to continue. Each paragraph and sentence should follow from the one before it and serve the heading. Repair gaps in reasoning before adding transition words.

- **Keep examples consistent.** Introduce the claim an example tests, then explain what the result changes. Keep the people, assumptions, units and timeline consistent. When a thought experiment changes one condition, say what changed and why it matters.

- **Give each point one home.** Merge repeated explanations, definitions, stories and tables. Refer back when needed. Move useful reference material to the end and link to it where it first helps. Move unrelated material to a more suitable post.

- **Finish the argument.** Answer the opening question, identify what remains uncertain and give the reader one concrete step they could take this week. A personal reflection may end with an open question.

**Test the thread.** Read the headings alone. Then read the last and first paragraphs across each break. Try swapping three paragraphs. If the order makes no difference, reconsider what each paragraph contributes and where it belongs.

### Check every link

A post can have a good outline and still jump from one sentence to the next. The short rules are in [AGENTS.md](../../../AGENTS.md) under “Link every part of the writing”. Use this check for every draft, review and edit.

1. Read the post in order. Stop at each **join**, the place where one sentence, paragraph or section ends and the next begins. Name the link with one of these words.

   | Link | What the next part does |
   | --- | --- |
   | **Reason** | Says why the last part is true |
   | **Result** | Says what happened because of it |
   | **Detail** | Says more about the same thing |
   | **Example** | Shows it in a real case |
   | **Answer** | Answers the question just raised |
   | **Contrast** | Shows where it stops being true |
   | **Next step** | Continues the same task or example |
   | **New topic** | Says plainly that the topic changes. Use it only between sections |

2. If no word fits, the join is broken. Find the idea the reader is missing and add it. If there isn’t one, move the part or cut it. A linking word alone doesn’t repair a join.
3. Check each name, label, button and number where it first appears. The reader should already know what it is and why it matters.
4. Report the broken joins in a table with the line, the two parts that don’t connect, the missing idea and the smallest repair. Say so if there are none.
5. After an edit, check the joins before and after the changed text again.

### Check that the post agrees with itself

Every join can work while two distant parts still disagree. Do this check after the links, and again after the last edit.

1. Write the main point in one sentence. Compare the title, description, headings and ending with it. A roundup or news report has no single point, so compare its title, introduction and ending with the items instead.
2. Put each table, diagram and list beside the text about it. Then find every name, number and date that appears more than once. The same thing should be described the same way each time.
3. Find the strong words, such as “nobody”, “always”, “first”, “only”, “less” and “best”. Search the rest of the post for anything that says otherwise.
4. Compare the introduction and the ending with the evidence. They can’t claim more than it shows.
5. Read each “do this” sentence. Everything it names should already be explained.
6. When two true statements only look opposite, add the missing reason.

These problems came from our own December posts.

| Problem | What the reader saw | Repair |
| --- | --- | --- |
| **Text against table** | The text put the check inside the agent’s harness. The table put it in the automation layer, which the post said could wait | Keep the check in one place, or say how the two fit together |
| **Ending against evidence** | The ending promised training with less memory. The numbers showed a standard method using less | Say what the test really showed |
| **Two true statements** | Task length doubles every 3.6 months, but there is “no strong acceleration” | Say that the growth is fast but steady |
| **Action from nowhere** | “Turn auto-apply back on”, with no word on what it does | Explain it before asking for the action |

Report each problem with both places, what the reader would wrongly believe and the smallest repair.

### Check what each thing is

A fresh reader sees only the post, so they can’t tell when it describes a project wrongly. The writer has to check that. The short rules are in [AGENTS.md](../../../AGENTS.md) under “Read the source before you write about it”. Do this check before drafting, in every review, and before any edit that changes what the post says about a project.

1. List every tool, model, project, paper and company that the text describes.

2. Open the primary source for each one, such as its README, official docs or paper. Read the part that says what it is and the parts behind each claim in the post.

3. Answer these questions from the source, not from the post.

   | Question | Example: TabPFN |
   | --- | --- |
   | **What is it?** | A model for tables that is already trained |
   | **What does it do?** | Takes rows with known answers and predicts the answers for new rows |
   | **Who is it for?** | People who build models that make predictions from tables |
   | **How does it work inside?** | It goes back through the known rows each time it predicts |
   | **What are its limits?** | The newest weights have noncommercial terms, and it runs slowly without a GPU |
   | **When is something else better?** | A normal trained model is cheaper when you need many predictions |

   The rule is “Study deep, write short” in AGENTS.md. A README often isn’t enough for the last three, so open the docs and the code too.

4. Compare every mention with those answers. Include the description, the opening, headings, lists and table cells. The opening needs the most care, because it says the least about each project.

5. Find your own ideas and examples. Each one comes after the plain description and is marked as yours, for example “Here’s an example of my own”. Then read the text without the example. If you can no longer tell what the project is, the description is missing.

6. Tell the user which sources you opened. If one won’t open, use another primary source or report the claim as unchecked.

## Plan and edit the post

**Search learning sites first.** Before outlining a new post that explains how something works, use the [learning sources](../../../assets/blog_learning_sources.md) to search an active update site for the simple version and a specific course for the reason behind it. Note the usual words, the first example and what the lessons leave out. Check the facts in official docs, papers or code, write a new example, and link the clearest lesson for the reader. Do the same for a section that a fresh reader found hard to follow. Skip this step for personal reflections and small edits.

1. For a new post or rewrite, outline the H2 and H3 headings with one line of purpose each. Mark personal reflections separately. For a rewrite, map cuts and moves from the original location to the new home so no idea disappears by accident.

2. Use short titles. Avoid one-word labels, full sentences, numbered “Part 1” prefixes and subtitles after a colon. Section headings should say what the reader will learn. Prefer “Why a pilot fails without a named owner” to “Ownership”. Use parallel grammar for sibling headings.

3. After drafting each section, have a subagent review it against this guide. Always follow section reviews with the independent whole-post read below.

4. Respect the user's requested scope. When editing an existing post, preserve frontmatter, diagrams, code blocks, inline code, verbatim quotes, links and URLs, table rows and columns, and the placement of personal reflections unless the user requests changes to them. Simplify wording inside cells and reflections without losing ideas. Preserve examples, evidence and citations when shortening prose, unless the depth check below removes them.

5. For rewrites, run `python3 scripts/survive-check.py HEAD <post>` before committing. Use the original revision in place of `HEAD` if needed. Check the report against the move list, verify all original quotes and URLs, and resolve unintended losses.

### Voice and personal reflections

Write for a wide audience in plain English. Preserve the author's direct, honest, slightly informal first-person voice, bold key terms, rhetorical questions and short lesson lines.

- Use short sentences with one idea each. Break up chains of dashes. Prefer familiar words such as “essential”, “paid once and reused” and “broken down”. Explain a technical term only when this post’s reader wouldn’t know it, in one plain clause.

- For a post in Vietnamese, follow the author’s rule: “Nghĩ bằng tiếng Việt, đừng dịch từ tiếng Anh. Từ nào không thể thay thế được thì đừng dịch, dùng tiếng Anh.” Check every sentence, not only the one the author pointed at. Set `lang: vi` in the frontmatter.

- Write and review Vietnamese posts in the voice described under “Use this voice only for Vietnamese blog posts” in [AGENTS.md](../../../AGENTS.md). Read the post aloud and look for rustic words, report phrases, clipped section openings and any “này, đó, ấy, kia” that doesn't clearly point to something. Don't use this voice in English posts.

- Use first person for opinions. Use composite third-person examples instead of anecdotes about the author.

- Keep a personal reflection under its own clearly personal heading, usually after the main argument. It may stand alone. Never force a bridge, cut it, fold it into the argument or number it as a step. Review the flow *within* the reflection. See “My Thoughts” in `why_model_hallucinate.md` and “Two questions I cannot answer yet” in `when_code_is_cheap.md`.

### Evidence and numbers

- Keep only names, versions, metrics and historical details that support the argument. Replace vague claims with observable actions, comparisons or examples. Distinguish measured results, assumptions and proposed experiments.

- Explain what each source supports beside its Markdown link, including in reference lists. Avoid bare URLs and title-only entries. Verify dates, quotations and attributions against primary sources. Recheck sources that may have changed.

- Recompute every derived figure. Name the baseline for percentages, ratios and multiples. State the unit, scope, run and whether a number is a total, average or median. Prefer a measure the reader can picture.

- Explain why a comparison is fair and what else changed. Name the two systems or runs consistently. Resolve apparent contradictions. Two people working together for ten minutes spend twenty minutes of staff time while only ten minutes pass on the clock.

### Check the depth

The rule is “Keep only what the reader needs” in [AGENTS.md](../../../AGENTS.md). Run these four checks before the fresh read.

1. Count the words in each section. In a roundup, shorten or move any project over 150 words. Only one project can have more, up to 250.
2. For each number, command and setting, name the point it supports. If there isn't one, remove it. The first step to start a tool always counts.
3. Find every test plan in a roundup and cut it to one sentence.
4. Ask the fresh reader: “Which details could you skip and still understand the point?”

### Check for added explanations

The rule is “Don’t add explanations” in [AGENTS.md](../../../AGENTS.md). Run this check after every edit, before the author sees the text.

1. Run `git diff` on the post and read only the sentences you added.
2. For each one, name the reader's question it answers. If it answers the author, a reviewer or a question nobody asked, cut it.
3. Look for definitions, “X isn't Y”, “that means” and sentences about a table or diagram. Keep one only when the next sentence makes no sense without it.
4. Read the whole post for the same problem, not only the part the author pointed at.

### Check why, how and what’s different

The rule is “Show why the reader needs a tool” in [AGENTS.md](../../../AGENTS.md). Check every tool in a roundup or a list before the fresh read.

1. Read only the first few sentences. Could a reader say whether they have this problem? If not, name the problem.
2. Find the first step and the first real use. Open the project’s page and compare the command, because install commands change.
3. Find what the tool is compared with. “Fast”, “powerful” and “easy” say nothing without it.
4. Remove each “I’d test…” sentence that doesn’t warn about a real limit.
5. If an answer is missing because the project has none, such as a paper with nothing to install, leave it out. Don’t invent one.
6. Search the post for repeated labels, such as “Why you need it”, and remove them. Then read three neighbouring tools aloud. If they have the same shape, rewrite one.
7. Cover each table and diagram and read the text. If nothing is missing, delete it. The rule is “Make every table and diagram earn its place” in AGENTS.md. Check every box and arrow that stays against the project’s page.

### Lists, diagrams and worked examples

Keep each paragraph to one idea and about 80 words or fewer. Cut empty introductions, hedges and repeated summaries. Before review, count words and diagrams per section and check the longest paragraph. Shorten long stretches of prose before you think of adding a visual.

- Let each list, table or diagram speak for itself. Don't explain its columns, its colours or how to read it. Add a sentence only for a conclusion the reader can't see in it. Avoid repeating the same information in multiple formats.

- Use lists or tables for parallel items, comparisons and mappings. Use Mermaid when a path splits, comes back or passes between several parts. There is no target number, and many sections need none. If removing the arrows loses no meaning, use a sentence, a list or a table instead.

- Box only a worked case that follows one situation through several decisions. Use these sparingly, inside the section they support. Keep the introduction above the box and the conclusion below. Keep Mermaid outside it. Leave short examples, hypotheticals, checklists and general descriptions in ordinary prose.

- Preserve the blank lines in this Markdown template so the content renders with the `.example` style in `src/styles/global.css`.

```markdown
<div class="example">

**Example · A 180-lawyer law firm**

The story, in normal Markdown.

</div>
```

## Test the whole post with a fresh reader

Before changing `draft: true` to `draft: false` or committing any later edit to a published post, use a new, read-only subagent that did not write the draft. Give it the file path and a clean context. Omit the intended thesis, outline, conversation and previous reviews. Its unaided reading is the test.

Finish “Check what each thing is” before this read. The fresh reader tests how the post reads, not whether it describes each project correctly.

Use this prompt, substituting the path.

> Read the entire current working copy of `<post>` in order as an interested newcomer. Do not edit it. Start with one result: coherent, mostly coherent or not coherent. In your own words, what question did the opening raise, how did the evidence change your answer, and what did the ending resolve? Identify the first place you lost the thread and any later jumps, repetitions or contradictions. Check every join between sentences, paragraphs and sections, and list each one where the next part does not follow from the one before it. Compare the text with each table, diagram and number, and the ending with the evidence, and list each place where they disagree. Flag terms the post's own readers wouldn't know, vague claims or references, numbers with unclear units, and examples that silently change assumptions. List each sentence that explains something those readers already know or answers a question they wouldn't ask. Which details could you skip and still understand the point? For each problem give a line or heading, what you thought it meant, and the smallest useful repair. Mark it as “blocks understanding” or “polish”. Use “blocks understanding” only when a reader would lose the thread or believe something contradictory. Personal reflections may stand alone. If the thread holds, say why.

For a roundup, use this prompt instead.

> Read the entire current working copy of `<post>` as someone looking for a useful tool. Do not edit it. Start with one result: coherent, mostly coherent or not coherent. This post is a list of separate projects, so they don't need to connect. For each project, say in one line what it is, what problem it solves, how you would start and what makes it different from what you'd use without it. Name every tool where you couldn't answer one of these. Say whether the writing feels natural or like a filled-in form, and name any three neighbouring tools that are built the same way. For each diagram, say whether it agrees with the text and whether it helps you. Some projects, such as papers and stopped projects, have nothing to install. List any sentence that makes sense only if you read a different project first, and any bridge between tools that have nothing to do with each other. Inside each project, list the sentences that don't follow from the one before. Flag unexplained terms, vague claims, contradictions and numbers with unclear units. Which details could you skip and still understand the point? For each problem give a line or heading and the smallest useful repair. Mark it as “blocks understanding” or “polish”. Use “blocks understanding” only when a reader could not work out what a project is, or would believe something contradictory.

Compare the reader's account with the intended argument, or with what each project really does in a roundup. Publish only when the result is “coherent” and nothing blocks understanding. Fix structural breaks first, then sentences. Address each finding, or tell the author in the chat why it does not apply. A finding is not a request for another sentence, so rewrite or cut before you add. After a substantive revision, repeat with a different fresh reader. Section reviews and fact checks cannot replace the full read.

## Publishing and commits

- Keep unreviewed posts as `draft: true`. Drafts stay out of the site and RSS. The schema in `src/content.config.ts` requires `title`, `description` and `pubDate`. It ignores `author` and `tags`.

- Use `dense: true` for tables with five or more columns or many long cells that would otherwise scroll sideways. This uses a 1040px text column, 16px body text and roughly 13px table text. See `src/styles/global.css` and `src/layouts/BlogPost.astro`.

- Check links and rendering. Run `npm run build`. For posts with diagrams, also run `bash scripts/mermaid-check.sh <post>` and confirm every diagram parses and renders in headless Chrome. The Astro build cannot catch browser-side Mermaid errors.

- Look at every diagram at phone width, about 390 pixels. If its text is much smaller than the post’s text, make the diagram narrower. Shorten the labels, break them with `<br/>` or stack the boxes. For a flowchart, `%%{init: {"flowchart": {"nodeSpacing": 20}}}%%` as the first line of the Mermaid block brings the boxes closer. For a sequence diagram, use `%%{init: {"sequence": {"width": 100, "actorMargin": 30}}}%%`.

- After the final review and fixes, run `scripts/clarity-stamp.sh <post>` on the exact file to commit. It records the content hash in `.claude/clarity/`. Any further edit requires another fresh read and a new stamp.

- The Claude Code hook in `.claude/settings.json` runs `scripts/clarity-gate.sh` before commits. It blocks published Markdown posts with missing or stale stamps. Drafts are exempt. In a genuine emergency only, prefix the commit command with `CLARITY_SKIP=1` and do the review immediately afterward.

- Keep distinct changes in separate commits. For posts use `docs(blog): <lowercase summary>` with a short body.
