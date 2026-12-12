"""Render a radar run into an Outlook-safe HTML email and a Markdown copy.

  python render_email.py <private folder>/data/run_<date>.json

Run file shape:
{"date": "2026-12-07",
 "picks": ["owner/repo", ...],                      # this run's picks, already added with radar.py add
 "try_today": {"repo": "owner/repo", "note": "why today + the 10-minute step"},   # any catalog repo
 "back_from_shelf": {"repo": "owner/repo", "note": "..."} or null,
 "left_out": "one line on what was considered and dropped",
 "empty_lanes": ["f"]}
Writes digests/<date>.html and digests/<date>.md in the private folder, and prints the subject line.
"""
import html, json, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from radar import LANES, PRIVATE, load  # noqa: E402

DIGESTS = PRIVATE / "digests"

INK, MUTED, PAPER, RULE, ACCENT, TINT = "#1f1d1a", "#6b655c", "#fbf8f2", "#e3dccf", "#b4441f", "#f3ebdc"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', Arial, sans-serif"
e = html.escape


def tag(text):
    return (f'<span style="font:600 12px {SANS};color:{MUTED};border:1px solid {RULE};'
            f'padding:1px 7px;border-radius:9px;white-space:nowrap">{e(text)}</span>')


def pick_html(r):
    link = f'<a href="{r["url"]}" style="color:{INK};text-decoration:none;border-bottom:1px solid {ACCENT}">{e(r["repo"])}</a>'
    kind = "evergreen" if r["type"] == "evergreen" else "new"
    tryline = e(r["first_try"]) + (f' <a href="{r["try_url"]}" style="color:{ACCENT}">Open</a>' if r.get("try_url") else "")
    return f'''<tr><td style="padding:14px 0;border-bottom:1px solid {RULE}">
<div style="font:700 17px {SERIF};color:{INK};margin-bottom:4px">{link} &nbsp;{tag(kind)} {tag(r["effort"])}</div>
<div style="font:15px/1.5 {SANS};color:{INK}">{e(r["what"])}</div>
<div style="font:15px/1.5 {SANS};color:{INK};margin-top:4px"><b>Why you:</b> {e(r["why_for_you"])}</div>
<div style="font:14px/1.5 {SANS};color:{MUTED};margin-top:4px"><b>Try:</b> {tryline}</div>
</td></tr>'''


def box(label, r, note):
    link = f'<a href="{r["url"]}" style="color:{INK}">{e(r["repo"])}</a>'
    return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{TINT};border-left:4px solid {ACCENT};margin:18px 0">
<tr><td style="padding:14px 18px">
<div style="font:700 12px {SANS};letter-spacing:1.5px;text-transform:uppercase;color:{ACCENT}">{label}</div>
<div style="font:700 19px {SERIF};color:{INK};margin:4px 0">{link}</div>
<div style="font:15px/1.55 {SANS};color:{INK}">{e(note)}</div>
</td></tr></table>'''


def main(run_path):
    sys.stdout.reconfigure(encoding="utf-8")
    run = json.loads(Path(run_path).read_text(encoding="utf-8"))
    cat = {r["repo"].lower(): r for r in load()}
    picks = [cat[p.lower()] for p in run["picks"]]
    d = date.fromisoformat(run["date"])
    nice = f"{d.day} {d.strftime('%b %Y')}"
    issues = len(list(DIGESTS.glob("*.html"))) + 1
    new = sum(p["type"] != "evergreen" for p in picks)

    body = [f'''<div style="font:700 12px {SANS};letter-spacing:2px;text-transform:uppercase;color:{ACCENT}">Repo Radar · {nice}</div>
<div style="font:700 30px {SERIF};color:{INK};margin:6px 0 4px">{len(picks)} repos worth your time</div>
<div style="font:15px {SANS};color:{MUTED}">{new} new, {len(picks) - new} evergreen. Picked against your profile, not the trending page.</div>''']
    t = run.get("try_today")
    if t:
        body.append(box("Try this one today · 10 min", cat[t["repo"].lower()], t["note"]))
    md = [f"# Repo Radar · {nice}", "", f"{len(picks)} picks: {new} new, {len(picks) - new} evergreen.", ""]
    if t:
        md += [f"> **Try this one today (10 min): [{t['repo']}]({cat[t['repo'].lower()]['url']})**", f"> {t['note']}", ""]

    for key, name in LANES.items():
        lane = [p for p in picks if p["lane"] == key]
        if not lane and key not in run.get("empty_lanes", []):
            continue
        body.append(f'<div style="font:700 13px {SANS};letter-spacing:1.5px;text-transform:uppercase;color:{MUTED};margin-top:26px;padding-bottom:6px;border-bottom:2px solid {INK}">{key}. {e(name)}</div>')
        md += [f"## {key}. {name}"]
        if not lane:
            body.append(f'<div style="font:15px {SANS};color:{MUTED};padding:12px 0">Nothing worth your time here this round.</div>')
            md += ["Nothing worth your time here this round.", ""]
            continue
        body.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' + "".join(pick_html(p) for p in lane) + "</table>")
        for p in lane:
            md += [f"**[{p['repo']}]({p['url']})** · {'evergreen' if p['type'] == 'evergreen' else 'new'} · {p['effort']}",
                   p["what"], f"*Why you:* {p['why_for_you']}", f"*Try:* {p['first_try']}", ""]

    b = run.get("back_from_shelf")
    if b:
        body.append(box("Back from the shelf", cat[b["repo"].lower()], b["note"]))
        md += [f"**Back from the shelf: [{b['repo']}]({cat[b['repo'].lower()]['url']})** {b['note']}", ""]
    if issues % 2 == 0:
        allr = list(cat.values())
        counts = {s: sum(r["status"] == s for r in allr) for s in ("tried", "useful", "skip")}
        line = f"Your radar so far: {len(allr)} repos, {counts['tried'] + counts['useful']} tried, {counts['useful']} marked useful, {counts['skip']} skipped."
        body.append(f'<div style="font:15px {SANS};color:{INK};margin-top:22px">{e(line)}</div>')
        md += [line, ""]
    if run.get("left_out"):
        body.append(f'<div style="font:14px/1.5 {SANS};color:{MUTED};margin-top:22px"><b>Considered and left out:</b> {e(run["left_out"])}</div>')
        md += [f"**Considered and left out:** {run['left_out']}", ""]
    body.append(f'<div style="font:13px/1.5 {SANS};color:{MUTED};margin-top:26px;padding-top:12px;border-top:1px solid {RULE}">Tried one? Tell Claude "mark &lt;repo&gt; useful" (or tried / skip) and the radar learns. Everything sent lives in D:\\Musings\\repo-radar\\catalog.</div>')

    page = f'''<!doctype html><html><body style="margin:0;background:{PAPER}">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{PAPER}"><tr><td align="center" style="padding:28px 16px">
<table role="presentation" width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%"><tr><td>
{"".join(body)}
</td></tr></table></td></tr></table></body></html>'''
    DIGESTS.mkdir(exist_ok=True)
    (DIGESTS / f"{run['date']}.html").write_text(page, encoding="utf-8")
    (DIGESTS / f"{run['date']}.md").write_text("\n".join(md), encoding="utf-8")
    lead = t["repo"].split("/")[-1] if t else picks[0]["repo"].split("/")[-1]
    print(f"SUBJECT: Repo Radar · {nice} · {len(picks)} picks · try {lead} today")


if __name__ == "__main__":
    main(sys.argv[1])
