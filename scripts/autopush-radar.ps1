# Pushes Repo Radar's own output to GitHub, so the live site picks up new tools without a manual push.
# Run by the Windows task "Repo Radar auto-push" (see docs/setup.md). Safe by design:
#   - works on the PRIVATE companion repo (catalog, digests), never on this public repo
#   - commits ONLY catalog/ and digests/ there, pushes only if nothing else was waiting, never force-pushes
#   - then pings the site's Vercel deploy hook (RADAR_DEPLOY_HOOK in the private folder's .env), so the site rebuilds
#     and pulls the new catalog
#   - never asks for a login (fails quietly instead) and logs every run to data/autopush.log in the private folder
$public = Split-Path -Parent $PSScriptRoot
$repo = if ($env:PRIVATE_DIR) { $env:PRIVATE_DIR } else { Join-Path (Split-Path -Parent (Split-Path -Parent $public)) "repo-radar-private" }
$log = Join-Path $repo "data\autopush.log"
$env:GIT_TERMINAL_PROMPT = "0"
$env:GCM_INTERACTIVE = "never"

function Write-Log($msg) {
    New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
    Add-Content -Path $log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $msg) -Encoding utf8
}

if (-not (Test-Path (Join-Path $repo ".git"))) { Write-Log "skipped: the private folder is not a git repo yet ($repo)"; exit 0 }
Set-Location $repo

# The deploy hook URL lives only in the private folder's .env.
$hook = $null
$envFile = Join-Path $repo ".env"
if (Test-Path $envFile) {
    $line = Get-Content $envFile | Where-Object { $_ -match '^\s*RADAR_DEPLOY_HOOK\s*=' } | Select-Object -First 1
    if ($line) { $hook = ($line -split '=', 2)[1].Trim().Trim('"') }
}

$paths = @("catalog", "digests")

# Don't step on a half-finished merge or rebase, and only work on main.
if ((Test-Path ".git\MERGE_HEAD") -or (Test-Path ".git\rebase-merge") -or (Test-Path ".git\rebase-apply")) { Write-Log "skipped: a merge or rebase is in progress"; exit 0 }
$branch = (git branch --show-current).Trim()
if ($branch -ne "main") { Write-Log "skipped: on branch '$branch', not main"; exit 0 }
if (-not (git remote)) { Write-Log "skipped: the private repo isn't published to GitHub yet"; exit 0 }

$changes = git status --porcelain -- $paths
if (-not $changes) { Write-Log "nothing new from the radar"; exit 0 }

# Was everything already pushed before this run? If not, the person has their own commits waiting: don't push those.
git fetch --quiet origin main 2>$null
$unpushed = [int](git rev-list --count "origin/main..HEAD")
$behind = [int](git rev-list --count "HEAD..origin/main")

git add -- $paths
git commit --quiet -m ("Repo Radar: catalog update " + (Get-Date -Format "yyyy-MM-dd")) -- $paths
if ($LASTEXITCODE -ne 0) { Write-Log "commit failed (exit $LASTEXITCODE)"; exit 1 }

if ($behind -gt 0) { Write-Log "committed, not pushed: GitHub has $behind newer commit(s). Pull in GitHub Desktop, then push."; exit 0 }
if ($unpushed -gt 0) { Write-Log "committed, not pushed: you had $unpushed commit(s) of your own waiting. Push from GitHub Desktop when ready."; exit 0 }

git push --quiet origin main
if ($LASTEXITCODE -ne 0) { Write-Log "push failed (exit $LASTEXITCODE). Push from GitHub Desktop."; exit 1 }
$msg = "pushed: " + (($changes | Measure-Object).Count) + " changed file(s) in catalog/ and digests/"

if ($hook) {
    try { Invoke-RestMethod -Method Post -Uri $hook | Out-Null; $msg += "; site rebuild started" }
    catch { $msg += "; deploy hook failed, redeploy the site by hand" }
} else { $msg += "; no RADAR_DEPLOY_HOOK, so redeploy the site by hand" }
Write-Log $msg
