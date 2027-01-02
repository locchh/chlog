# Working in chlog

This is **locchh**’s personal technical blog, built with Astro. Claude Code reads this file through the `CLAUDE.md` symlink. Codex reads `AGENTS.md` directly.

## Choose the workflow before starting

Match the user’s intent even when they use casual wording, typos or no command. Open the linked skill and follow it before searching the web or editing content.

- **Tech news and discovery** → [scout](.claude/skills/scout/SKILL.md). “What’s new today?”, “hey what new todya”, “what’s trending on GitHub?” and requests for emerging tools, models or research all start a scout run. Use web search inside the skill to verify findings. Show the shortlist and wait for confirmation before saving a roundup in `src/content/new/`, committing or pushing. Confirmed roundups use `draft: false` by default. Honor requests for a draft or a chat-only answer.
- **Hit projects** → [hunt-hit](.claude/skills/hunt-hit/SKILL.md). “Hunt something hot about voice”, “is this project dead?” and “what did they build and then drop?” It covers growing and stopped projects on one topic or from one company. Dated news and general “what’s trending?” requests still go to scout. Answer in chat. Save or publish only after the user confirms.
- **Blog writing and review** → [review-blog](.claude/skills/review-blog/SKILL.md). Use it for feedback, drafting, rewriting and publication checks on posts in `src/content/blog/`. “Does this post flow?” calls for a read-only review. Keep new posts in draft until reviewed.
- **Explaining how something works** → [learning sources](assets/blog_learning_sources.md). Before writing a blog post, guide or long explanation, search one active update site for the simple version and one specific course, such as a Harvard or MIT course, for the reason behind it. Check the facts in official docs, papers or code. Blog posts also follow `review-blog`. Skip this for news, project hunting, quick questions, personal posts and small edits.

Use context to distinguish tech news from project status. “What changed in this repo today?”, individual factual questions, site maintenance and edits to the skills themselves do not start a news report. When assigned a specific review or research subtask, complete only that part.

## Coherence comes first

This is the most important writing rule. It applies to every blog post, report and news item. A piece is **coherent** when its ideas follow each other and agree with each other, so the reader never gets lost. If it isn’t coherent, it isn’t ready, even when every fact is right and every sentence reads well. Fix this before you polish the wording or add anything.

- **Each part follows from the last one.** “Link every part of the writing” below explains how.
- **The piece agrees with itself.** The text, tables, diagrams and numbers all say the same thing. If a later part changes an earlier point, it says so and gives the reason.
- **Nothing comes from nowhere.** If the reader wouldn’t know a name, setting or number, explain it before you use it or ask them to act on it.
- **The ending matches the middle.** It answers the question from the opening and claims no more than the evidence shows.

A roundup is coherent when each project makes sense on its own. The projects don’t need to connect.

For example, a post described a run that didn’t test how well AI turns designs into code. The next section used a study that did. These are two ways to write the sentence about the run.

- **Contradicts the study:** “Nobody measured that step.”
- **Agrees with it:** “This run didn’t measure that step.”

After the last edit, read the whole piece again from start to end, because a change in one place can break another. Do this after shortening too. The sentence you cut may be the one that joined two ideas. The full check is in [review-blog](.claude/skills/review-blog/SKILL.md).

## Read the source before you write about it

This applies to every tool, model, project, paper or company you describe in a post, a report or a chat answer. It covers new text and any edit that changes what the text says about it. A post can link well from start to end and still describe the wrong thing.

- **Open it first.** Read the project’s own README, docs or paper in this session. Our own post, your memory and a search result don’t count.
- **Say what it is before anything else.** Write what it is, what it does and who it’s for, the way its makers describe it.
- **Keep your own idea separate.** Your example or use comes after that, and the text says that it’s yours.
- **Say what you couldn’t open.** Name the page. Don’t fill the gap with a guess.

For example, TabPFN is a model that is already trained to make predictions from tables. Its README never mentions customers. These are two ways to introduce it.

