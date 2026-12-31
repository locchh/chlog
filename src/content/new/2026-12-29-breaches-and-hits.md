---
title: "Ansible Galaxy was hacked, and eight projects people are talking about"
pubDate: 2026-12-29
draft: false
items:
  - title: "Ansible Galaxy goes offline after a break-in"
    date: 2026-12-28
    category: breaking
    topic: "Security"
    summary: "Ansible Galaxy is the free public site where people share Ansible automation code. On December 28, the Ansible Community team confirmed a security incident. The site is offline while they investigate, and they have changed its credentials and signed everyone out. Lava, the security company that reported the break-in, dates it to December 7. StepSecurity then rebuilt the attack from public records. An uploaded package ran code on Galaxy's own servers and went after its credentials and its users' GitHub tokens. StepSecurity also checked 1,026 package versions published from December 7 to 26 and found no malicious change. It says this isn't an all-clear, because only Red Hat, the company behind Ansible, can answer some of the questions. The latest official update we saw was from 21:20 on December 28, Vietnam time."
    next: "List everything you downloaded from Galaxy since December 7, including automatic builds, and compare it with the publisher's own Git tag. If you ever signed in to Galaxy with GitHub, remove its access in your GitHub settings. Then watch for the official list of affected versions."
    sources:
      - label: "Ansible Community team's statement and updates"
        url: "https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041"
      - label: "Lava's report of the break-in"
        url: "https://lava.security/blog/ansible-galaxy-compromise"
      - label: "StepSecurity's check of 1,026 versions, with steps to follow"
        url: "https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure"
  - title: "Anthropic removes a hidden device check from Claude Desktop"
    date: 2026-12-28
    category: breaking
    topic: "Privacy"
    summary: "Claude Desktop is Anthropic's app for using Claude on a computer. A developer who works on an unofficial add-on for it found an encrypted module while checking the Windows version. In the developer's test, the module filled a report with 136 fields, including hardware IDs, antivirus status and open network ports. It also counted keyboard and mouse events for five seconds, without recording which keys were pressed. Addy Osmani, an Anthropic engineer, said it was a test on some accounts to catch account farms and people who resell access. He said it didn't read chats and is now turned off. Critics call it spyware. Version 20.3155.2, released on December 28, removes it from both the Windows and the Mac versions. Gizmodo's report doesn't say how many accounts were tested or what happened to the data."
    next: "Update Claude Desktop to 20.3155.2 or later. Then look for a full statement from Anthropic about which accounts were tested and what happened to the data."
    sources:
      - label: "Gizmodo's report, with both sides' statements"
        url: "https://gizmodo.com/anthropic-pulls-hidden-spyware-module-from-claude-desktop-after-backlash-2000857174"
  - title: "Microsoft IIS servers may need two updates and a full restart"
    date: 2026-12-10
    category: breaking
    topic: "Security"
    summary: "IIS is the web server that comes with Windows. On December 10, Microsoft released an urgent update for a critical flaw in it, CVE-2026-105519, and said attackers were already using it. That update doesn't include the December 8 fix for .NET Framework, CVE-2026-142748, which is also under attack. A server needs both wherever they apply. Restarting only IIS isn't enough. Microsoft says the server isn't protected until the whole machine has restarted. The update also doesn't undo an earlier break-in. Attackers who stole a server's ASP.NET machine keys may use them to keep their access."
    next: "Install both updates where they apply and restart the whole server. Then check for signs of a break-in, and change the machine keys if they may have been exposed."
    sources:
      - label: "Microsoft's guidance for the December 10 update"
        url: "https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519"
  - title: "Real SHA-512 collisions now reach 38 of its 80 steps"
    date: 2026-12-25
    category: promising
    topic: "Cryptography"
    summary: "SHA-512 is a hash function. It turns any data into a short fingerprint, and a collision is two different inputs with the same fingerprint. Researchers test its safety by attacking shorter versions of it. Two researchers at Tsinghua University have now made real collisions for versions cut to 37 and 38 steps. The practical record before that was 36. Their attack on 39 steps is faster than earlier ones, but still only theoretical. The full function has 80 steps, and this paper doesn't break it. It's a preprint, so it hasn't gone through peer review."
    next: "You don't need to change your software because of this. Watch for another team confirming the collisions, and for a practical attack on 39 steps."
    sources:
      - label: "The paper, New Collision Attacks on SHA-512"
        url: "https://eprint.iacr.org/2026/3595"
  - title: "TinyASR turns speech into text on your own device"
    date: 2026-12-17
    category: release
    topic: "Voice"
    summary: "TinyASR is a speech-to-text library with small models, published by Telegram. It runs on phones, computers and in the browser, and covers 75 languages. Each model is a download of about 30 to 40 MB. In the project's own test on the FLEURS recordings, it got 6.8% of Vietnamese words wrong. Google's ML Kit got 9.9% wrong and Apple Dictation 10.8%. It doesn't win everywhere. In Spanish, Apple Speech, which the test lists separately from Apple Dictation, got 4.9% wrong and TinyASR 5.7%. The license is GPL-3.0, so if you share an app built with it, you have to share that app's source code too."
    next: "Try the web demo with your own voice, some background noise and a few unusual names. Count the wrong words."
    sources:
      - label: "TinyASR's README, with results for each language"
        url: "https://github.com/dkaraush/tinyasr"
      - label: "The models on Telegram's Hugging Face page"
        url: "https://huggingface.co/TelegramMessenger/TinyASR"
  - title: "PocketNT runs Windows programs on Android"
    date: 2026-12-26
    category: release
    topic: "Operating systems"
    summary: "PocketNT is an app that runs Windows programs on an Android phone or tablet. It isn't a virtual machine. It does the job of the Windows kernel, so programs made for ARM run directly on the phone's chip. Programs for Intel and AMD chips go through Windows' own translator. LibreOffice, VLC and Visual Studio Code are on its list of programs that run, but the README says many others won't start yet. You need an ARM64 device with Android 10 or later, about 14 GB of free space and a Windows 11 license. The app downloads Windows from Microsoft's server."
    next: "Look for your program on the project's list before you install. Keep private files out of it for now, because the README says it doesn't enforce Windows' own file permissions."
    sources:
      - label: "PocketNT's README, with its status and requirements"
        url: "https://github.com/everettjf/PocketNT"
  - title: "Tinydroid opens Android apps on a computer without an emulator"
    date: 2026-12-28
    category: release
    topic: "Developer tools"
    summary: "Tinydroid runs Android apps on Windows and Linux. It's a compatibility layer, like Wine, so it doesn't start a whole phone in software. In the project's own test, one open app used 6 MB of memory. The same app needed 2,962 MB in Android Studio's emulator. Apps that are being used take more, 25 MB on average across 84 open-source apps. There's no Google Play, camera or Bluetooth. It's free for personal use, and businesses need a paid license. The project is very new. Its public code dates from December 28."
    next: "The Windows version isn't signed, and Windows Defender may flag it. Read the project's explanation first, then try it on a test computer with an app that doesn't need Google Play."
    sources:
      - label: "Tinydroid's README, with its limits and license"
        url: "https://github.com/zhinea/tinydroid"
  - title: "Z.ai lets anyone download GLM-5.4, its first flagship loop model"
    date: 2026-12-23
    category: release
    topic: "AI models"
    summary: "GLM-5.4 is a large language model from Z.ai, built mainly for coding. It's the company's first flagship to use a loop design, where the model runs some of its layers more than once. The hosted version came out in November, and the weights followed on December 23. The download is about 780 GB for 754 billion parameters, so it needs a server. The license lets you use, change and sell it. There's one condition for very large companies. If they sell access to models and earn more than $1 billion in 12 months, they must pass Z.ai's security review before using it commercially."
    next: "Z.ai says it's as capable as models of two to three trillion parameters. Compare it with a model you already use, on your own tasks, before you trust that."
    sources:
      - label: "GLM-5.4's model card, files and license"
        url: "https://huggingface.co/zai-org/GLM-5.4"
      - label: "Hacker News post about the November 23 launch"
        url: "https://news.ycombinator.com/item?id=50609685"
  - title: "Freefall controls your computer by voice"
    date: 2026-12-15
    category: release
    topic: "AI agents"
    summary: "Freefall is an open-source agent that listens to you, watches your screen, and clicks and types in your apps. Its makers call it an alternative to OpenAI Skydive. It works with models from OpenAI, Anthropic and Google, or with one on your own machine. The Mac version is the main one, while Windows and Linux are still previews. It had about 46,300 GitHub stars on December 29, two weeks after its first version. That shows how many people noticed it. It doesn't show how well it works."
    next: "Start with the built-in dry run, which needs no key or permission and doesn't capture your screen. Download it only from the project's own page, because the README warns about lookalike sites and copies."
    sources:
      - label: "Freefall's README, with its official links"
        url: "https://github.com/walidboulanouar/freefall"
  - title: "iDroid runs iOS as an app on an Android phone"
    date: 2026-12-09
    category: release
    topic: "Operating systems"
    summary: "iDroid runs Apple's iOS inside an ordinary Android app, without root. A small program does the job of Apple's kernel, so iOS runs directly on the phone's chip. The app downloads iOS from Apple's own server. That takes 11 GB, and you need 50 GB of free space. Apps from the App Store won't run, because they're encrypted. You can only add unencrypted ones. iOS is the most complete system it offers. iPadOS is supported, and macOS, watchOS and tvOS are experimental. The project calls itself a work in progress."
    next: "Check the known issues and whether your phone's graphics chip is supported before you download anything. We didn't check whether Apple's terms allow this."
    sources:
      - label: "iDroid's README, with supported systems and limits"
        url: "https://github.com/tiann/iDroid"
  - title: "Blood is a new language that aims for fast checks and safe memory"
    date: 2026-12-11
    category: release
    topic: "Programming languages"
    summary: "Blood is a general-purpose programming language. It compiles to native code and WebAssembly. It checks memory safety while compiling, so it needs no garbage collector. It also remembers earlier results, so it checks only what changed. The team says a one-line change in its own 3.6 million lines took about 0.2 seconds to check. It's still an early test version. The README warns of known gaps in the memory check, says the language will change a lot, and says not to use its cryptography in production."
    next: "Try one small tool in it, and see how much breaks at the next version. Leave real products out of it until 1.0."
    sources:
      - label: "Blood's README, with its warnings"
        url: "https://github.com/anomalyco/blood"
      - label: "First Hacker News post about its website, December 11"
        url: "https://news.ycombinator.com/item?id=50853238"
  - title: "NoModem puts 4G on a $5 chip that has no modem"
    date: 2026-12-17
    category: seed
    topic: "Hardware"
    summary: "NoModem is software that makes the Wi-Fi radio of an ESP32-S3, a $5 chip, work as a 4G phone. There's no modem chip and no SIM card. The SIM is a file from a provider that offers them, because you can't copy your own SIM into it. So far the team has connected it only in a shielded lab, over a cable, to base stations they're allowed to use. It says this is the only way it supports, because transmitting on an operator's frequencies without permission is illegal almost everywhere. Transmitting is off by default."
    next: "With just a board and a USB cable, you can try the scanner, which only listens for nearby 4G and 5G cells. The open question is whether an operator would ever allow a chip like this on its network."
    sources:
      - label: "NoModem's README, with lab results and legal limits"
        url: "https://github.com/jonathanmuller/NoModem"
---

What should you check first this week? If you use Ansible, start with what you downloaded from Galaxy since December 7, because the break-in stayed hidden for almost three weeks. If you run Windows servers or Claude Desktop, those two stories ask you to update something as well. The rest is less urgent. Many of the projects share one idea, which is running something where it was never meant to run, such as Windows on a phone or 4G on a $5 chip. Of the eight projects, GLM-5.4 is a model. The other seven are software, and all of them were updated on December 28 or 29. Most of them came out this month, so test them before you depend on them. Six of the twelve items are from before this week. They're here because chlog had missed them.
