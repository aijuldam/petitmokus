import type { APIRoute } from "astro";
import { publishedJournal, publishedUpdates } from "../lib/content";
import { JOURNAL_LOCALES } from "../lib/i18n";
import { aboutUrl, absolute, HOME_LOCALES, homeUrl, isoDate, KIDS_LOCALES, kidsUrl, WISHES_LIVE, wishesUrl } from "../lib/site";

// Every homepage, the Journal in every language, and Kids in every language
// it speaks. Drafts,
// preview hosts and the BabyNaming app are never listed here.
export const GET: APIRoute = async () => {
  const [posts, updates] = await Promise.all([publishedJournal(), publishedUpdates()]);
  const localJournals = await Promise.all(
    JOURNAL_LOCALES.map(async (locale) => ({ locale, posts: await publishedJournal(locale) })),
  );
  // The About page lists its other languages here too, matching the
  // hreflang links in each page's head (every version names all the others).
  const aboutAlternates = [
    ...HOME_LOCALES.map((l) => ({ hreflang: l as string, path: aboutUrl(l) })),
    { hreflang: "x-default", path: aboutUrl("en") },
  ];
  const urls: { path: string; lastmod?: string; alternates?: { hreflang: string; path: string }[] }[] = [
    ...HOME_LOCALES.map((l) => ({ path: homeUrl(l) })),
    ...HOME_LOCALES.map((l) => ({ path: aboutUrl(l), alternates: aboutAlternates })),
    ...(WISHES_LIVE ? HOME_LOCALES.map((l) => ({ path: wishesUrl(l) })) : []),
    { path: "/en/journal/" },
    ...posts.map((p) => ({ path: `/en/journal/${p.id}/`, lastmod: isoDate(p.data.updatedAt ?? p.data.publishedAt) })),
    { path: "/en/updates/" },
    ...updates.map((u) => ({ path: `/en/updates/${u.id}/`, lastmod: isoDate(u.data.publishedAt) })),
    ...localJournals.flatMap(({ locale, posts: local }) =>
      local.length === 0
        ? []
        : [
            { path: `/${locale}/journal/` },
            ...local.map((p) => ({ path: `/${locale}/journal/${p.id}/`, lastmod: isoDate(p.data.updatedAt ?? p.data.publishedAt) })),
          ],
    ),
    ...KIDS_LOCALES.map((code) => ({ path: kidsUrl(code) })),
  ];
  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ...urls.map((u) => {
      const links = (u.alternates ?? []).map((a) => `<xhtml:link rel="alternate" hreflang="${a.hreflang}" href="${absolute(a.path)}"/>`).join("");
      return `  <url><loc>${absolute(u.path)}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ""}${links}</url>`;
    }),
    "</urlset>",
    "",
  ].join("\n");
  return new Response(body, { headers: { "Content-Type": "application/xml; charset=utf-8" } });
};
