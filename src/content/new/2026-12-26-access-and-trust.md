---
title: "When access changes overnight"
pubDate: 2026-12-26
draft: false
items:
  - title: "A root backdoor sat in Debian's anacron package for a year"
    date: 2026-12-24
    category: breaking
    topic: "Linux security"
    summary: "Google's security team found code in anacron 2.3-46 through 2.3-53 that runs a file from /tmp as root if the file matches one specific hash. An attacker first needs a way to place that file there, so this is not a remote attack by itself. Nobody has said publicly what the file does. Debian testing and unstable, plus Ubuntu 26.10, shipped affected versions. Debian 13 and Ubuntu 26.04 LTS did not. Debian fixed it in 2.3-53.1. Ubuntu 26.10 has its own fixed version, 2.3-50ubuntu1.1, released on December 25 at 17:51 Vietnam time. Its number is lower than Debian's, but it's safe."
    next: "On Debian testing, unstable or Ubuntu 26.10, run `dpkg -l anacron` and update if you don't have the fixed version. A clean /tmp does not prove the backdoor was never used."
    sources:
      - label: "Google's disclosure on oss-security"
        url: "https://www.openwall.com/lists/oss-security/2026/12/24/12"
      - label: "Ubuntu's affected and fixed versions"
        url: "https://ubuntu.com/security/CVE-2026-159651"
      - label: "Debian security tracker"
        url: "https://security-tracker.debian.org/tracker/source-package/anacron"
  - title: "A Dutch court stops Meta from selling its camera glasses"
    date: 2026-12-24
    category: breaking
    topic: "Privacy"
    summary: "An Amsterdam court banned the sale of Meta's smart glasses in the Netherlands. It also barred Meta from processing recordings of people living there, or training AI on them, without a legal basis. The judges said the glasses can record people without their knowledge. Penalties of €100,000 a day can start on January 18, up to €10 million. The German news agency dpa reports that Meta has appealed. This is a preliminary ruling and covers one country."
    next: "Watch the appeal and whether sales stop before January 18. If you build a wearable camera, check how bystanders learn they are being recorded."
    sources:
      - label: "The Firewall, one of the groups that sued"
        url: "https://www.thefirewall.eu/en/articles/offlimits-en-the-firewall-winnen-kort-geding-rechter-verbiedt-meta-bril-per-direct"
      - label: "dpa report with the penalties and Meta's response"
        url: "https://www.yahoo.com/news/world/articles/court-bans-sale-meta-smart-134832449.html"
  - title: "The NO CLAUDE license drops the name and targets conduct"
    date: 2026-12-24
    category: release
    topic: "Software licensing"
    summary: "The Shop published MIT + NO CLAUDE on December 19, one day after Anthropic announced the limits on AI research in the next story. Version 1.1 is now called MIT + No Capture. Most people can still use, change and share the work. Some AI labs get no rights to it at all, not even to train on it. These are labs that train on public work and then do one of two things. They block public research while their internal models stay unrestricted, or they offer a frontier model only to selected partners. The license says it is source-available and not OSI open source. Its repository had 25,015 GitHub stars on December 26. That shows attention, not how many projects use it."
    next: "Read the full text before adopting it. Look for an established project that switches, or a legal review of whether the exclusion can be enforced."
    sources:
      - label: "MITNC-1.1 license text"
        url: "https://github.com/the-shop/mitnc/blob/v1.1/LICENSE"
      - label: "What changed from version 1.0"
        url: "https://github.com/the-shop/mitnc"
  - title: "Claude Opus 5.6 blocks research on pretraining language models"
    date: 2026-12-18
    category: breaking
    topic: "AI access"
    summary: "This is a catch-up on Anthropic's December 18 announcement. The block went live with Claude Opus 5.6 on December 21. It covers pretraining data, tokenizers, architectures, optimizers and scaling for language models of any size. Blocked work moves to Opus 5.5 with a notice in the apps, while API developers must opt in to that fallback. Anthropic says the aim is to slow the spread of risky AI advances and estimates that fewer than 0.1% of sessions are affected. Opus 5.6, Sonnet 5.6 and Fable 5.2 are also trained to know less about this work, and no notice tells you when that matters. Anthropic's internal research models do not have these limits, which some people criticized."
    next: "If you train language models, run your usual tasks. Record which ones switch models and which answers get worse. Anthropic says it may block more areas in future models, possibly including reinforcement learning."
    sources:
      - label: "Anthropic's announcement and reasons"
        url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
      - label: "Opus 5.6 launch and its safeguards"
        url: "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
  - title: "Cloudflare will switch off 1.1.1.1 in Belgium on January 9"
    date: 2026-12-10
    category: breaking
    topic: "Internet infrastructure"
    summary: "This is a catch-up on a December 10 notice. A Brussels court ordered Cloudflare, Google and Cisco to block sites accused of piracy through their public DNS services, with penalties of €100,000 a day. Cloudflare says it cannot do that without fundamental changes to 1.1.1.1, so it will stop answering requests from Belgian addresses. It has appealed. The date moved from January 2 to January 9 to give people more time."
    next: "If you have users, servers or routers in Belgium, find anything set to 1.1.1.1 and test another DNS resolver before January 9."
    sources:
      - label: "Cloudflare's notice with the updated date"
        url: "https://blog.cloudflare.com/1111-withdrawal-from-belgium/"
  - title: "HCP Terraform is back after a security shutdown, with auto-apply off"
    date: 2026-12-07
    category: breaking
    topic: "Cloud infrastructure"
    summary: "This is a catch-up on an incident first disclosed on December 7. HashiCorp found malicious activity in its build systems on December 5, which exposed internal automation credentials. It then suspended HCP Terraform, its online service for managing cloud systems from code, and restored it by December 15. The service came back with auto-apply off. When it's on, planned changes go ahead without waiting for a person to confirm them. HashiCorp also kept more audit logs than usual for Standard and Premium customers, back to November 26 instead of the last 14 days. The latest update, from December 18 at 03:22 Vietnam time, says there is no evidence that customer data was accessed through a compromise of the platform. Some customers' API tokens may have been misused, and HashiCorp says it notified them."
    next: "Turn auto-apply back on only after reviewing your runs. Standard and Premium customers should export the extra audit logs before December 28, when the usual 14-day limit returns."
    sources:
      - label: "HashiCorp bulletin HCSEC-2026-64 and its updates"
        url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
---

What do you do when a tool you rely on changes its rules, or turns out not to be safe? Every story here ends with something you can check. If you run Ubuntu 26.10, Debian testing or Debian unstable, start with anacron. Standard and Premium customers of HCP Terraform have until December 28 to save the extra audit logs from its security incident. Some stories go back to December 7, because the blog had missed them.
