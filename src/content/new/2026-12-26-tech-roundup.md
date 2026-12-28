---
title: "When a Django request can give its database connection back"
pubDate: 2026-12-26
draft: false
items:
  - title: "Asyncopation lets Django return a connection between queries"
    date: 2026-12-26
    category: release
    topic: "Data engineering"
    summary: "Asyncopation 0.1.0 lets Django build the SQL and runs it through native async drivers. Outside a transaction, each query gives its connection back to the pool when it finishes. The author ran 50 concurrent requests with a one-second pause between two queries. With ten connections, the batch took 1.1 seconds versus 5.1 for Django's async ORM. Unpooled Django took 1.2 seconds but used 50 connections. This alpha requires Django 6.1 and ASGI."
    next: "Repeat the test with real API calls and the same ten-connection limit. Measure how long requests wait for a connection when some need a transaction across both queries."
    sources:
      - label: "Asyncopation 0.1.0 release and transaction rules"
        url: "https://github.com/devgyurak/asyncopation/releases"
      - label: "Author's three-way connection pool test"
        url: "https://news.ycombinator.com/item?id=51059355"
  - title: "The Git MCP server now removes credentials from error messages"
    date: 2026-12-26
    category: release
    topic: "Software engineering"
    summary: "The Git reference server already hid credentials when listing remotes. A failed fetch could still send a token in a Git error to the model. Version 2026.12.25 closes that gap, though redaction can also hide the reason for a failure. The package now requires Python 3.11 or later. On Python 3.10, pip can leave the older version installed."
    next: "Check the Python interpreter and installed mcp-server-git version in the environment your MCP client actually launches."
    sources:
      - label: "MCP reference servers 2.10.0 release notes"
        url: "https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0"
      - label: "Maintainers' advisory and affected versions"
        url: "https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr"
  - title: "ZipSR-MLX puts a 4-bit optimizer to the test on a 16 GB Mac"
    date: 2026-12-26
    category: release
    topic: "AI training"
    summary: "ZipSR-MLX 0.1.0 compresses the state AdamW keeps while training a model on Apple silicon. In the team's 100-step Qwen2.5-0.5B run on an M4 Mac mini, peak memory fell from 8.10 GB with standard FP32 AdamW to 6.76 GB. Standard BF16 AdamW used just 4.08 GB and finished each step faster. So the smaller optimizer state alone tells you little about how much memory the whole run needs."
    next: "Repeat a longer fine-tune against BF16 AdamW. Compare peak memory and time to the same validation loss."
    sources:
      - label: "ZipSR-MLX 0.1.0 release and four-way training comparison"
        url: "https://github.com/a2o-labs/zipsr-mlx/releases"
  - title: "Klatka picks shots from a network photo library on a Mac"
    date: 2026-12-26
    category: seed
    topic: "Computer vision"
    summary: "In today's Show HN demo, Klatka's developer shared a way to turn a folder of photos and clips into a first cut. Apple Vision checks faces and sharpness, SigLIP 2 identifies scenes, and the app fits shots to a beat. The developer says processing stays on the Mac. Trying it requires building from source on Apple silicon with macOS 26."
    next: "Give Klatka and a simple chronological slideshow the same trip folder. Count how many duplicate, blurry or irrelevant shots need replacing in each."
    sources:
      - label: "Developer's Show HN post"
        url: "https://news.ycombinator.com/item?id=51058393"
      - label: "Klatka source, build steps and selection process"
        url: "https://github.com/bishonen/klatka"
  - title: "Gemini DemoLab gained 724 GitHub stars in a day"
    date: 2026-12-26
    category: trend
    topic: "AI coding tools"
    summary: "Google's DemoLab packages reusable instructions for tasks such as checking sources and turning research into charts. Two daily GitHub snapshots put it at 9,620 stars on December 25 and 10,344 on December 26, up 7.5%. The increase measures attention. How often developers reuse the instructions remains open."
    next: "Look for independent teams using the research and chart skills in successive reports. Check whether the charts preserve the source figures and units."
    sources:
      - label: "Google's DemoLab skills and setup"
        url: "https://github.com/google-gemini/demolab"
      - label: "December 25 GitHub Trending snapshot"
        url: "https://luongnv.com/news/trending/reports/2026-12-25.html"
      - label: "December 26 GitHub Trending snapshot"
        url: "https://luongnv.com/news/trending/reports/2026-12-26.html"
---

How many database connections do you need while 50 requests wait on an outside service? Today's most useful experiment copies that wait with a one-second pause between two queries. Ten connections kept up with fifty, because each one went back to the pool during the pause. The other four stories are separate: a token leak fixed in the Git MCP server, a memory test for training on a Mac, an app that picks photos and a fast-growing set of AI instructions from Google.
