# Pushes Repo Radar's own output to GitHub, so the live site picks up new tools without a manual push.
# Run by the Windows task "Repo Radar auto-push" (see docs/setup.md). Safe by design:
#   - commits ONLY catalog/ and digests/ (site code you are still editing is never touched, even if staged)
#   - pushes only if your laptop had nothing unpushed before this commit, and never force-pushes
#   - never asks for a login (fails quietly instead) and logs every run to data/autopush.log
$repo = Split-Path -Parent $PSScriptRoot
$log = Join-Path $repo "data\autopush.log"
Set-Location $repo
$env:GIT_TERMINAL_PROMPT = "0"
$env:GCM_INTERACTIVE = "never"

function Write-Log($msg) {
    New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
    Add-Content -Path $log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $msg) -Encoding utf8
}

$paths = @("catalog", "digests")

# Don't step on a half-finished merge or rebase, and only work on main.
if ((Test-Path ".git\MERGE_HEAD") -or (Test-Path ".git\rebase-merge") -or (Test-Path ".git\rebase-apply")) { Write-Log "skipped: a merge or rebase is in progress"; exit 0 }
$branch = (git branch --show-current).Trim()
if ($branch -ne "main") { Write-Log "skipped: on branch '$branch', not main"; exit 0 }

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
Write-Log ("pushed: " + (($changes | Measure-Object).Count) + " changed file(s) in catalog/ and digests/")
