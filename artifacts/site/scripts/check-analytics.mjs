// Analytics check. Every HTML page that ships on petitmokus.com must carry the
// GA4 tag, so a new public page is measured from the day it goes live. Fails
// when a page:
//
//   1. lacks the property id or the gtag loader (for example a new page that
//      does not use layouts/Base.astro, which includes components/Analytics.astro);
//   2. mentions any other GA4 property id.
//
//   node scripts/check-analytics.mjs           the parent site build (dist/)
//   node scripts/check-analytics.mjs <folder>  any built folder
//
// Runs after `astro build` (see package.json) and again over the assembled
// site, Kids included (scripts/assemble-site.mjs). docs/analytics.md explains
// the setup.
import { readdirSync, readFileSync } from "node:fs";
import { dirname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

export const GA_ID = "G-7BEQT7FNFW";
const LOADER = "googletagmanager.com/gtag/js";

// Pages that must stay untagged, by path relative to the checked folder.
// Keep this empty unless there is a written reason next to the entry.
const EXEMPT = new Set([]);

const htmlFiles = (dir) =>
  readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = join(dir, e.name);
    if (e.isDirectory()) return htmlFiles(p);
    return e.name.endsWith(".html") ? [p] : [];
  });

/** Returns the problems found in `dir`; an empty list means every page is tagged. */
export function checkAnalytics(dir) {
  const errors = [];
  const pages = htmlFiles(dir);
  if (pages.length === 0) errors.push(`No HTML pages found in ${dir}`);
  for (const file of pages) {
    const page = relative(dir, file);
    if (EXEMPT.has(page)) continue;
    const html = readFileSync(file, "utf8");
    if (!html.includes(GA_ID) || !html.includes(LOADER)) {
      errors.push(
        `${page}: no GA4 tag (use layouts/Base.astro, or add components/Analytics.astro)`,
      );
    }
    const others = [
      ...new Set(html.match(/\bG-[A-Z0-9]{8,12}\b/g) ?? []),
    ].filter((id) => id !== GA_ID);
    if (others.length)
      errors.push(`${page}: unexpected GA4 property ${others.join(", ")}`);
  }
  return { errors, count: pages.length };
}

if (
  process.argv[1] &&
  resolve(process.argv[1]) === fileURLToPath(import.meta.url)
) {
  const site = join(dirname(fileURLToPath(import.meta.url)), "..");
  const dir = resolve(process.argv[2] ?? join(site, "dist"));
  const { errors, count } = checkAnalytics(dir);
  if (errors.length) {
    console.error(`Analytics check failed:\n  ${errors.join("\n  ")}`);
    process.exit(1);
  }
  console.log(`Analytics check passed: ${count} pages carry GA4 ${GA_ID}.`);
}
