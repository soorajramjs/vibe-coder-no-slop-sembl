# Setup guide

How to run Sembl on your own machine, connect it to the Inference Switchboard, deploy it to Vercel, and run Repo Radar.
About 20 minutes.

## 1. Run the site locally

You need Node 22+.

```bash
cd site
npm install
npm run dev        # http://localhost:3000
```

`npm run dev` and `npm run build` first run `scripts/export-catalog.mjs`. It reads `../catalog/repos.json` and writes
`site/data/tools.json` with **public fields only**. Personal fields (`why_for_you`, `first_try`, `notes`, `status`) never
reach the site. `site/data/` is git-ignored and rebuilt every time.

## 2. Connect the chat to the switchboard

Without these two settings, the chat still works using keyword matching only.

1. In the switchboard folder, create an app key (stored in your private keys file, never in the repo):
   ```bash
   npm run new-app-key -- kitbash 300
   ```
2. Copy `site/.env.example` to `site/.env.local` and fill in:
   ```
   SWITCHBOARD_URL=https://inference-switchboard.vercel.app/v1
   SWITCHBOARD_KEY=<the key it printed>
   ```
3. Tell the live switchboard about the new key: in the switchboard folder run `npm run sync-keys`, then redeploy it
   (`npx vercel redeploy https://inference-switchboard.vercel.app --target production`).

## 3. Deploy to Vercel

1. Push this repo to GitHub (keep it **private**: `catalog/repos.json` and `digests/` contain personal notes).
2. In Vercel: Add New → Project → import the repo.
3. **Root Directory:** `site`. Keep **"Include files outside the root directory"** on, because the build reads `../catalog`.
4. Environment variables: `SWITCHBOARD_URL` and `SWITCHBOARD_KEY` (production and preview).
5. Deploy. After that, every push redeploys.

Command-line version (already done once for this project):

```bash
cd site
npx vercel link --yes --project kitbash
npx vercel project update kitbash --root-directory site --source-files-outside-root-directory
npx vercel env add SWITCHBOARD_URL production
npx vercel env add SWITCHBOARD_KEY production --sensitive
```

For a one-off deploy from your machine, run from the repo root (`.vercelignore` keeps `.env.local`, `data/`, `digests/` and
`design/` out of the upload).

## 4. Repo Radar

Python 3.11+. No keys needed: GitHub's keyless search API finds candidates, and the picking is done by Claude in a
scheduled task that follows [`RUN_GUIDE.md`](../RUN_GUIDE.md).

| Command | What it does |
|---|---|
| `python scout.py` | Fresh candidates from the last 90 days into `data/` |
| `python radar.py add picks.json` | Adds picks; refuses repeats and picks missing a prompt or public fields |
| `python radar.py find <words>` | Searches the catalog |
| `python radar.py mark <repo> useful "note"` | Records what you tried |
| `python render_email.py data/run_<date>.json` | Builds the email and its Markdown copy |

After a run adds tools, push from GitHub Desktop and the site rebuilds with them.

## 5. Redraw the README images

```bash
python docs/make_assets.py
```

## Auto-push the radar's output

A Windows task, **Repo Radar auto-push**, runs `scripts/autopush-radar.ps1` daily at 7 PM and 11:30 PM (and at the next
start-up if the laptop was off). It commits and pushes **only** `catalog/` and `digests/`, so Vercel rebuilds with the new
tools. It never touches other files, never force-pushes, and won't push if you have your own unpushed commits; in that case it
commits the radar files and leaves the push to you. Every run is logged in `data/autopush.log`.

- Run it now: `Start-ScheduledTask -TaskName "Repo Radar auto-push"`
- Turn it off: `Disable-ScheduledTask -TaskName "Repo Radar auto-push"`
- Remove it: `Unregister-ScheduledTask -TaskName "Repo Radar auto-push" -Confirm:$false`