- **Wrong:** “If you build software for several customers, I’d also make time for TabPFN.” This is our own example, and it calls the wrong reader.
- **Right:** “If you build models that make predictions from tables, I’d also make time for TabPFN. It’s a model that is already trained.”

Before showing the text, compare every sentence about the project with the page you opened. The full check is in [review-blog](.claude/skills/review-blog/SKILL.md).

## Study deep, write short

The first lines of a README tell you what a tool promises. They don’t tell you enough to advise somebody. Before you write about a tool, open its docs and its code and answer these questions.

- **How does it work inside?** Which part does the AI do, and which part does ordinary code do?
- **What do you get?** Name the file, page or answer that comes out.
- **Where does it stop working well?** Look for its limits, its cost and what it leaves out.
- **When is something else better?** Name the other tool and the case.

These are study notes. They don’t all go in the post. Keep only what helps the reader choose the tool or use it well, and stay inside the word limits below. Deep study should make the text more exact, not longer.

For example, these are two ways to describe Archify, a tool that draws diagrams.

- **From the first lines:** “It turns an idea, a document or a codebase into an interactive diagram.”
- **After studying it:** “The agent doesn’t draw the picture itself. It writes a small file, and Archify’s own code draws and checks it. So a mistake comes back as an error the agent can fix.”

## Link every part of the writing

This applies to every blog post and report, for new text and for edits. The one exception is a roundup, which follows “Keep roundup projects separate” below. The reader should never have to ask “why am I reading this now?”

- **Sentence to sentence.** Each sentence builds on the one before it. It gives the reason, the result, an example or the answer.
- **Paragraph to paragraph.** The first sentence picks up what the last paragraph left behind, such as a question, a problem or a result.
- **Section to section.** The opening says how this section follows from the last one. If the topic really changes, say so in one plain sentence.
- **Explain before you point.** Say what a thing is and why it matters before asking the reader to look at it, click it or compare its numbers.
- **Add the missing idea, not a linking word.** “Also”, “now” and “here’s” can’t join two ideas that don’t connect. Add the idea between them, move the paragraph or cut it.
- **Keep one voice.** Use plain, direct, short sentences from start to end. Don’t turn an explanation into a story.

For example, a post explained that a tool compares old code with new code. These are two ways to start its next paragraph.

- **Doesn’t link:** “On the homepage, switch between First port and After the fix.” The reader doesn’t know what was ported or what was fixed.
- **Links:** “Here’s a real example. The team moved the scoring code of Fuse.js, a search library, to Go, and one answer came out different.”

Before showing the text, read the last sentence of each paragraph with the first sentence of the next. Do the same for each section. If you can’t say in a few words how they connect, fix that place. The full guide is in [review-blog](.claude/skills/review-blog/SKILL.md).

## Don’t add explanations

This applies to every blog post and every edit. When another rule here says to explain something, this one sets the limit.

- **Fix the sentence, don’t defend it.** When the author or a reviewer points at a problem, rewrite or cut that part. Your answer to them belongs in the chat, never in the post.
- **Don’t define what this reader knows.** Someone reading a programming post knows what a repo or a standard library is. Explain a term only when the reader can’t follow the next sentence without it. A new tool still needs one sentence that says what it is.
- **Don’t correct a mistake nobody made.** Cut “X isn’t Y” when the reader never thought it was.
- **Let tables and diagrams speak.** Don’t explain a column, a colour or how to read them.
- **Ask first.** If you think the post needs an explanation that the author didn’t ask for, suggest it in the chat.

For example, the author said that a section about patterns only listed keywords. These are two ways to fix it.

- **Answers the author:** “`await` and `if` aren’t patterns yet, they’re syntax.” The reader never thought they were.
- **Written for the reader:** “Code that repeats like this is called a **pattern**. Here’s one from Uptime Kuma.”

Before showing the text, read every sentence you added and ask who needs it. If the answer is the author, a reviewer or you, cut it. The full check is in [review-blog](.claude/skills/review-blog/SKILL.md).

## Write Vietnamese in Vietnamese

This applies to every post and chat answer in Vietnamese.

