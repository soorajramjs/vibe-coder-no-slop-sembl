<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
    <img src="docs/assets/banner-light.svg" alt="Sembl by Sooraj Ram: build your app from proven parts, no AI slop" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://sembl-build.vercel.app"><img src="https://img.shields.io/badge/live-try%20it-2350c8?style=flat-square" alt="Live site"></a>
  <img src="https://img.shields.io/badge/tools-300%2B%20hand--checked-1b1e23?style=flat-square" alt="300+ hand-checked tools">
  <img src="https://img.shields.io/badge/AI%20spend-%E2%82%B90-2f8a3c?style=flat-square" alt="AI spend: zero">
  <img src="https://img.shields.io/badge/code-private-6b6b66?style=flat-square" alt="Code: private">
</p>

<p align="center">
  <b>Don't ship the toy version. Build your app from proven parts.</b><br>
  Describe your app in plain words. Get a repo for every part, and one prompt your AI builder can follow. No AI slop.
</p>

<p align="center">
  <a href="https://sembl-build.vercel.app">Try it</a> ·
  <a href="#why-i-built-it">Why</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#how-i-built-it">How I built it</a>
</p>

<br>

> **Want the full code?** [Message me on LinkedIn](https://www.linkedin.com/in/sooraj-ram-4a206a162), more than happy to share it.<br>
> I'd rather teach people than feed bots that copy everything and learn nothing from it.<br>
> So this came through my gateway ([know more about it here](https://github.com/soorajramjs/myopensource)): the idea is open to everyone, the code goes person to person.

## What is this

A lot of people now build apps with Claude Code, Cursor or Lovable without writing code. They type a five-line prompt and
ship the first thing that comes back: a demo that looks like every other AI-made app and breaks the first time someone else
uses it.

Sembl fills that gap. You describe your app, like *"an app where I save recipes from any website and plan my week's meals."*
It splits the app into parts, finds a proven open-source project for each, and writes **one prompt** that builds it properly.

The name comes from *assemble*: good apps aren't written from scratch, they're put together from parts that already work.

<img src="docs/assets/home.png" alt="The Sembl home page" width="100%">

## Why I built it

I'm not a developer. I build with Claude Code, and the biggest jumps in quality never came from better prompts. They came
from finding the right open-source project at the right moment.

That discovery was luck. Sembl makes it a habit.

## What you get

| | |
|---|---|
| **A plan, not a list** | Your app broken into parts, each with a repo or an honest "none" |
| **One prompt for everything** | Every part in order, with a task written for your app |
| **Quick questions first** | Up to 3 tap-to-answer questions when the ask is vague, always skippable |
| **Swap any part** | Ask for another option without redoing the plan |
| **A page for every tool** | What it is, when to use it, time to set up, licence and links |
| **Honest time labels** | 5 min, 20 min or 1 hr+ on every tool |

## How I built it

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-it-works-dark.svg">
    <img src="docs/assets/how-it-works-light.svg" alt="Describe, quick taps, review parts, copy one prompt" width="100%">
  </picture>
</p>

- **The AI never invents a tool.** It can only choose from a catalog I keep.
- **Your idea comes first.** The app is split into parts before any tool is looked at, so your goal isn't bent to fit one.
- **It says when it doesn't know.** If there's no repo I trust, it writes out the logic instead.
- **The catalog stays fresh.** Repo Radar, my own scout, looks for new projects three times a week and keeps the few that pass my filter.

The filter, the matching and the full catalog with my notes stay private.

**Built with:** Next.js, Python, Vercel, and my [inference switchboard](https://github.com/soorajramjs/inference-api-switchboard).

## Caveats

- **Hand-picked, not complete.** If nothing fits, it says so.
- **Free AI models vary.** The same question can get slightly different picks.
- **"5 minutes" means for a non-coder with an AI builder.** Tools marked "1 hr+" need more setup.

## License

All rights reserved. This repo shares the idea, the screens and how it was approached. The code is private.
The repos Sembl points to each keep their own licence.
