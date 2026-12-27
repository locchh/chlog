#!/usr/bin/env python3
"""List GitHub projects an owner started and then stopped updating.

  python3 scripts/stopped-projects.py NVlabs openai --from 2026-01-01 --to 2026-06-30

Quiet means archived, or no code pushed for --quiet-days. The pattern is a guess
from the README. Read the project before repeating it. Set GITHUB_TOKEN for a
higher search limit. Exits 1 if any owner could not be read.
"""
import argparse, datetime as dt, json, os, re, sys, time
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

MOVED = r"(?:repo(?:sitory)?|project|code|development)\b[^.\n]{0,30}\b(?:has|have|was|is)?\s*(?:been )?(?:moved|migrated|merged) (?:in)?to\b|superseded by"
CLOSED = r"no longer (?:being )?(?:actively )?(?:maintained|developed|supported)|\bnot (?:being )?(?:actively )?maintained|\bunmaintained\b|(?:project|repo|repository|package) (?:is|has been) (?:now )?(?:deprecated|archived|retired)"
DEMO = r"reference implementation|proof[- ]of[- ]concept|\bevent demo\b|\bis (?:an?|the) (?:\w+ )?(?:demo|example|sample|research prototype)\b"
PAPER = r"arxiv\.org/|@(?:article|misc|inproceedings)\s*\{"


def fetch(url, tries=2):
    headers = {"User-Agent": "stopped-projects-script", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN") and url.startswith("https://api.github.com/"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code in (403, 429) and tries > 1 and "/search/" in url:
            print("Search limit reached. Waiting one minute.", file=sys.stderr)
            time.sleep(61)
            return fetch(url, tries - 1)
        raise


def started(owner, a):
    query = f"org:{owner} created:{a.start}..{a.end} fork:false"
    items, total, page = [], 1, 1
    while len(items) < total and page <= a.pages:
        d = json.loads(fetch("https://api.github.com/search/repositories?" + urllib.parse.urlencode(
            {"q": query, "sort": "stars", "order": "desc", "per_page": 100, "page": page})))
        total, page = d["total_count"], page + 1
        items += d["items"]
        if not d["items"]:
            break
    return items, total


def classify(text, archived):
    """Return the likely pattern and the README words behind it."""
    hit = {k: re.search(p, text, re.I) for k, p in
           (("moved", MOVED), ("closed", CLOSED), ("demo", DEMO), ("paper", PAPER))}
    order = ("moved", "demo", "closed", "paper") if hit["closed"] else ("moved", "paper", "demo")
    name = next((k for k in order if hit[k]), "closed" if archived else "silent")
    if archived and name in ("paper", "demo") and not hit["closed"]:
        name = "closed"
    m = hit["closed"] if name == "demo" and hit["closed"] else hit.get(name)
    if not m:
        return name, "archived on GitHub" if archived else "no note found in the README"
    return name, " ".join(text[max(0, m.start() - 60):m.end() + 60].split())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    today = dt.datetime.now(dt.timezone.utc)
    p.add_argument("owners", nargs="+", help="GitHub organizations")
    p.add_argument("--from", dest="start", default=(today - dt.timedelta(days=365)).date().isoformat())
    p.add_argument("--to", dest="end", default=(today - dt.timedelta(days=180)).date().isoformat())
    p.add_argument("--quiet-days", type=int, default=90)
    p.add_argument("--min-stars", type=int, default=100, help="only list projects with this many stars")
    p.add_argument("--show", type=int, default=10, help="projects to list per owner")
    p.add_argument("--pages", type=int, default=3, help="pages of 100 projects to read per owner")
    a = p.parse_args()
    cut, failed = today - dt.timedelta(days=a.quiet_days), False
    when = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))

    def note(repo):
        for name in ("README.md", "Readme.md", "readme.md", "README.rst", "README"):
            try:
                text = fetch(f"https://raw.githubusercontent.com/{repo['full_name']}/HEAD/{name}")
            except (urllib.error.URLError, TimeoutError):
                continue
            return classify(text, repo["archived"])
        return "unknown", "README could not be read"

    print(f"Created {a.start} to {a.end}. Quiet = archived or no push for {a.quiet_days} days. Checked {today:%Y-%m-%d}.")
    for owner in a.owners:
        try:
            repos, total = started(owner, a)
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as e:
            why = "no such owner, or nothing public" if getattr(e, "code", 0) == 422 else e
            print(f"\n## {owner}: could not be read ({why})")
            failed = True
            continue
        quiet = [r for r in repos if r["archived"] or when(r["pushed_at"]) < cut]
        early = sum((when(r["pushed_at"]) - when(r["created_at"])).days <= 30 for r in quiet)
        share = f"{100 * len(quiet) / len(repos):.0f}%" if repos else "none started"
        part = f", read only the {len(repos)} with most stars" if len(repos) < total else ""
        print(f"\n## {owner}: {total} started{part}, {len(quiet)} quiet ({share}), {early} stopped within 30 days")
        top = [r for r in quiet if r["stargazers_count"] >= a.min_stars][:a.show]
        with ThreadPoolExecutor(8) as pool:
            for r, (name, why) in zip(top, pool.map(note, top)):
                print(f"- [{name}] {r['html_url']} · {r['stargazers_count']} stars · last push {r['pushed_at'][:10]}\n"
                      f"  {r['description'] or 'No description'}\n  README: {why}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
