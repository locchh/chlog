#!/usr/bin/env python3
"""Hunt hit projects on GitHub, both growing and stopped.

  python3 scripts/hunt-hit.py voice tts "voice cloning"     search by topic
  python3 scripts/hunt-hit.py --company NVlabs openai       search by company

A topic search lists fast-growing projects, popular stopped ones and active projects
whose README names a stopped one. Stopped means archived, or no code pushed for
--quiet-days. The pattern in brackets is a guess from the README. Open a project before
repeating it. Set GITHUB_TOKEN for a higher search limit. Exits 1 if a search failed.
"""
import argparse, datetime as dt, json, os, re, sys, time
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

NOW = dt.datetime.now(dt.timezone.utc)

MOVED = r"(?:repo(?:sitory)?|project|code|development)\b[^.\n]{0,30}\b(?:has|have|was|is)?\s*(?:been )?(?:moved|migrated|merged) (?:in)?to\b|superseded by"
CLOSED = r"no longer (?:being )?(?:actively )?(?:maintained|developed|supported)|\bnot (?:being )?(?:actively )?maintained|\bunmaintained\b|(?:project|repo|repository|package) (?:is|has been) (?:now )?(?:deprecated|archived|retired)"
DEMO = r"reference implementation|proof[- ]of[- ]concept|\bevent demo\b|\bis (?:an?|the) (?:\w+ )?(?:demo|example|sample|research prototype)\b"
PAPER = r"arxiv\.org/|@(?:article|misc|inproceedings)\s*\{"


def fetch(url, tries=2):
    headers = {"User-Agent": "hunt-hit-script", "Accept": "application/vnd.github+json"}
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

def search(query, count=100, page=1):
    d = json.loads(fetch("https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": query + " fork:false", "sort": "stars", "order": "desc", "per_page": count, "page": page})))
    return d["items"], d["total_count"]


def started(owner, a):
    items, total, page = [], 1, 1
    while len(items) < total and page <= a.pages:
        found, total = search(f"org:{owner} created:{a.start}..{a.end}", page=page)
        page += 1
        items += found
        if not found:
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


