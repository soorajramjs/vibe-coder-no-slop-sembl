<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
    <img src="docs/assets/banner-light.svg" alt="Sembl by Sooraj Ram: build your app from proven parts, no AI slop" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://kitbash-bice.vercel.app"><img src="https://img.shields.io/badge/live-kitbash--bice.vercel.app-2350c8?style=flat-square" alt="Live site"></a>
  <img src="https://img.shields.io/badge/tools-306%20hand--checked-1b1e23?style=flat-square" alt="306 hand-checked tools">
  <img src="https://img.shields.io/badge/Next.js-16-1b1e23?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js 16">
  <img src="https://img.shields.io/badge/AI%20spend-%E2%82%B90-2f8a3c?style=flat-square" alt="AI spend: zero">
</p>

<p align="center">
  <b>Don't ship the toy version. Build your app from proven parts.</b><br>
  Describe your app in plain words. Get a repo for every part, and one prompt your AI builder can follow. No AI slop.
</p>

<p align="center">
  <a href="https://kitbash-bice.vercel.app">Try it</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#repo-radar">Repo Radar</a> ·
  <a href="docs/setup.md">Setup guide</a>
</p>

<br>

## What is this

A lot of people now build apps with Claude Code, Cursor or Antigravity without writing code. They type a five-line prompt and ship the first thing that comes back: a demo that looks like every other AI-made app and breaks the first time someone else uses it. The AI does exactly what it's told. What it rarely says is: *"a free, proven project for this already exists, and it's better than what I'm about to write."*

Sembl fills that gap. You describe your app, like *"an app where I save recipes from any website and plan my week's meals."* I split it into parts (the main feature, how it looks, saving data, going live…), match each part to an open-source repo that already works, and write **one prompt** that builds it properly. Where I don't have a repo I trust, I say so and write out the logic instead.

The name comes from *assemble*: good apps aren't written from scratch, they're put together from parts that already work.

## Why I built it

I'm not a developer. I build with Claude Code, and the biggest jumps in quality never came from better prompts. They came from finding the right open-source project at the right moment: a design kit for a better look, a proper database instead of browser storage, a public-API list for data.

That discovery was luck. Sembl makes it a habit: a hand-checked catalog, sorted by what you want to do, not by programming language. And because every plan includes a design part and proven repos for the hard parts, what you build doesn't come out as AI slop.

## Caveats

- **Hand-picked, not complete.** 306 tools today (279 on GitHub, 27 on Hugging Face). If nothing fits a part, I say so and write out the logic instead.
- **Free AI models vary.** Picks are ranked by free model tiers through the Inference Switchboard, so the same question can get slightly different picks. Code makes the shortlist, so the AI can never suggest a tool that isn't in the catalog.
- **"5 minutes" means for a non-coder with an AI builder.** Tools marked "1 hr+" need a server or more setup.
- **Some tools have conditions.** Scrapers for big platforms are for personal research only, and a few licences need credit (AGPL, CC-BY). Each tool's page says so.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-it-works-dark.svg">
    <img src="docs/assets/how-it-works-light.svg" alt="Describe, quick taps, review parts, copy one prompt; the switchboard picks from a code-made shortlist and Repo Radar keeps the catalog fresh" width="100%">
  </picture>
</p>

1. **You describe it.** In plain words, on the home page or the plan page. If something important is missing (who uses it, phone or computer, private data), I ask up to 3 quick questions you answer with a tap, or skip.
2. **I split it into parts.** The switchboard breaks the app into building blocks, without seeing any tools, so your goal is never bent to fit them: the main feature, how it looks, screens, saving data, sign-in, reminders, going live, and so on.
3. **I check the catalog for each part.** Code shortlists tools per part; the switchboard picks one per part, by ID, from that list only, and marks it a real fit or only the closest thing. The main feature never gets a "closest". If nothing fits, I say "no repo I trust" and tell your AI builder to build that part directly.
4. **You paste one prompt.** Each part shows its repo, two lines on why it matters for your app and one on how it shapes it. Below them sits one prompt that holds every part, in order. You can swap the repo for any part, or ask for only quick ones.

## What you get