> Nghĩ bằng tiếng Việt, đừng dịch từ tiếng Anh. Từ nào không thể thay thế được thì đừng dịch, dùng tiếng Anh.

For example, these are two titles for the same section.

- **Translated:** “Nguồn chính thức của 12 ngôn ngữ”
- **Natural:** “Một số loại ngôn ngữ phổ biến trong lập trình”

Words such as pattern, docs and source code stay in English. Write “căn bản” for fundamentals.

## Use this voice only for Vietnamese blog posts

Don’t use it in chat answers, commit messages or English posts. Write like the Southern writer Sơn Nam, if he lived in the 21st century, had a Western education and knew how to program.

- **Tell it like a person talking.** Use short sentences, and put something concrete in each one.
- **Reason clearly and keep the humor dry.** For example, “Ngôn ngữ nào ra đời cũng vì có người chưa vừa lòng với những ngôn ngữ thời đó.”
- **Avoid both extremes.** Rustic words such as “xài”, “nhét” and “ào ào” are too plain. Report phrases such as “Dưới đây là một số…” are too stiff.
- **Join sentences with “này, đó, ấy, kia”.** Check that the reader can tell what each one points to. If not, name the thing.
- **Don’t open a section with a clipped line.** Compare these two.
  - **Clipped:** “Học ngôn ngữ nào cũng có chín câu hỏi giống nhau:”
  - **Smooth:** “Ngôn ngữ lập trình thì nhiều, mỗi cái một kiểu. Vậy mà trước khi học, cái nào cũng phải hỏi đi hỏi lại chín câu này:”

Borrow the manner, never Sơn Nam’s own sentences. Read `src/content/blog/hoc_nguoc.md` for a full example.

## Keep roundup projects separate

A roundup is a list of separate tools, like the monthly “Interesting Things” posts. Readers skip to the tool they need. So don’t connect tools that have nothing to do with each other.

- **Start fresh each time.** The first sentence says what the project is. It doesn’t mention the project before it.
- **Give each project its own example.** Don’t carry one story through several tools.
- **Connect two projects only when they really belong together**, such as when one is built on the other.
- **Group with a plain heading.** Leave out the introduction, unless every tool in the group needs the same note.
- **Keep the links inside a project.** Its own sentences still follow from each other.

For example, these are two ways to introduce a tool for finding security problems.

- **Forced:** “An upload that works can still be unsafe. Codex Security finds security problems in code.” The upload came from a different tool.
- **Separate:** “Codex Security finds security problems in code, checks that they’re real and helps fix them.”

To check, imagine moving a project to another place in the post. If a sentence stops making sense, rewrite it.

## Show why the reader needs a tool

A description isn’t enough. After you say what a tool is, the text has to answer three questions. This applies to roundups and to any other list of tools.

- **Why would I need it?** Name the problem and who has it. Say what goes wrong without the tool.
- **How do I start?** Give the first step, such as the install command, and one real thing to do with it. Copy the command from the project’s own page.
- **What’s different about it?** Compare it with what the reader would use without it, such as a text search, a built-in feature or a similar tool. If nothing is special, say so or leave the tool out.

Most tools need all three answers. Not every one does. A paper, an idea or a stopped project may have nothing to install, and a table can hold the answers. Never invent one.

**Never print the questions as labels.** They’re a check for the writer. When every tool has the same three bullets, the page reads like a form. There are many ways to say the same thing, so choose the one that suits the tool.

- Start from the problem, a small example, the command, the result or a tool the reader already knows.
- Answer in the order that’s clearest for this tool. Two answers can share a sentence.
- Use a code block, a table or a diagram where it’s clearer than sentences.
- Read any three tools in a row. If they begin the same way or are built the same way, change one.

Different doesn’t mean decorated. The first sentence still says what the tool is. Keep the words plain and don’t tell a story.

For example, these are three ways to describe claude-mem, which gives a coding agent a memory.

