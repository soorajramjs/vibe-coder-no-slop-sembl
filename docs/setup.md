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

`npm run dev` and `npm run build` first run two scripts:

1. `scripts/pull-private.mjs` copies `catalog/repos.json` from the private companion folder (`PRIVATE_DIR` in
   `site/.env.local`, default `D:\repo-radar-private`) into `site/data/repos.private.json`.
2. `scripts/export-catalog.mjs` writes `site/data/tools.json` with **public fields only**. Personal fields (`why_for_you`,
   `first_try`, `notes`, `status`) never reach the site.

`site/data/` is git-ignored and rebuilt every time.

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

1. Push this repo to GitHub. The catalog, filter and digests are no longer in it.
2. Publish the private folder: GitHub Desktop → **File → Add local repository** → `D:\repo-radar-private` →
   **Publish repository**, with **Keep this code private** ticked.
3. A read-only token for it: github.com → Settings → Developer settings → **Fine-grained tokens** → Generate.
   Repository access: **Only select repositories** → `repo-radar-private`. Permissions: **Contents: Read-only**.
4. In Vercel: Add New → Project → import the public repo. **Root Directory:** `site`.
5. Environment variables (production and preview): `SWITCHBOARD_URL`, `SWITCHBOARD_KEY`, `PRIVATE_REPO`
   (`<your-github-name>/repo-radar-private`) and `PRIVATE_TOKEN` (the token, marked Sensitive).
6. A deploy hook, so new radar picks go live: Vercel → Project → Settings → Git → **Deploy Hooks** → create one for `main`.
   Put it in `D:\repo-radar-private\.env` as `RADAR_DEPLOY_HOOK=<the URL>` (that file is git-ignored).
7. Deploy. After that, every push redeploys, and so does every auto-push of the catalog.

If the token is wrong or expired, the build stops with "GitHub said 401/404" instead of going live with an empty catalog.

Command-line version (already done once for this project):

```bash
cd site
npx vercel link --yes --project kitbash
npx vercel project update kitbash --root-directory site --source-files-outside-root-directory
npx vercel env add SWITCHBOARD_URL production
npx vercel env add SWITCHBOARD_KEY production --sensitive
```

For a one-off deploy from your machine, run from the repo root (`.vercelignore` keeps `.env.local`, `data/` and `design/`
out of the upload). The build still pulls the catalog with `PRIVATE_REPO` and `PRIVATE_TOKEN`.

## 4. Repo Radar

Python 3.11+. No keys needed: GitHub's keyless search API finds candidates, and the picking is done by Claude in a
scheduled task that follows `RUN_GUIDE.md` in the private folder. `radar.py` and `render_email.py` read and write the
private folder (`PRIVATE_DIR`, default `D:\repo-radar-private`); `scout.py`, the filter and the run files live there.

| Command | What it does |
|---|---|
| `python scout.py` (in the private folder) | Fresh candidates from the last 90 days into its `data/` |
| `python radar.py add picks.json` | Adds picks; refuses repeats and picks missing a prompt or public fields |
| `python radar.py find <words>` | Searches the catalog |
| `python radar.py mark <repo> useful "note"` | Records what you tried |
| `python render_email.py <private folder>/data/run_<date>.json` | Builds the email and its Markdown copy in the private `digests/` |

After a run adds tools, the auto-push (below) pushes the private repo and pings the deploy hook, and the site rebuilds.

## 5. Redraw the README images

```bash
python docs/make_assets.py
```

## Auto-push the radar's output

A Windows task, **Repo Radar auto-push**, runs `scripts/autopush-radar.ps1` daily at 7 PM and 11:30 PM (and at the next
start-up if the laptop was off). It works on the **private** repo only: it commits and pushes `catalog/` and `digests/`
there, then calls `RADAR_DEPLOY_HOOK` so Vercel rebuilds with the new tools. It never touches this public repo, never
force-pushes, and won't push if you have your own unpushed commits; in that case it commits the radar files and leaves the
push to you. Every run is logged in the private folder's `data/autopush.log`.

- Run it now: `Start-ScheduledTask -TaskName "Repo Radar auto-push"`
- Turn it off: `Disable-ScheduledTask -TaskName "Repo Radar auto-push"`
- Remove it: `Unregister-ScheduledTask -TaskName "Repo Radar auto-push" -Confirm:$false`
