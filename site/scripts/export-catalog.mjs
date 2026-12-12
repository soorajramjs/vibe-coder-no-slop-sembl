// Builds data/tools.json for the site from the private catalog, keeping PUBLIC fields only.
// scripts/pull-private.mjs fetches the catalog into data/repos.private.json first (git-ignored).
// Personal fields (why_for_you, first_try, notes, status, try_today, resurfaced) never reach the site.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "..", "data", "repos.private.json");
const out = join(here, "..", "data", "tools.json");

const rows = JSON.parse(readFileSync(src, "utf-8"));
const slug = (repo) => repo.toLowerCase().replace(/^hf:/, "hf-").replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
// Readable names where the repo's own folder name is generic.
const NAMES = {
  "phosphor-icons/homepage": "Phosphor Icons", "anthropics/skills": "Anthropic Skills", "kobotoolbox/kpi": "KoboToolbox",
  "getodk/collect": "ODK Collect", "modelcontextprotocol/servers": "MCP reference servers", "limelit-co/open": "Limelit Open",
  "mediacloud/web-search": "Media Cloud", "toddrjones/datasets": "Free Datasets for Social Science", "the-pudding/data": "The Pudding data",
  "googletrends/data": "Google Trends data", "game-icons/icons": "Game Icons", "fivethirtyeight/data": "FiveThirtyEight data",
  "rfordatascience/tidytuesday": "TidyTuesday datasets", "dubinc/dub.link": "Dub", "upptime/upptime": "Upptime",
};
const nameOf = (repo) => NAMES[repo] ?? repo.replace(/^hf:/, "").split("/").pop();
const byRepo = new Map(rows.map((r) => [r.repo.toLowerCase(), r]));

// Stable part numbers per lane (A1, A2 ... M7), sorted by name.
const counters = {};
const sorted = [...rows].sort((a, b) => a.lane.localeCompare(b.lane) || nameOf(a.repo).localeCompare(nameOf(b.repo)));
const part = new Map();
for (const r of sorted) {
  counters[r.lane] = (counters[r.lane] || 0) + 1;
  part.set(r.repo, `${r.lane.toUpperCase()}${counters[r.lane]}`);
}

const fallbackPrompt = (r, name) =>
  `Help me add ${name} (${r.url.replace(/^https:\/\//, "")}) to this project. What it's for: ${r.public_why} ` +
  `Explain each step in plain words, and tell me what you'll change before changing anything.`;

// Every prompt should carry the tool's link so the AI builder finds the right project.
const withLink = (prompt, url) => {
  const host = url.replace(/^https:\/\//, "").replace(/\/$/, "");
  return prompt.toLowerCase().includes(host.toLowerCase()) ? prompt : `${prompt.replace(/\s+$/, "")} (Tool: ${host})`;
};

const tools = rows.map((r) => {
  const name = nameOf(r.repo);
  return {
    id: slug(r.repo),
    repo: r.repo,
    name,
    part: part.get(r.repo),
    url: r.url,
    tryUrl: r.try_url || null,
    lane: r.lane,
    type: r.type,
    what: r.what,
    why: r.public_why,
    jobs: r.jobs || [],
    useWhen: r.use_when || [],
    effort: r.effort,
    prompt: r.prompt ? withLink(r.prompt, r.url) : fallbackPrompt(r, name),
    promptIsDraft: !r.prompt,
    pairsWith: (r.pairs_with || []).filter((p) => byRepo.has(p.toLowerCase())).map(slug),
    license: r.license || "unclear",
    source: r.repo.startsWith("hf:") ? "huggingface" : "github",
  };
});

mkdirSync(dirname(out), { recursive: true });
writeFileSync(out, JSON.stringify(tools));
console.log(`export-catalog: ${tools.length} tools (${tools.filter((t) => t.promptIsDraft).length} with draft prompts) -> data/tools.json`);
