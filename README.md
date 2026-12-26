# chlog

*Inspired by [Machine learning Mastery](https://machinelearningmastery.com/), [lil'blog](https://lilianweng.github.io/), [shape-of-code](https://shape-of-code.com/)*

*Powered by [Astro](https://astro.build/) similar to [Docusaurus](https://docusaurus.io/) or [Mkdocs](https://www.mkdocs.org/) but with more features.*


## TODO

- [x] ✅ **Tech scout** — [Scout](.claude/skills/scout/SKILL.md) creates on-demand news reports on software, data engineering and AI.
  - [Source directory](assets/tech_scout_sources.md) · [Try a GitHub search by topic](assets/tech_scout_sources.md#try-a-github-search-by-topic)
  - [Evaluate a source](assets/tech_scout_source_evaluation.md) · [Evaluate a seed](assets/tech_scout_seed_evaluation.md)

- [x] ✅ **Chat to blog:** write a post by chatting in the ChatGPT or Claude app, then it deploys automatically.

## Scout a story

Ask “What’s new today?” from this repository for a mixed tech roundup in Vietnam time. For a focused search, try “Find promising database tools from the last two weeks and check what developers have tried.” Run `$scout` in Codex or `/scout` in Claude Code by itself for a short focus interview.

Mixed roundups check for breaking news. Ask “Any breaking tech news today?” to focus on confirmed events with immediate consequences. Scout leads with those stories and uses `category: breaking`. The News page shows a **Breaking news** filter when published reports include both breaking news and other categories.

Scout also looks back two weeks for major stories the blog missed. It shows a shortlist and waits for your confirmation before it saves, commits and pushes anything. Each story shows the day it was published, separate from the day it was added here.

Once confirmed, scout saves verified findings as dated Markdown reports in [src/content/new](src/content/new/) with `draft: false`. Reports appear at `/chlog/news/` locally and on the next deployment, newest first. Ask for a draft to keep a report hidden or a chat-only answer to skip writing a file. The Blog index and its RSS feed stay separate.

## Review a blog post

Ask “Does this post flow?” with a post path, or use `$review-blog` in Codex or `/review-blog` in Claude Code. The [shared review guide](.claude/skills/review-blog/SKILL.md) covers writing, editing and publication checks. Review requests leave the post unchanged.

## Setup

```sh
npm create astro@latest -- --template blog
```

> 🧑‍🚀 **Seasoned astronaut?** Delete this file. Have fun!

Features:

- ✅ Minimal styling (make it your own!)
- ✅ 100/100 Lighthouse performance
- ✅ SEO-friendly with canonical URLs and OpenGraph data
- ✅ Sitemap support
- ✅ RSS Feed support
- ✅ Markdown & MDX support

## 🚀 Project Structure

Inside of your Astro project, you'll see the following folders and files:

```text
├── public/
├── src/
│   ├── components/
│   ├── content/
│   ├── layouts/
│   └── pages/
├── astro.config.mjs
├── README.md
├── package.json
└── tsconfig.json
```

Astro looks for `.astro` or `.md` files in the `src/pages/` directory. Each page is exposed as a route based on its file name.

There's nothing special about `src/components/`, but that's where we like to put any Astro/React/Vue/Svelte/Preact components.

The `src/content/` directory contains "collections" of related Markdown and MDX documents. Use `getCollection()` to retrieve posts from `src/content/blog/`, and type-check your frontmatter using an optional schema. See [Astro's Content Collections docs](https://docs.astro.build/en/guides/content-collections/) to learn more.

Any static assets, like images, can be placed in the `public/` directory.

## 🧞 Commands

All commands are run from the root of the project, from a terminal:

| Command                   | Action                                           |
| :------------------------ | :----------------------------------------------- |
| `npm install`             | Installs dependencies                            |
| `npm run dev`             | Starts local dev server at `localhost:4321`      |
| `npm run build`           | Build your production site to `./dist/`          |
| `npm run preview`         | Preview your build locally, before deploying     |
| `npm run astro ...`       | Run CLI commands like `astro add`, `astro check` |
| `npm run astro -- --help` | Get help using the Astro CLI                     |

## 👀 Want to learn more?

Check out [our documentation](https://docs.astro.build) or jump into our [Discord server](https://astro.build/chat).

## Credit

This theme is based off of the lovely [Bear Blog](https://github.com/HermanMartinus/bearblog/).