| | |
|---|---|
| **A plan, not a list** | Your app broken into parts (design, data, sign-in, reminders…), each with a repo or an honest "none" |
| **One prompt for everything** | Every part in order, each with its repo link, goal and a task written for your app |
| **Quick questions first** | Up to 3 tap-to-answer questions when the ask is vague, always skippable |
| **No invented or stretched repos** | The AI ranks a code-made shortlist; anything else it returns is thrown away. Weak fits are labelled "closest I have" |
| **Swap any part** | "Show another option" re-checks one part without redoing the plan |
| **Browse with a filter that stays put** | All tools on one page; topic, time and search stick under the header while you scroll |
| **A page for every tool** | What it is, when to use it, time to set up, licence, links, the prompt, and what it works well with |
| **Honest time labels** | 5 min, 20 min or 1 hr+ on every tool, so you know what you're signing up for |
| **Zero spend** | Static pages plus one route on free AI tiers. No database, no login |

## Repo Radar

Repo Radar keeps Sembl fresh. Every Monday, Wednesday and Friday it:
1. searches GitHub for repos created in the last 90 days, plus a few proven older ones
2. reads each README and keeps only tools that pass my filter: 14 topic lanes (data collection, public datasets, design
   themes, consumer AI apps, analysing data without code, maps, automation, making content, production-readiness, open
   models, extending Claude and more) and three gates, all of which must pass:
   - **Lane fit:** it belongs clearly to one lane.
   - **Usable within a week without real coding:** a browser version, an installer, a copy-in theme, or something an AI
     builder can install in one go. The effort label is honest.
   - **Hard no-list:** coding agents, agent swarms, IDEs, frameworks, dev infra, "Pro"/cracked installers, anti-detect
     tools, and anything that looks up private people.
3. adds the picks to the catalog, each with a public "why", when to use it, the time it takes and a ready prompt

It also emails a short digest to its owner, then the site rebuilds with the new tools.

**What stays private.** The filter itself, the run guide, the search queries, the full catalog with my own notes on each
tool, and the digests live in a private companion repo. This repo holds the site and the catalog commands. Before every
build, [`site/scripts/pull-private.mjs`](site/scripts/pull-private.mjs) fetches the catalog (from the private folder on my
PC, or on Vercel from the private repo with a read-only token), and
[`export-catalog.mjs`](site/scripts/export-catalog.mjs) keeps only the public fields for the site. To run your own radar,
start a `repo-radar-private` folder with your own `catalog/repos.json`; the [setup guide](docs/setup.md) shows how.

```bash
python radar.py find survey      # search the catalog
python radar.py jobs             # tools per topic
python radar.py mark <repo> useful "note"
```

## Run it locally

You need Node 22+ and Python 3.11+.

```bash
cd site
npm install
npm run dev        # http://localhost:3000, exports the catalog first
```

Without switchboard settings, planning falls back to keyword matching only. The [setup guide](docs/setup.md) covers the switchboard key, Vercel and the radar.

## Files that matter

| File | What it holds |
|---|---|
| [`site/`](site) | The Sembl website (Next.js). [`scripts/export-catalog.mjs`](site/scripts/export-catalog.mjs) copies public fields only |
| [`site/scripts/pull-private.mjs`](site/scripts/pull-private.mjs) | Brings the private catalog in before dev and build (private folder, or private repo + token) |
| [`site/app/api/match/route.ts`](site/app/api/match/route.ts) | Plan my app: parts, quick questions, a repo or written-out logic per part |
| [`site/app/api/explore/route.ts`](site/app/api/explore/route.ts) | Explore repos: one question, answered only from the catalog |
| `radar.py`, `render_email.py` | Repo Radar: catalog commands and the email (they read and write the private folder) |
| [`scripts/autopush-radar.ps1`](scripts/autopush-radar.ps1) | Pushes the private catalog after a run, then asks Vercel to rebuild |
| *private repo* | `catalog/repos.json` (the source of truth), `profile.md` (the filter), `RUN_GUIDE.md`, `scout.py`, `digests/` |

## License

Not decided yet; the repo is private for now. The repos Sembl points to each keep their own licence, shown on their page.
