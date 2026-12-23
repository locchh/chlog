# Writing for this blog

## First criterion — a natural reading thread

A new reader should be able to follow one line of thought from the opening to the last sentence. Test this before polishing wording or adding material. A collection of accurate, well-written sections can still fail as a post.

- Start with a concrete question the reader has a reason to care about. Write down what the reader believes at the start and what they should understand or be able to do by the end.
- Outline the argument in reading order. For each section, name the question left by the previous one, the evidence that changes the answer, and what remains unresolved. The next section should follow from that gap.
- Read just the headings, then the last and first paragraphs across each break. If two sections can trade places without affecting the reasoning, reconsider their order or purpose. Repair missing reasoning before adding transition words.
- Carry examples through the article. Keep the people, assumptions, units and timeline consistent. When changing one condition for a thought experiment, say what changed and why it matters.
- Use plain, specific words. Define a necessary term when the reader first needs it. Replace vague claims with an observable action, a comparison or an example. Distinguish measured results from assumptions and proposed experiments.
- Keep the evidence that earns the conclusion. Cut repeated summaries. Link to detailed reference tables or calculations where they first become useful. Give the main argument its own ending that answers the opening question and names any remaining uncertainty.

Keep the author's voice and the user's requested scope. See [CLAUDE.md](CLAUDE.md) for the blog's style, source checks, personal reflections and publishing conventions.

## Test the whole post with a fresh reader

Before publishing a post or committing an edit to a published post, use a new, read-only subagent that did not write the draft. Give it the file path and a clean context. Omit the intended thesis, outline, conversation and previous reviews. Its unaided reading is the test.

Use this prompt, substituting the path.

> Read the entire current working copy of `<post>` in order as an interested newcomer. Do not edit it. In your own words, what question did the opening raise, how did the evidence change your answer, and what did the ending resolve? Identify the first place you lost the thread and any later jumps, repetitions or contradictions. Flag unexplained terms, vague references, numbers with unclear units, and examples that silently change assumptions. For each problem give a line or heading, what you thought it meant, and the smallest useful repair. If the thread holds, say why.

Compare the reader's account with the intended argument. Fix structural breaks first, then sentences. Address each finding or explain why it does not apply. After a substantive revision, repeat with a different fresh reader. A review of individual sections cannot replace the full read.

After the final review and fixes, run `scripts/clarity-stamp.sh <post>` for that exact file. Further edits invalidate the stamp and need another fresh read. Check links and rendering, run `npm run build`, and use `bash scripts/mermaid-check.sh <post>` for posts containing Mermaid. A successful build alone does not verify diagrams.
