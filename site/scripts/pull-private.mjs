// Brings the private files into the build. Runs before `npm run dev` and `npm run build`.
//
// The full catalog (with my private notes on each tool) stays out of this public repo. It lives in a private companion
// folder (published as a private GitHub repo). This script fetches it from whichever source it can reach:
//
//   1. PRIVATE_DIR      a folder on this computer (set in site/.env.local). Default: a repo-radar-private folder two levels above this repo
//   2. PRIVATE_REPO     owner/name of the private GitHub repo, with PRIVATE_TOKEN (a read-only token).
//                       This is how Vercel gets it: both are set in the Vercel project's environment variables.
//   3. Neither          keeps a copy already in place, or (on this computer only) writes an empty stand-in
//                       so the site still builds. On Vercel it stops the build instead.
//
// What it writes is git-ignored, so the library never lands in this repo.
import { existsSync, readFileSync, writeFileSync, copyFileSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), ".."); // the site folder

// private file -> where the site reads it
const FILES = { "catalog/repos.json": "data/repos.private.json" };
const EMPTY = { "catalog/repos.json": "[]" };

// .env.local is read by Next.js at run time, not by this script, so read it here (without overriding real env vars).
for (const f of [".env.local", ".env"]) {
  const p = join(ROOT, f);
  if (!existsSync(p)) continue;
  for (const line of readFileSync(p, "utf-8").split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}

const dir = process.env.PRIVATE_DIR || resolve(ROOT, "..", "..", "..", "repo-radar-private");
// Trimmed, because a pasted value often carries a stray space or line break. A full URL is accepted too.
const repo = (process.env.PRIVATE_REPO || "").trim().replace(/^https:\/\/github\.com\//, "").replace(/\.git$|\/$/g, "");
const token = (process.env.PRIVATE_TOKEN || "").trim();
const branch = (process.env.PRIVATE_BRANCH || "main").trim();

async function fromGitHub(name) {
  const url = `https://api.github.com/repos/${repo}/contents/${name.split("/").map(encodeURIComponent).join("/")}?ref=${branch}`;
  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github.raw+json", "User-Agent": "pull-private" },
  });
  if (!res.ok) throw new Error(`GitHub said ${res.status} for ${name}. ${await why(res.status, name)}`);
  return Buffer.from(await res.arrayBuffer());
}

/** Turns a bare 401/404 into a plain reason: bad token, repo not shared with the token, or file missing. */
async function why(status, name) {
  if (status === 401) return "The token is wrong or expired: make a new one and update PRIVATE_TOKEN.";
  const h = { Authorization: `Bearer ${token}`, "User-Agent": "pull-private" };
  const r = await fetch(`https://api.github.com/repos/${repo}`, { headers: h }).catch(() => null);
  if (!r || r.status === 404)
    return `The token can't see "${repo}". Check PRIVATE_REPO is exactly owner/name, and that the token's ` +
      "Resource owner is that owner, with this repo under Repository access and Contents: Read-only.";
  if (!r.ok) return `GitHub answered ${r.status} for the repo itself.`;
  return `The repo is visible, but ${name} isn't on branch "${branch}". Push it, or set PRIVATE_BRANCH.`;
}

let failed = false;
for (const [name, target] of Object.entries(FILES)) {
  const out = join(ROOT, target);
  mkdirSync(dirname(out), { recursive: true });
  const local = join(dir, ...name.split("/"));
  if (existsSync(local)) {
    copyFileSync(local, out);
    console.log(`pull-private: ${name} from the private folder`);
  } else if (repo && token) {
    try {
      writeFileSync(out, await fromGitHub(name));
      console.log(`pull-private: ${name} from the private repo`);
    } catch (e) {
      console.error(`pull-private: ${e.message}`);
      failed = true;
    }
  } else if (existsSync(out)) {
    console.log(`pull-private: no private source set, keeping the ${name} already here`);
  } else if (process.env.VERCEL) {
    console.error(`pull-private: ${name} not found. Set PRIVATE_REPO and PRIVATE_TOKEN in the Vercel project.`);
    failed = true;
  } else {
    writeFileSync(out, EMPTY[name]);
    console.log(`pull-private: no private source set, ${name} is empty (the site builds without it)`);
  }
}
// On Vercel a missing or failed download stops the build, so a deploy never goes live without the private file.
if (failed && process.env.VERCEL) process.exit(1);
