"""Repo Radar: the store of every repo picked for the digest.

catalog/repos.json (in the private folder) is the source of truth. REPOS.md and repos.csv are rebuilt from it.

  python radar.py add picks.json          merge new picks (refuses repeats), then rebuild
  python radar.py seen                    every repo already picked (for the next run's no-repeat check)
  python radar.py find <words...>         search picks while building, e.g. find pixel game
  python radar.py lane c                  list one lane (a-f)
  python radar.py mark owner/repo useful "note"   status: new | tried | useful | skip
  python radar.py build                   rebuild REPOS.md and repos.csv
  python radar.py today owner/repo        record the run's "Try this one today" pick
  python radar.py stale                   untouched picks older than 30 days, not yet resurfaced
  python radar.py resurfaced owner/repo   mark a stale pick as resurfaced once (then it is left alone)
  python radar.py jobs                    the "I want to..." job list and counts
"""
import csv, json, os, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# The catalog, runs and digests live in the private companion folder (its own private repo), not in this repo.
# PRIVATE_DIR overrides; the default is a repo-radar-private folder two levels up.
PRIVATE = Path(os.environ.get("PRIVATE_DIR") or ROOT.parent.parent / "repo-radar-private")
STORE = PRIVATE / "catalog" / "repos.json"
LANES = {"a": "Data collection", "b": "Public datasets", "c": "Design themes",
         "d": "Consumer AI apps", "e": "Consumer and FMCG", "f": "Plug-and-play trending",
         "g": "Analyse data without code", "h": "Field and retail ops", "i": "Maps and location",
         "j": "Automate routine work", "k": "Make content", "l": "Extend Claude",
         "m": "Make it production-ready", "n": "Open models and AI parts"}
STATUSES = ("new", "tried", "useful", "skip")
# "I want to..." jobs: the public site sorts by these, not by tech category.
JOBS = ("collect consumer voice", "find data", "study a brand or market", "make it look good",
        "make slides and visuals", "make games", "try AI apps", "build an app faster",
        "analyse data", "map locations", "run field audits", "automate routine work",
        "make podcasts and content", "extend Claude",
        "make it production-ready", "use open AI models")
REQUIRED = ("repo", "lane", "type", "what", "why_for_you", "public_why", "jobs", "use_when", "effort", "first_try", "prompt")
FIELDS = ["repo", "url", "try_url", "lane", "type", "what", "why_for_you", "public_why", "jobs", "pairs_with",
          "use_when", "effort", "first_try", "prompt", "stars_at_pick", "created", "license", "picked_on", "status",
          "try_today", "resurfaced", "notes"]
LISTS = ("use_when", "jobs", "pairs_with")


def load():
    return json.loads(STORE.read_text(encoding="utf-8")) if STORE.exists() else []


def save(rows):
    STORE.parent.mkdir(exist_ok=True)
    rows.sort(key=lambda r: (r["lane"], r["repo"].lower()))
    STORE.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    build(rows)


