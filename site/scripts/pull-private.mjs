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
const repo = process.env.PRIVATE_REPO;
const token = process.env.PRIVATE_TOKEN;
const branch = process.env.PRIVATE_BRANCH || "main";

async function fromGitHub(name) {
  const url = `https://api.github.com/repos/${repo}/contents/${name.split("/").map(encodeURIComponent).join("/")}?ref=${branch}`;
  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github.raw+json", "User-Agent": "pull-private" },
  });
  if (!res.ok) throw new Error(`GitHub said ${res.status} for ${name}`);
  return Buffer.from(await res.arrayBuffer());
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
      console.error(`pull-private: ${e.message}. Check PRIVATE_REPO and PRIVATE_TOKEN.`);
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
