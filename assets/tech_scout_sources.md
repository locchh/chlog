# Tech scout sources

How do I find a useful project when I don't know its name or who built it? Start with the problem. Search across teams, then follow the people who can show what changed.

[Search tools](#search-across-sources) · [Blogs](#blogs-and-newsletters) · [Communities](#communities) · [Companies](#frontier-labs-and-companies) · [People](#people) · [Research](#research-and-proposals) · [GitHub](#github-projects-beyond-familiar-names)

Use the [source guide](tech_scout_source_evaluation.md) to decide whether to keep following a channel. Use the [seed guide](tech_scout_seed_evaluation.md) to decide whether an idea deserves a test. A useful idea can come from a source you only visit once.

## Search across sources

Search by date to catch early work. Then look for independent use to find what caught on. Try at least one query without a company, author or project name.

| What to find | Where to search | What to try |
| --- | --- | --- |
| Breaking news | [GitHub incident history](https://www.githubstatus.com/history), [Google Cloud Service Health](https://status.cloud.google.com/), [OpenAI incident history](https://status.openai.com/history) and the [GitHub Advisory Database](https://github.com/advisories). | Follow the incident or advisory to its latest update. For sudden changes in pricing, access or policy, check the original announcement and effective date. |
| Policy and licensing changes | [Anthropic news](https://www.anthropic.com/news), [OpenAI news](https://openai.com/news/), the [GitHub changelog](https://github.blog/changelog/) and the [Open Source Initiative blog](https://opensource.org/blog). | Look back two weeks for new usage limits, terms or licenses. Compare with [Hacker News stories with 100+ points](https://hnrss.org/newest?points=100) to find the reaction, then read the original notice or license text. |
| Engineering posts and writers | [Engineering Blogs](https://engineeringblogs.xyz/) filters a week of posts. [Feedle](https://feedle.world/) searches blogs and podcasts. | Try `query planner` or `flaky tests`. Import the [Engineering Blogs subscription list](https://engineeringblogs.xyz/engblogs.opml) into a feed reader that supports OPML. |
| Tools and frameworks | [GitHub advanced search](https://github.com/search/advanced) filters by keyword, language and date. [GitHub Topics](https://github.com/topics) suggests related terms. | Search descriptions for `test runner` and sort by recent updates. Compare with [trending projects](#github-projects-beyond-familiar-names). |
| Data and infrastructure projects | [Apache's directory](https://projects.apache.org/) groups projects by use case. The [CNCF landscape](https://landscape.cncf.io/) maps cloud infrastructure tools by category. | Browse streaming or storage, then check release notes and design discussions. |
| Demos and adoption reports | [Hacker News Search](https://hn.algolia.com/) searches stories and comments. [Lobsters tags](https://lobste.rs/tags) and the [Reddit directory](https://www.reddit.com/subreddits/) lead to specialist communities. | Try [database stories from the past week](https://hn.algolia.com/?dateRange=pastWeek&page=0&prefix=false&query=database&sort=byDate&type=story). Switch to comments to find people who tried the software. |
| Research and authors | [arXiv advanced search](https://arxiv.org/search/advanced) filters by field and date. [DBLP](https://dblp.org/) indexes computer science authors and proceedings. | Search for `robot learning` or `stream processing`, then browse recent papers from the same conference. |
| Models, datasets and demos | Hugging Face catalogs [models](https://huggingface.co/models), [datasets](https://huggingface.co/datasets) and [working demos](https://huggingface.co/spaces). | Pick image segmentation or speech recognition. Compare new releases with popular ones within that task. |
| Company research and releases | [Engineering.fyi](https://www.engineering.fyi/) groups posts by topic and company. [Techmeme](https://www.techmeme.com/) groups news coverage. | Trace an announcement to the release, paper or changelog. Check whether a different team has tried it. |

For example, to learn how teams move from batch jobs to streaming, search for `streaming migration` across blogs. Look for failure reports in community discussions and follow the tools mentioned in both. That search can surface a team I have never heard of.

## Blogs and newsletters

Browse by topic first. Subscribe to a writer or team when several posts answer questions I care about. Check [recent feed activity](tech_scout_source_evaluation.md#feed-activity-on-2026-12-26) before relying on a source for news.

### Software engineering

- [The Shape of Code](https://shape-of-code.com/) ([RSS](https://shape-of-code.com/feed/)) is where Derek Jones checks software engineering claims against the underlying data, from compiler benchmarks to how long developers take to finish a task.
- [Console](https://console.dev/) reviews new developer tools, including projects that have yet to pick up many stars.
- [Changelog News](https://changelog.com/news) covers open source releases. [InfoQ](https://www.infoq.com/) covers architecture decisions, migrations and the trade-offs teams encountered.
- [Cloudflare](https://blog.cloudflare.com/) ([RSS](https://blog.cloudflare.com/rss/)) and [Netflix](https://netflixtechblog.com/) ([RSS](https://netflixtechblog.com/feed)) describe how teams operate distributed systems and recover from failures.

### Data engineering

- [Data Engineering Weekly](https://www.dataengineeringweekly.com/) ([RSS](https://www.dataengineeringweekly.com/feed)) collects new tools and engineering write-ups across the data stack.
- [Databricks](https://www.databricks.com/blog) ([RSS](https://www.databricks.com/feed)) covers Spark and lakehouse systems. [Confluent](https://www.confluent.io/blog/) ([RSS](https://www.confluent.io/rss.xml)) covers Kafka and stream processing.
- [AWS Big Data](https://aws.amazon.com/blogs/big-data/) ([RSS](https://aws.amazon.com/blogs/big-data/feed/)) publishes pipeline designs and migration examples. Check the workload and costs behind performance claims.

### AI research and applications

- [Berkeley AI Research](https://bair.berkeley.edu/blog/) ([RSS](https://bair.berkeley.edu/blog/feed.xml)) explains experiments in robot learning, computer vision and reinforcement learning.
- [PyTorch](https://pytorch.org/blog/) ([RSS](https://pytorch.org/feed/)) covers training and deployment. [NVIDIA Technical Blog](https://developer.nvidia.com/blog/) ([Atom](https://developer.nvidia.com/blog/feed/)) covers accelerated computing, simulation and robotics.
- [Latent Space](https://www.latent.space/feed) interviews people building AI products. Check the linked demos and code for what is available today.

### Policy and industry news

Use these for leads, then find the original notice. Each one led to coverage of the MIT + NO CLAUDE license or the limits that prompted it.

- [Lilting](https://lilting.ch/en) · AI tools and licensing · Checked 2026-12-26
  - Active — yes · posts dated December 23, 24, 25 and 26
  - Representative — yes · tested a speech model fine-tune on 160 blind-listened samples
  - Discoverable — unknown · its license story links to the exact commits, but I haven't tested its search
  - Use for news and reference
- [ForkLog](https://forklog.com/en) ([RSS](https://forklog.com/en/feed/)) · Crypto and AI · Checked 2026-12-26
  - Active — yes · several posts a day
  - Representative — no · short news reports
  - Discoverable — yes · its license story links to The Shop's repo and Anthropic's notice
  - Use for discovery · expect mostly crypto news
- [Digital Trends](https://www.digitaltrends.com/) ([RSS](https://www.digitaltrends.com/feed/)) · Consumer tech · Checked 2026-12-26
  - Active — yes · several posts on December 25 and 26
  - Representative — no · news and product reviews
  - Discoverable — unknown · its Anthropic story had no link to the original notice that I could find
  - Use for news · expect mostly product coverage
- [Bloomberg Government](https://news.bgov.com/privacy-and-data-security) · Technology policy · Checked 2026-12-26
  - Active — unknown · the section page showed no dates in my check
  - Representative — no · policy news
  - Discoverable — unknown · found through a search for Anthropic's cryptography limits
  - Recheck · confirm how often it publishes and how much is behind a paywall
- [AI Wiki](https://aiwiki.ai/) · AI reference · Checked 2026-12-26
  - Active, Representative and Discoverable — unknown · the site blocked my automated check
  - Recheck · open it in a browser and look for edit dates and sources
- [RootData](https://www.rootdata.com/news) · Crypto and AI news · Checked 2026-12-26
  - Active — yes · several posts a day
  - Representative — no · reposts and short alerts
  - Discoverable — no · its license story had no link to the repo or Anthropic's notice
  - Use for leads only · its headline said "MIT banned Claude" about a license unrelated to the university

## Communities

Read new submissions for early demos and the week's top discussions for projects that drew attention. Look for someone outside the team who tried the tool and shared a concrete result.

### Launches and technical discussions

- [Show HN](https://hnrss.org/show) catches projects as builders share them. Compare with [Hacker News stories with 100+ points](https://hnrss.org/newest?points=100) to see what caught on.
- [Lobsters](https://lobste.rs/rss) covers programming languages and systems. [Y Combinator launches](https://www.ycombinator.com/launches) surfaces startups and product demos.
- [r/dataengineering](https://www.reddit.com/r/dataengineering/new/) and [r/databases](https://www.reddit.com/r/databases/new/) surface migration stories, cost surprises and comparisons between tools.
- [DataTalks.Club](https://datatalks.club/) shares workshops and projects. The [dbt community](https://discourse.getdbt.com/) ([RSS](https://discourse.getdbt.com/latest.rss)) discusses data modeling and testing. [Airflow](https://airflow.apache.org/community/) and [Flink](https://flink.apache.org/what-is-flink/community/) link to project discussions on scheduling and streaming.
- [r/programming](https://www.reddit.com/r/programming/new/) and [r/ExperiencedDevs](https://www.reddit.com/r/ExperiencedDevs/new/) cover software and team practices. Check [the week's top posts in r/selfhosted](https://www.reddit.com/r/selfhosted/top/?t=week) for installation reports.
- [r/MachineLearning](https://www.reddit.com/r/MachineLearning/new/), [r/robotics](https://www.reddit.com/r/robotics/new/) and [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/new/) cover research, physical builds and running models locally.
- [PyTorch Forums](https://discuss.pytorch.org/) ([RSS](https://discuss.pytorch.org/latest.rss)) and [Hugging Face Forums](https://discuss.huggingface.co/) ([RSS](https://discuss.huggingface.co/latest.rss)) are good places to check reproducibility and hardware requirements.

Review Reddit manually unless the scout has [approval for automated access](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy).

### YouTube talks and demos

Search YouTube by subject and upload date, for example [database systems seminars](https://www.youtube.com/results?search_query=database+systems+seminar). Check descriptions for slides, papers and code. Follow recurring series through channel feeds and track video IDs so title edits don't produce new alerts.

- [CMU Database Group](https://www.youtube.com/channel/UCHnBsf2rH-K7pn09rb3qvkA) ([feed](https://www.youtube.com/feeds/videos.xml?channel_id=UCHnBsf2rH-K7pn09rb3qvkA)) hosts talks on new storage engines, query processing and database research.
- [Cloud Native Computing Foundation](https://www.youtube.com/channel/UCvqbFHwN-nwalWPjPUKpvTA) ([feed](https://www.youtube.com/feeds/videos.xml?channel_id=UCvqbFHwN-nwalWPjPUKpvTA)) publishes project demos and talks on running infrastructure in production.

For busy channels, [YouTube push notifications](https://developers.google.com/youtube/data/guides/push_notifications) can catch uploads between checks.

### X, LinkedIn and Facebook

Check these manually each week. Save public project links for the report and keep private group discussions out of it.

- **X.** Follow maintainers alongside projects such as [Vite](https://x.com/vite_js) and [Hugging Face](https://x.com/huggingface). Try [a live search for GitHub links in preview and release posts](https://x.com/search?q=%28%22public%20preview%22%20OR%20%22first%20release%22%20OR%20%22open%20sourced%22%29%20url%3Agithub.com%20-filter%3Aretweets&f=live). For automation, [recent search](https://docs.x.com/x-api/posts/search/introduction) covers seven days and [API usage costs money](https://docs.x.com/x-api/getting-started/pricing).
- **LinkedIn.** Sign in to [search posts about a migration](https://www.linkedin.com/search/results/content/?keywords=streaming%20migration). Follow the engineers who describe what changed. [Cloudflare](https://www.linkedin.com/company/cloudflare/) and [ClickHouse](https://www.linkedin.com/company/clickhouseinc/) are examples of company pages. The [LinkedIn Posts API](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api) restricts organization reads to specific page roles.
- **Facebook.** [Discover groups](https://www.facebook.com/groups/discover/) by technology or location. In communities such as [Golang Vietnam](https://www.facebook.com/groups/golang.org.vn/) and [Laravel Vietnam](https://www.facebook.com/groups/vietnam.laravel/), search for `ra mắt` (launched), `mã nguồn mở` (open source) and `chia sẻ` (sharing).

If the same demo appears on several platforms, count it once. A second team publishing its own results is a reason to revisit the project.

## Frontier labs and companies

### Microsoft and Meta

Browse the [Microsoft Research publications index](https://www.microsoft.com/en-us/research/publications/) and [Meta AI research catalog](https://ai.meta.com/research/) by research area. Follow the [engineers behind the work](#voices-from-microsoft-and-meta) for design decisions.

- [Microsoft Research](https://www.microsoft.com/en-us/research/blog/) ([RSS](https://www.microsoft.com/en-us/research/feed/)) publishes experiments and conference papers. [Microsoft AI](https://microsoft.ai/blog/) announces models and products.
- [Microsoft Dev Blogs](https://devblogs.microsoft.com/) ([RSS](https://devblogs.microsoft.com/feed/)) covers languages, runtimes and developer tools. [Fabric updates](https://blog.fabric.microsoft.com/en-us/blog/) cover analytics, data integration and warehouses.
- [Engineering at Meta](https://engineering.fb.com/) ([RSS](https://engineering.fb.com/feed/)) covers production systems. For a narrower feed, follow [Data Infrastructure](https://engineering.fb.com/category/data-infrastructure/) ([RSS](https://engineering.fb.com/category/data-infrastructure/feed/)) for storage engines and migrations from batch to streaming.
- [AI at Meta](https://ai.meta.com/blog/) covers vision, image generation and applied research.

### AI labs and model releases

- [Google Research](https://research.google/blog/) ([RSS](https://research.google/blog/rss/)) covers scientific applications, perception and computing systems. The [Google DeepMind blog](https://deepmind.google/blog/rss.xml) covers research and releases.
- [Google Codelabs](https://codelabs.developers.google.com/) has step-by-step exercises for Google's tools, such as [building a code graph with SpannerCG](https://codelabs.developers.google.com/spannercg-code-graphs-ai-agents). A codelab gives the date of its last update, so take the release date from the tool's announcement.
- [Physical Intelligence](https://www.pi.website/blog) demonstrates robots learning tasks. [Waymo Research](https://waymo.com/research/) publishes work on autonomous driving. [World Labs](https://worldlabs.ai/blog) covers generating and exploring 3D worlds.
- [Anthropic news](https://www.anthropic.com/news), [engineering](https://www.anthropic.com/engineering) and [research](https://www.anthropic.com/research): announcements and technical posts.
- [claude.dev](https://claude.dev/) shares how Anthropic's developers build agents and work with Claude Code.
- [Claude Resources](https://claude.com/resources) collects product updates and guides. The [best practices section](https://claude.com/resources/articles#best-practices) covers techniques to try.
- [OpenAI News](https://openai.com/news/) and its [RSS feed](https://openai.com/news/rss.xml) cover research and product launches. Check summaries as well as headlines for model names.
- [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/) publishes system cards, including evaluations of models in limited preview.
- The [Hugging Face blog](https://huggingface.co/blog/feed.xml) announces models, datasets and tools. Compare [newest models](https://huggingface.co/models?sort=created) with [trending models](https://huggingface.co/models?sort=trending). Check the model card for weights, license, hardware needs and evaluation results.

[Anthropic jobs](https://job-boards.greenhouse.io/anthropic) and [OpenAI jobs](https://openai.com/careers/search/) can suggest what teams are hiring to build. A job listing alone gives me no release date.

### Compare open and closed models

Open here means the weights can be downloaded. Check the license before calling a model open source.

- **Open models:** find new weights on Hugging Face under [newest](https://huggingface.co/models?sort=created) or [trending](https://huggingface.co/models?sort=trending) models. Anyone can upload there, so check that the account belongs to the lab and read the model card. Then compare results on [Artificial Analysis](https://artificialanalysis.ai/models/open-source), [BenchLM](https://benchlm.ai/best/open-source) or [LLM Stats](https://llm-stats.com/leaderboards/open-llm-leaderboard).
- **Closed models:** start with the lab's announcement for access, price and limits. Then compare it with open models on the full [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) or [LLM Stats](https://llm-stats.com/leaderboards/llm-leaderboard) leaderboard.

Rankings can disagree because each site builds its score differently. Record the index version, the date and who ran the test.

- [Artificial Analysis](https://artificialanalysis.ai/) ([changelog](https://artificialanalysis.ai/changelog)) · Model quality, speed and cost · Checked 2026-12-26
  - Active — yes · changelog entries on December 21 through 25
  - Representative — yes · runs its own evaluations and publishes its [methodology](https://artificialanalysis.ai/methodology)
  - Discoverable — unknown · lists models from many labs, but I haven't tested its search
  - Use for news and reference · the index moved from v5.1 to v5.1.1 between December 18 and 23, so compare scores within one version
- [BenchLM](https://benchlm.ai/) ([RSS](https://benchlm.ai/rss.xml)) · Where benchmark scores come from · Checked 2026-12-26
  - Active — yes · articles on December 15, 16, 18 and 25
  - Representative — no · collects other people's results and runs no tests, according to its [methodology](https://benchlm.ai/methodology)
  - Discoverable — unknown · labels who ran each test, but I haven't followed a score back to its source
  - Use for reference · some results come from Artificial Analysis, so agreement between the two may not be independent
- [LLM Stats](https://llm-stats.com/) ([releases](https://llm-stats.com/llm-updates)) · Model prices and releases · Checked 2026-12-26
  - Active — yes · releases listed for December 18 and 21
  - Representative — no · its [composite score](https://llm-stats.com/methodology) can include results reported by the labs
  - Discoverable — unknown · its news page mixes many outlets, and I haven't tested its search
  - Use for discovery and quick price comparisons · confirm prices on the provider's page

## People

Find new voices through paper authors, maintainers answering issues and speakers showing working systems. These writers are examples by subject. Some publish occasionally, so their archives can be more useful than their latest post.

### Coding tools and software engineering

- [Steve Yegge](https://steve-yegge.medium.com/) ([RSS](https://steve-yegge.medium.com/feed)) writes about coordinating coding agents with Gas Town and Beads.
- [Geoffrey Huntley](https://ghuntley.com/) ([RSS](https://ghuntley.com/rss/)) experiments with coding loops and ways to verify the result.
- [Simon Willison](https://simonwillison.net/atom/everything/) tests new models and developer tools and shares examples I can reproduce.
- [Julia Evans](https://jvns.ca/) ([Atom](https://jvns.ca/atom.xml)) explains debugging, networking and Git through small experiments.
- [Gergely Orosz](https://newsletter.pragmaticengineer.com/) ([RSS](https://newsletter.pragmaticengineer.com/feed)) reports on how engineering teams work. [Sean Goedecke](https://www.seangoedecke.com/rss.xml) writes about building software inside large companies.
- [Martin Fowler](https://martinfowler.com/feed.atom) covers software design. [Armin Ronacher](https://lucumr.pocoo.org/feed.atom) writes about developer tools and coding agents. [Mitchell Hashimoto](https://mitchellh.com/feed.xml) covers systems and terminals.
- [Calvin French-Owen](https://calv.info/) ([Atom](https://calv.info/atom.xml)) · Coding agents and agent infrastructure · Checked 2026-12-26
  - Active — unknown · five posts in 2026, one to four months apart, with the latest on August 26
  - Representative — yes · [months of building on Cloudflare Durable Objects](https://calv.info/durable-objects-are-made-for-agents), with rough costs, blocked reads and migration problems
  - Discoverable — unknown · the same post points to Restate and Rivet, but I haven't tested a topic search
  - Use for reference · he co-founded Segment, worked on Codex at OpenAI, and discloses a Cloudflare holding and a Restate investment, so check product comparisons elsewhere

### Data engineering and distributed systems

- [Martin Kleppmann](https://martin.kleppmann.com/) ([RSS](https://feeds.feedburner.com/martinkl?format=xml)) publishes work on distributed databases, replication and local-first software.
- [Wes McKinney](https://wesmckinney.com/blog/) covers analytics tools and data formats. [Joe Reis](https://joereis.substack.com/) ([RSS](https://joereis.substack.com/feed)) writes about data engineering practice and platform choices.

### Voices from Microsoft and Meta

- Microsoft engineers [Raymond Chen](https://devblogs.microsoft.com/oldnewthing/) ([RSS](https://devblogs.microsoft.com/oldnewthing/feed)) and [Mark Russinovich](https://www.linkedin.com/in/markrussinovich) cover different parts of the stack. Read Chen for Windows internals and compatibility, and Russinovich for cloud infrastructure and AI.
- At Meta, [Zihao Tao](https://engineering.fb.com/author/zihao-tao/) writes about data ingestion and streaming migrations. [Andrew Bosworth](https://boz.com/) writes about interfaces and engineering decisions.

### AI research and systems

- [Chip Huyen](https://huyenchip.com/blog/) ([RSS](https://huyenchip.com/feed.xml)) covers machine learning systems, data and evaluation.
- [Sergey Levine](https://people.eecs.berkeley.edu/~svlevine/) lists research on reinforcement learning and robotics. [Kaiming He](https://people.csail.mit.edu/kaiming/) publishes work on computer vision and learning representations.
- [Andrej Karpathy](https://karpathy.bearblog.dev/feed/) explains neural networks and language models. [Lilian Weng](https://lilianweng.github.io/index.xml) surveys AI research.
- [Nathan Lambert](https://www.interconnects.ai/feed) covers open models and training. [Gao Dalie](https://gaodalie.substack.com/feed) highlights retrieval and agent research. Check the original paper for the results.

## Research and proposals

### Papers and prototypes

Use [OpenReview](https://openreview.net/) to find conference submissions and public reviews when available. For a paper that looks promising, follow the authors' code and look for an independent reproduction.

- [arXiv: programming languages](https://rss.arxiv.org/rss/cs.PL): new papers on languages, compilers and proofs.
- [arXiv: software engineering](https://rss.arxiv.org/rss/cs.SE): new papers on testing, maintenance, code review and developer tools.
- [arXiv: databases](https://rss.arxiv.org/rss/cs.DB) and [VLDB papers](https://www.vldb.org/pvldb/) cover storage, query engines and data processing.
- [arXiv: distributed computing](https://rss.arxiv.org/rss/cs.DC), [operating systems](https://rss.arxiv.org/rss/cs.OS) and [USENIX papers](https://www.usenix.org/publications/proceedings) cover systems research. Look for prototypes and measurements on real workloads.
- [arXiv machine learning](https://rss.arxiv.org/rss/cs.LG) covers learning algorithms. [Computer vision](https://rss.arxiv.org/rss/cs.CV), [robotics](https://rss.arxiv.org/rss/cs.RO) and [audio and speech](https://rss.arxiv.org/rss/eess.AS) each have a dedicated feed.
- [arXiv: AI](https://rss.arxiv.org/rss/cs.AI): new papers on agents, planning and reasoning.
- [arXiv: language models](https://rss.arxiv.org/rss/cs.CL): new papers on training and evaluating language models.
- [Hugging Face papers](https://huggingface.co/papers): a smaller daily pick, for when arXiv is too much.

### Language and framework proposals

Look for a design decision, a working prototype and a first release. Each can happen months apart.

- [Rust RFCs](https://github.com/rust-lang/rfcs): changes to Rust while they are still being discussed.
- [JavaScript proposals](https://github.com/tc39/proposals) track language features through standardization.
- [React RFCs](https://github.com/reactjs/rfcs) and [Vue RFCs](https://github.com/vuejs/rfcs) show proposed framework changes. Check whether a proposal has a working implementation.
- [Kubernetes enhancements](https://github.com/kubernetes/enhancements) track the design and rollout of infrastructure features.
- [WebAssembly proposals](https://github.com/WebAssembly/proposals): upcoming features and how far along each one is.
- [WebMCP](https://github.com/webmachinelearning/webmcp): a proposal for websites to offer tools to browser agents.

## GitHub projects beyond familiar names

Start with a [search by topic](#try-a-github-search-by-topic) across all owners. Check each area separately and rotate in new topics.

- [Databases](https://github.com/topics/database) and [distributed systems](https://github.com/topics/distributed-systems) surface storage engines, queues and infrastructure.
- [Web frameworks](https://github.com/topics/web-framework), [developer tools](https://github.com/topics/developer-tools) and [testing](https://github.com/topics/testing) surface libraries, build tools and test runners.
- [Data engineering](https://github.com/topics/data-engineering) covers pipelines and data platforms. Check [machine learning](https://github.com/topics/machine-learning), [computer vision](https://github.com/topics/computer-vision) and [robotics](https://github.com/topics/robotics) separately to catch specialist tools.

Then check which projects are already getting attention. These sources also catch older repos that suddenly take off.

- Compare GitHub Trending [today](https://github.com/trending), [this week](https://github.com/trending?since=weekly) and [this month](https://github.com/trending?since=monthly). Record stars gained in the stated period separately from lifetime stars.
- [GH Archive](https://www.gharchive.org/) provides hourly public GitHub events. Compare the last seven days of new stars with the preceding seven for the same repo. Show both counts so a jump from one star to three stays in perspective.
- [Open Source Insights](https://deps.dev/) helps check which other packages depend on a library. For standalone tools, look for independent write-ups or integrations instead.

For small projects with few stars or missing topics, check [community launches](#communities) too. Stars tell me where to look. A project using the library in a release gives me a stronger reason to try it.

## Makers on GitHub

Use these organizations as examples after searching across all owners. Check newly visible repositories from any team or independent maintainer, even at zero stars. Read the README when the description is empty. Rattle had an empty description when I checked it.

- [anthropics](https://github.com/anthropics): Claude tools, SDKs and experiments such as Rattle.
- [openai](https://github.com/openai): Codex, SDKs and open models.
- [google-deepmind](https://github.com/google-deepmind) and [google-gemini](https://github.com/google-gemini): research code and Gemini tools.
- [google-research](https://github.com/google-research) and [google-ai-edge](https://github.com/google-ai-edge): Google's wider research code, and tools for running models on phones and other devices.
- [facebookresearch](https://github.com/facebookresearch): Meta's research code.
- [NVIDIA](https://github.com/NVIDIA), [NVlabs](https://github.com/NVlabs) and [NVIDIA-NeMo](https://github.com/NVIDIA-NeMo): training and agent tools, research code, and speech and language models. NVlabs is a good place to look for new research projects.
- [huggingface](https://github.com/huggingface): Transformers, Diffusers and small agent tools.
- [awslabs](https://github.com/awslabs): Amazon's MCP servers, storage clients and agent workflows.
- [apple](https://github.com/apple): container tools, the Pkl configuration language and FoundationDB.
- [deepseek-ai](https://github.com/deepseek-ai), [QwenLM](https://github.com/QwenLM) and [MoonshotAI](https://github.com/MoonshotAI): open models from Chinese labs.
- [zai-org](https://github.com/zai-org), [MiniMax-AI](https://github.com/MiniMax-AI) and [Tencent-Hunyuan](https://github.com/Tencent-Hunyuan): GLM, MiniMax and Hunyuan models and tools. Check the exact account name before downloading, because lookalike projects exist.
- [mistralai](https://github.com/mistralai): open models and tools from Mistral.
- [allenai](https://github.com/allenai) and [SakanaAI](https://github.com/SakanaAI): Olmo models with their training code, and AI tools for research and coding.
- [ggml-org](https://github.com/ggml-org) and [vllm-project](https://github.com/vllm-project): llama.cpp and vLLM, for running models yourself.
- [microsoft](https://github.com/microsoft): languages, editors and agent frameworks. Filter by topic when the list gets busy.
- [modelcontextprotocol](https://github.com/modelcontextprotocol): the MCP specification and its SDKs.
- [astral-sh](https://github.com/astral-sh): Python tools such as uv and Ruff.
- [vercel-labs](https://github.com/vercel-labs) and [cloudflare](https://github.com/cloudflare): web and agent infrastructure.
- [DuckDB](https://github.com/duckdb) and [ClickHouse](https://github.com/ClickHouse) publish database engines, extensions and client libraries.
- [Vite](https://github.com/vitejs) and [Oxc](https://github.com/oxc-project) build JavaScript development tools.

Also follow the repos where teams build the software in public. Look at proposals and release candidates for changes that haven't reached a stable release.

- [Apache Airflow](https://github.com/apache/airflow), [Spark](https://github.com/apache/spark) and [Flink](https://github.com/apache/flink) cover workflow scheduling, batch jobs and streaming.
- [Apache Iceberg](https://github.com/apache/iceberg) and [Arrow](https://github.com/apache/arrow) cover table formats and sharing data between tools.
- [PyTorch](https://github.com/pytorch) and [ROS 2](https://github.com/ros2) cover machine learning frameworks and robot software.

## Try a GitHub search by topic

This example uses Bash, GNU `date`, `curl` and `jq`. It asks [GitHub repository search](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) for up to five recently created repos per topic. Each row shows the matching topics, total stars, repo URL and description.

```bash
(
set -eo pipefail
since=$(date -u -d '30 days ago' +%F)
results=$(mktemp)
trap 'rm -f "$results"' EXIT
for topic in database distributed-systems web-framework developer-tools testing; do
  curl --fail --silent --show-error --get https://api.github.com/search/repositories \
    --data-urlencode "q=topic:$topic created:>=$since stars:5..199 fork:false archived:false" \
    --data 'sort=stars&order=desc&per_page=5' |
    jq -c --arg topic "$topic" 'if .incomplete_results then error("Incomplete search for " + $topic)
      else .items[] | {topic: $topic, id, stargazers_count, html_url, description} end' >> "$results"
done
jq -sr 'group_by(.id)[] |
  [(map(.topic) | join(", ")), .[0].stargazers_count, .[0].html_url, (.[0].description // "")] | @tsv' "$results"
)
```

For a different pass, replace the topics after `in` with `data-engineering stream-processing data-pipeline` or `machine-learning computer-vision robotics`.

This example deliberately samples smaller projects. To include unstarred and established repos, remove `stars:5..199` and change `sort=stars` to `sort=updated`. Neither search measures growth. Save dated counts by repository ID to see what gains attention between runs. Check the README before shortlisting anything because topic labels can be misleading.