def when(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def ago(days):
    return (NOW - dt.timedelta(days=days)).date().isoformat()


def rate(r):
    """Stars per day since the project started."""
    return r["stargazers_count"] / max(1, (NOW - when(r["created_at"])).days)


def readme(repo):
    for name in ("README.md", "Readme.md", "readme.md", "README.rst", "README"):
        try:
            return fetch(f"https://raw.githubusercontent.com/{repo['full_name']}/HEAD/{name}")
        except (urllib.error.URLError, TimeoutError):
            continue
    return None


def each(work, items):
    with ThreadPoolExecutor(12) as pool:
        return list(pool.map(work, items))


def show(r, extra=""):
    print(f"- {r['html_url']} · {r['stargazers_count']} stars, {rate(r):.0f} a day · started {r['created_at'][:10]}"
          f" · last push {r['pushed_at'][:10]}{extra}\n  {(r['description'] or 'No description')[:200]}")


def show_stopped(repos):
    for r, text in zip(repos, each(readme, repos)):
        name, why = ("unknown", "could not be read") if text is None else classify(text, r["archived"])
        show(r, f" · [{name}]")
        print(f"  README: {why}")


def left_out(repos):
    """Name what was found but not listed, so a miss is easy to spot."""
    if repos:
        more = f", and {len(repos) - 40} more" if len(repos) > 40 else ""
        print(f"Found but not listed above ({len(repos)}): "
              + ", ".join(f"{r['full_name']} {r['stargazers_count']}" for r in repos[:40]) + more)


def lookalikes(repos):
    """Projects started within two days of five others with nearly the same stars."""
    def twin(r, o):
        return (r["owner"]["login"] != o["owner"]["login"]
                and abs((when(r["created_at"]) - when(o["created_at"])).total_seconds()) < 172800
                and abs(r["stargazers_count"] - o["stargazers_count"]) <= 12)
    return [r for r in repos if sum(twin(r, o) for o in repos) >= 5]


def by_topic(a):
    def find(words, where, limits):
        # GitHub allows five OR operators in one search.
        found = {}
        for i in range(0, len(words), 5):
            terms = " OR ".join(f'"{w}"' for w in words[i:i + 5])
            for r in search(f"{terms} in:{where} {limits} stars:>={a.min_stars}")[0]:
                found[r["full_name"]] = r
        return list(found.values())

    fields = "name,description,topics"
    alive = {r["full_name"]: r for days in (30, 90, 365)
             for r in find(a.words, fields, f"created:>={ago(days)} pushed:>={ago(30)}")}
    odd = lookalikes(list(alive.values()))
    hits = sorted((r for r in alive.values() if r not in odd), key=rate, reverse=True)
    print("\n## Growing: started in the last year, fastest first")
    for r in hits[:a.show * 2]:
        show(r)
    left_out(hits[a.show * 2:])

    stopped = sorted(find(a.words, fields, f"created:{a.start}..{a.end} pushed:<{ago(a.quiet_days)}"),
                     key=lambda r: -r["stargazers_count"])
    print("\n## Stopped, most stars first")
    show_stopped(stopped[:a.show])
    left_out(stopped[a.show:])

    names = [r["name"] for r in stopped[:a.show] if len(r["name"]) > 4] + a.also
    heirs = find(names, "readme,description,topics", f"created:>={ago(365)} pushed:>={ago(30)}") if names else []
    heirs = [r for r in heirs if r["name"].lower() not in map(str.lower, names) and "awesome" not in r["name"].lower()]
    uses = {r["full_name"]: [n for n in names if n.lower() in (text or "").lower()]
            for r, text in zip(heirs, each(readme, heirs))}
    heirs = sorted((r for r in heirs if uses[r["full_name"]]), key=rate, reverse=True)
    print("\n## Active, and the README names a stopped project")
    for r in heirs[:a.show]:
        show(r, " · names " + ", ".join(uses[r["full_name"]]))
    left_out(heirs[a.show:])

    if odd:
        print(f"\n## Check by hand: {len(odd)} projects started together with nearly the same stars")
        print(", ".join(r["full_name"] for r in odd[:40]) + (f", and {len(odd) - 40} more" if len(odd) > 40 else ""))


def by_company(owner, a):
    repos, total = started(owner, a)
    cut = NOW - dt.timedelta(days=a.quiet_days)
    quiet = [r for r in repos if r["archived"] or when(r["pushed_at"]) < cut]
    early = sum((when(r["pushed_at"]) - when(r["created_at"])).days <= 30 for r in quiet)
    share = f"{100 * len(quiet) / len(repos):.0f}%" if repos else "none started"
    part = f", read only the {len(repos)} with most stars" if len(repos) < total else ""
    print(f"\n## {owner}: {total} started from {a.start} to {a.end}{part}, "
          f"{len(quiet)} stopped ({share}), {early} within 30 days")
    print("### Growing: started in the last year, fastest first")
    hits = sorted(search(f"org:{owner} created:>={ago(365)} pushed:>={ago(30)} stars:>={a.min_stars}")[0], key=rate, reverse=True)
    for r in hits[:a.show]:
        show(r)
    left_out(hits[a.show:])
    print("### Stopped, most stars first")
    top = [r for r in quiet if r["stargazers_count"] >= a.min_stars]
    show_stopped(top[:a.show])
    left_out(top[a.show:])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("words", nargs="+", help="search words, or GitHub organizations with --company")
    p.add_argument("--company", action="store_true", help="treat the words as GitHub organizations")
    p.add_argument("--also", action="append", default=[], help="another stopped project to trace, by name")
    p.add_argument("--from", dest="start", default=ago(365), help="stopped projects: earliest start date")
    p.add_argument("--to", dest="end", default=ago(180), help="stopped projects: latest start date")
    p.add_argument("--quiet-days", type=int, default=90)
    p.add_argument("--min-stars", type=int, default=100)
    p.add_argument("--show", type=int, default=10, help="projects per list, doubled for growing ones in a topic search")
    p.add_argument("--pages", type=int, default=3, help="pages of 100 projects to read per company")
    a = p.parse_args()
    print(f"Checked {NOW:%Y-%m-%d}. Stopped = archived or no push for {a.quiet_days} days. At least {a.min_stars} stars.")
    failed = False
    for job in a.words if a.company else [None]:
        try:
            by_company(job, a) if a.company else by_topic(a)
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as e:
            why = "no such owner, or nothing public" if a.company and getattr(e, "code", 0) == 422 else e
            print(f"\n## {job or 'Topic search'}: could not be finished ({why})")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