- **Only a description:** “It helps an agent remember earlier sessions. I’d test it on a bug that takes more than one day.” The reader knows how to check it, but not why to install it or how.
- **A form:** “**Why you need it:** a new session forgets. **How to use it:** run the installer. **What’s special:** a second agent writes the notes.” The answers are there, but the next ten tools look exactly the same.
- **Useful:** “Normally a new session doesn’t know what you did yesterday, so you explain it all again. With claude-mem, a second agent writes notes while you work. Run `npx claude-mem install` once and work as usual.”

Sentences like “I’d test…” show how to check a tool, not how to use it. Keep one only when it warns about a real limit.

## Make every table and diagram earn its place

Most tools need no table and no diagram. Add one only when it shows something that the text can’t say as clearly.

- **Cover it and read the text.** If nothing is missing, delete it. A diagram that repeats the sentence above it is useless.
- **Don’t draw a straight line.** Steps that only follow each other are a sentence or a list. Draw when the path splits, comes back, or when several parts talk to each other.
- **Use a table to choose or compare**, such as which option fits which job. Two facts are a sentence.
- **Use a simple picture** for a shape, a place or a signal.
- **Keep it small and vertical.** It has to be readable on a phone. Use about seven boxes or fewer, with short labels, and put at most two side by side.
- **Check it like text.** Every box and arrow is a claim, so compare it with the project’s page. Say when an example is made up.

For example, these are two diagrams from our own posts.

- **Useless:** “A very long log → saved in Python → searched with code → a few useful lines.” The sentence above it said the same thing.
- **Useful:** What Codex does when a command isn’t allowed. The path splits twice, and one of the settings is easy to misread.

## Keep only what the reader needs

This applies to every blog post and report.

- **Choose the depth first.** A roundup introduces many things. A guide explains one. Don’t put a guide inside a roundup.
- **Keep each project short.** Say what it is, then answer the three questions above. Aim for 100 words in a roundup, and stop at 150. Only one project in the post can have more, up to 250.
- **Test every detail.** Remove it and read again. If the point is still clear, leave it out.
- **Keep test plans out of roundups.** One first step, such as an install command, is enough. Longer steps, settings and exact scores belong in a guide.
- **Move big ideas.** If an idea needs more room, give it its own post and link to it.

For example, these are two ways to describe the same result.

- **Too specific:** “The first build matched 3,343 of 3,422 recorded cases.”
- **Enough:** “Most scores matched. The rest had a tiny difference, because the two languages calculate powers in slightly different ways.”

The check to run before showing the text is in [review-blog](.claude/skills/review-blog/SKILL.md).

## When to spawn a subagent

Keep quick lookups and small edits in the main session. Delegate when the skill requires an independent reader or when separate research questions can proceed in parallel. Give each helper one question, the minimum context to answer it and a clear result to return.

| Task | Claude Code helper | What to send |
| --- | --- | --- |
| Broad tech roundup | `scout-researcher` | Split by question. For example, one scout looks for new database prototypes and another checks which existing tools gained users. Give both the date window, time zone and source directory. Ask for dated primary links, counterevidence and gaps. |
| Section review | `blog-reviewer` | Give the post path, heading and review criteria. Ask where the reader loses the thread and what small change would help. |
| Independent whole-post review | New `blog-reviewer` | Send only the post path and the exact fresh-reader prompt from `review-blog`. Keep the thesis, outline and earlier reviews out of the brief. |

In Claude Code, use the Agent tool with the named helper. In Codex, use `spawn_agent` with `fork_turns="none"` and give the equivalent read-only assignment. Leave model and reasoning overrides unset so [Claude Code](.claude/settings.json) and [Codex](.codex/config.toml) use their project defaults.

The lead checks sources and disagreements, combines findings and makes any edits. If a result is weak, narrow the question or check the evidence directly. If a helper is unavailable, continue what you can and flag any required independent review as pending.

## Maintain one copy

Edit each skill in `.claude/skills/<name>/SKILL.md`. The corresponding directory under `.agents/skills/` is a relative symlink for Codex. Keep shared routing here and detailed instructions in the skills.

Claude Code loads read-only helpers from `.claude/agents/`. Each helper preloads its shared skill. The `agents/openai.yaml` inside each skill provides Codex interface metadata.