def build(rows=None):
    rows = load() if rows is None else rows
    with open(PRIVATE / "catalog" / "repos.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({**r, **{k: "; ".join(r.get(k, [])) for k in LISTS}})
    out = ["# Repo Radar catalog", "",
           "Generated from `catalog/repos.json` by `radar.py build`. Don't edit by hand.",
           "While building, search it with `python radar.py find <words>`.", ""]
    for key, name in LANES.items():
        lane = [r for r in rows if r["lane"] == key]
        if not lane:
            continue
        out += [f"## {key}. {name}", ""]
        for r in lane:
            tag = "evergreen" if r["type"] == "evergreen" else "new"
            out += [f"### [{r['repo']}]({r['url']}) · {tag} · {r['effort']} · status: {r['status']}",
                    f"- **What:** {r['what']}",
                    f"- **Why for you:** {r['why_for_you']}",
                    f"- **Public why:** {r['public_why']}",
                    f"- **Jobs:** {', '.join(r['jobs'])}",
                    f"- **Use when:** {', '.join(r['use_when'])}"]
            if r.get("pairs_with"):
                out.append(f"- **Pairs with:** {', '.join(r['pairs_with'])}")
            out += [
                    f"- **First try:** {r['first_try']}" + (f" ({r['try_url']})" if r.get("try_url") else "")]
            if r.get("notes"):
                out.append(f"- **Notes:** {r['notes']}")
            out.append("")
    (PRIVATE / "catalog" / "REPOS.md").write_text("\n".join(out), encoding="utf-8")


def add(path):
    rows = load()
    have = {r["repo"].lower() for r in rows}
    new = json.loads(Path(path).read_text(encoding="utf-8"))
    added, skipped = [], []
    for p in new:
        missing = [k for k in REQUIRED if not p.get(k)]
        bad_jobs = [j for j in p.get("jobs", []) if j not in JOBS]
        if missing or p["lane"] not in LANES or bad_jobs:
            sys.exit(f"bad pick {p.get('repo')}: missing {missing}, unknown lane, or unknown jobs {bad_jobs}")
        if p["repo"].lower() in have:
            skipped.append(p["repo"])
            continue
        p.setdefault("url", f"https://github.com/{p['repo']}")
        p.setdefault("picked_on", date.today().isoformat())
        p.setdefault("status", "new")
        p.setdefault("notes", "")
        p.setdefault("pairs_with", [])
        rows.append(p)
        have.add(p["repo"].lower())
        added.append(p["repo"])
    save(rows)
    print(f"added {len(added)}, refused {len(skipped)} repeats: {', '.join(skipped) or 'none'}")


STOP = {"the", "and", "for", "with", "want", "need", "how", "can", "make", "made", "build", "built", "app", "use",
          "using", "into", "from", "that", "this", "my", "our", "your", "get", "some", "more", "better", "tool", "tools"}
SYN = {"website": ["site", "website"], "site": ["site", "website"], "down": ["down", "uptime", "outage"],
       "users": ["users", "people", "visitors"], "friends": ["friends", "people", "users"],
       "online": ["online", "host", "hosting", "link"], "slides": ["slides", "deck", "presentation", "pptx"],
       "deck": ["deck", "slides", "presentation"], "hindi": ["hindi", "indian languages", "indic"],
       "tamil": ["tamil", "indian languages", "indic"], "voice": ["voice", "speech", "audio"]}


def find(words):
    import re
    words = [w.lower() for w in words if w.lower() not in STOP and len(w) > 2]
    groups = [SYN.get(w, [w]) for w in words]
    rank = {"useful": 0, "tried": 1, "new": 2, "skip": 3}
    hits = []
    for r in load():
        if r["status"] == "skip":
            continue
        blob = " ".join([r["repo"], r["what"], r["why_for_you"], r.get("public_why", ""), " ".join(r["use_when"]),
                         " ".join(r.get("jobs", [])), LANES[r["lane"]]]).lower()
        score = sum(any(re.search(r"\b" + re.escape(s) + r"(s|es)?\b", blob) for s in g) for g in groups)
        if score:
            hits.append((-score, rank.get(r["status"], 2), r))
    for _, _, r in sorted(hits, key=lambda h: (h[0], h[1])):
        print(f"{r['repo']}  [{LANES[r['lane']]} · {r['effort']} · {r['status']}]\n  {r['what']}\n  use when: {', '.join(r['use_when'])}\n  {r['url']}\n")
    if not hits:
        print("nothing in the radar for that")


def mark(repo, status, note=""):
    if status not in STATUSES:
        sys.exit(f"status must be one of {STATUSES}")
    rows = load()
    for r in rows:
        if r["repo"].lower() == repo.lower():
            r["status"] = status
            if note:
                r["notes"] = (r.get("notes", "") + f" [{date.today()}] {note}").strip()
            save(rows)
            print(f"{r['repo']} -> {status}")
            return
    sys.exit(f"{repo} not in the radar")


def set_field(repo, field, value):
    rows = load()
    for r in rows:
        if r["repo"].lower() == repo.lower():
            r[field] = value
            save(rows)
            print(f"{r['repo']}: {field} = {value}")
            return
    sys.exit(f"{repo} not in the radar")


def stale():
    cutoff = (date.today() - timedelta(days=30)).isoformat()
    for r in load():
        if r["status"] == "new" and not r.get("resurfaced") and r["picked_on"] <= cutoff:
            print(f"{r['repo']}  picked {r['picked_on']}  use when: {', '.join(r['use_when'])}")


def backfill(path):
    """Add new fields (public_why, jobs, pairs_with) to existing picks from a {repo: {field: value}} file."""
    patch = {k.lower(): v for k, v in json.loads(Path(path).read_text(encoding="utf-8")).items()}
    rows = load()
    for r in rows:
        for k, v in patch.get(r["repo"].lower(), {}).items():
            if k == "jobs" and any(j not in JOBS for j in v):
                sys.exit(f"unknown job in {r['repo']}: {v}")
            r[k] = v
    save(rows)
    print(f"patched {sum(r['repo'].lower() in patch for r in rows)} picks")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    cmd = a[0] if a else "help"
    if cmd == "add" and len(a) == 2:
        add(a[1])
    elif cmd == "seen":
        print("\n".join(r["repo"] for r in load()))
    elif cmd == "find" and len(a) > 1:
        find(a[1:])
    elif cmd == "lane" and len(a) == 2:
        for r in load():
            if r["lane"] == a[1]:
                print(f"{r['repo']}  [{r['status']}]  {r['what']}")
    elif cmd == "mark" and len(a) >= 3:
        mark(a[1], a[2], " ".join(a[3:]))
    elif cmd == "build":
        build()
    elif cmd == "today" and len(a) == 2:
        set_field(a[1], "try_today", date.today().isoformat())
    elif cmd == "resurfaced" and len(a) == 2:
        set_field(a[1], "resurfaced", date.today().isoformat())
    elif cmd == "stale":
        stale()
    elif cmd == "backfill" and len(a) == 2:
        backfill(a[1])
    elif cmd == "jobs":
        rows = load()
        for j in JOBS:
            print(f"{sum(j in r.get('jobs', []) for r in rows):3}  {j}")
    else:
        print(__doc__)
