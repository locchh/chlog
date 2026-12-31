---
title: "When a Django request can give its database connection back"
pubDate: 2026-12-26
draft: false
items:
  - title: "Asyncopation makes Django's database queries truly async"
    date: 2026-12-26
    category: release
    topic: "Data engineering"
    summary: "Asyncopation 0.1.0 is a library for async Django apps. Django still builds the SQL, but the queries run on native async drivers instead of a thread, so several can run at the same time. You call its own query methods. Outside a transaction, each query also gives its connection back to the pool when it finishes. The author tested that with 50 concurrent requests and a one-second pause between two queries, and calls it the best case. With ten connections, the batch took 1.03 seconds versus 5.05 for Django's async ORM. Django without a pool took 1.09 seconds but used 50 connections. This alpha requires Django 6.1 and ASGI. Version 0.1.1, a security release from the same day, needs Django 6.1.4."
    next: "Repeat the test with real API calls and the same ten-connection limit. Measure how long requests wait for a connection when some need a transaction across both queries."
    sources:
      - label: "Asyncopation 0.1.0 release and transaction rules"
        url: "https://github.com/devgyurak/asyncopation/releases"
      - label: "The project's benchmarks, with the connection pool test"
        url: "https://github.com/devgyurak/asyncopation/blob/v0.1.0/docs/benchmarks.md"
      - label: "Author's post about the connection pool test"
        url: "https://news.ycombinator.com/item?id=51059355"
  - title: "The Git MCP server now removes credentials from error messages"
    date: 2026-12-26
    category: release
    topic: "Software engineering"
    summary: "The Git MCP server lets an AI model work with Git repositories. It already hid credentials when listing remotes, but a failed fetch could still send a token to the model inside a Git error. Version 2026.12.25 closes that gap, though redaction can also hide the reason for a failure. The package now requires Python 3.11 or later. On Python 3.10, pip can leave the older version installed."
    next: "Check the Python interpreter and installed mcp-server-git version in the environment your MCP client actually launches."
    sources:
      - label: "MCP reference servers 2.10.0 release notes"
        url: "https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0"
      - label: "Maintainers' advisory and affected versions"
        url: "https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr"
  - title: "ZipSR-MLX aims to train whole models on large Macs with less memory"
    date: 2026-12-26
    category: release
    topic: "AI training"
    summary: "ZipSR-MLX 0.1.0 is an optimizer for training whole models on Apple silicon. It keeps most of AdamW's state in 4 bits. It's made for Macs with 64 to 512 GB of memory and models of 7B to 70B parameters, but the team's tests so far ran on a 16 GB M4 Mac mini. In a 100-step Qwen2.5-0.5B run there, peak memory fell from 8.10 GB with standard FP32 AdamW to 6.76 GB. Standard BF16 AdamW used just 4.08 GB and finished each step faster. On a 1.5B model, ZipSR held 21% less memory than BF16 AdamW between steps, but its peak was still higher."
    next: "If you have a Mac with 64 GB or more, repeat a longer fine-tune against BF16 AdamW. Compare peak memory and time to the same validation loss."
    sources:
      - label: "ZipSR-MLX 0.1.0 release and four-way training comparison"
        url: "https://github.com/a2o-labs/zipsr-mlx/releases"
  - title: "Klatka turns your photos and videos into a film on a Mac"
    date: 2026-12-26
    category: seed
    topic: "Computer vision"
    summary: "Klatka is a Mac app that makes films from the photos and videos on your Mac or network drive. It picks the good shots, cuts them to a song and adds titles, maps and transitions. Then you can change what you like. To pick shots, it uses Apple Vision to check faces and sharpness, and SigLIP 2 to identify scenes. The developer shared it on Show HN today and says processing stays on the Mac. Trying it requires building from source on Apple silicon with macOS 26."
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
    summary: "Google's DemoLab is a small library of skills for coding agents. A skill is a set of instructions that an agent loads when it needs them. Two of the four skills design and build websites. The other two do research and turn it into charts. Two daily GitHub snapshots put it at 9,620 stars on December 25 and 10,344 on December 26, up 7.5%. The increase measures attention. How often developers reuse the skills remains open."
    next: "Try the frontend design skill on one page. Then build the same page without it and compare the two."
    sources:
      - label: "Google's DemoLab skills and setup"
        url: "https://github.com/google-gemini/demolab"
      - label: "December 25 GitHub Trending snapshot"
        url: "https://luongnv.com/news/trending/reports/2026-12-25.html"
      - label: "December 26 GitHub Trending snapshot"
        url: "https://luongnv.com/news/trending/reports/2026-12-26.html"
---

How many database connections do you need while 50 requests wait on an outside service? Today's most useful experiment copies that wait with a one-second pause between two queries. Ten connections kept up with fifty, because each one went back to the pool during the pause. The other four stories are separate: a token leak fixed in the Git MCP server, a Mac training tool that aims to save memory but still peaked higher than a standard one in its first tests, an app that makes films from your photos and a fast-growing library of skills for coding agents from Google.
