---
name: hunt-stopped-projects
description: Find projects that companies or labs started and then stopped, work out why, and pick the ideas worth reusing. Use for "is this project dead?", "what did they build and then drop?", abandoned or unmaintained repos, and checks on whether a tool is safe to depend on.
---

# Hunt stopped projects

Many company projects go quiet within months. The code may be a dead end while the idea is still good. Find them, explain what happened and say which ideas are worth picking up.

Run from the repository root. This is research only. Answer in chat, and create, commit or push a file only after the user confirms.

## Find them

1. Agree on who to check. With no names given, pick five owners from "Makers on GitHub" in `assets/tech_scout_sources.md` and say which ones.
2. Run the script. By default it reads projects created 6 to 12 months ago and calls them quiet after 90 days without a push.

   ```bash
   python3 scripts/stopped-projects.py NVlabs openai huggingface
   ```

   Use `--from` and `--to` for other dates, `--quiet-days` for another limit and `--min-stars 0` to include unknown projects. If an owner could not be read, say so. Do not report it as having no stopped projects.
3. For one named project, skip the script. Open the repo and go straight to the next section.

## Match the pattern

The script guesses a pattern from the README. Open each project you plan to mention and confirm it.

| Pattern | How to recognize it | What to do |
| --- | --- | --- |
| **Moved** | The README points to a new repo, as [cutile-rs](https://github.com/NVlabs/cutile-rs) does | Follow the new repo. The project isn't dead |
| **Demo** | The team calls it a reference, example or event demo, as [launch-your-agent](https://github.com/anthropics/launch-your-agent) does | Copy the idea. Never expected to be maintained |
| **Paper** | The repo holds the code for a paper, as [DreamDojo](https://github.com/NVIDIA/DreamDojo) does | Treat it as finished. Look for newer work that builds on it |
| **Closed** | The repo is archived, or the README says it is retired or no longer maintained, as [OpenShell-Community](https://github.com/NVIDIA/OpenShell-Community) does | Find the stated reason and any replacement |
| **Silent** | Updates stop and nobody says why, as in [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) on 2026-12-27 | Check issues, releases and the team's blog. If they don't explain it, the reason is **unknown** |

Watch for signs that mislead.

- Stars show past attention. A project with thousands of stars can be quiet.
- “Not an officially supported product” is a legal note. It doesn't mean the project stopped.
- A push can come from a bot or a side branch. Check the latest commits on the main branch.
- A small finished tool may need no updates. Check whether open bugs get answers.
- Never guess that a team failed, ran out of money or lost interest. Quote its own words or write **unknown**.

## Pick the ideas worth reusing

Apply `assets/tech_scout_seed_evaluation.md` to the idea. Keep a project when at least one answer is yes.

- Does it solve a problem people still have?
- Has something changed since it stopped, such as a cheaper or better model?
- Did another team, a fork or a newer project continue the idea?
- Can one person rebuild the useful part in a weekend?

Check the license before suggesting that anyone reuse the code. No license means no permission to copy it.

## Report

Show three to five picks in chat, most useful first. For each one give:

- the project, its link, its pattern and the date of the last update
- the idea in one plain sentence
- why it stopped, in the team's own words, or **unknown**
- who continues it, if anyone
- one small thing to try

Give the totals with their dates and limits. For example, on 2026-12-27, 271 of the 583 projects started between January and June 2026 on 17 company and lab GitHub pages were quiet. Compare companies with care, because labs that publish papers will always have more finished code.

If the user wants to publish, use [scout](../scout/SKILL.md) for a news report or [review-blog](../review-blog/SKILL.md) for a post.
