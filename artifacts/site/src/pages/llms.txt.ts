import type { APIRoute } from "astro";
import { ABOUT } from "../lib/about-copy";
import { publishedJournal } from "../lib/content";
import { HOME } from "../lib/home-copy";
import { LOCALES, UI } from "../lib/i18n";
import { isLive, productUrl, visibleProducts } from "../lib/products";
import { aboutUrl, absolute, BRAND, CONTACT_EMAIL, HOME_LOCALES, homeUrl, SITE, TAGLINE } from "../lib/site";

// /llms.txt: a short, factual description of Petit Mokus for AI assistants,
// in the llms.txt layout (a title, a quoted summary, then sections of links).
// It is written in English and built from the same copy as the homepage and
// the About page, so it cannot drift from what visitors read.
const LANGUAGE_NAMES = new Intl.DisplayNames(["en"], { type: "language" });
const names = (codes: readonly string[]) => codes.map((code) => LANGUAGE_NAMES.of(code)).join(", ");

export const GET: APIRoute = async () => {
  // Every English Journal article, newest first, so an assistant can find the page that answers a question.
  const articles = await publishedJournal("en");
  const h = HOME.en;
  const products = visibleProducts().filter(isLive);
  const body = [
    `# ${BRAND}`,
    "",
    `> ${h.lead} ${h.story[0]}`,
    "",
    `${h.story[1]} The tagline is "${TAGLINE}".`,
    "",
    `${h.fits[1].text} The site is available in ${names(LOCALES)}.`,
    "",
    "## Products",
    "",
    ...products.map((p) => `- [${p.fullName}](${productUrl(p, "en")}): ${sentence(p.oneLiner.en)} Available in ${names(p.locales)}.`),
    "",
    "## About",
    "",
    `- [${ABOUT.en.title}](${absolute(aboutUrl("en"))}): who makes Petit Mokus, what each product is and where the name comes from.`,
    ...HOME_LOCALES.filter((l) => l !== "en").map((l) => `- [${ABOUT[l].title}](${absolute(aboutUrl(l))}): the same page in ${LANGUAGE_NAMES.of(l)}.`),
    `- [Contact](mailto:${CONTACT_EMAIL}): ${CONTACT_EMAIL}`,
    "",
    "## Journal",
    "",
    `- [Journal](${absolute("/en/journal/")}): ${UI.en.journalLead}`,
    `- [Product updates](${absolute("/en/updates/")}): what is new in the products.`,
    "",
    "## Journal articles",
    "",
    ...articles.map((post) => `- [${post.data.title}](${absolute(`/en/journal/${post.id}/`)}): ${sentence(post.data.description)}`),
    "",
    "## Optional",
    "",
    `- [Homepage](${absolute(homeUrl("en"))}): every product on one page.`,
    `- [Sitemap](${SITE}/sitemap.xml): every public page on petitmokus.com, in every language.`,
    "",
  ].join("\n");
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
};

/** One line, ending in a full stop. */
function sentence(line: string): string {
  const trimmed = line.trim();
  return /[.!?]$/.test(trimmed) ? trimmed : `${trimmed}.`;
}
