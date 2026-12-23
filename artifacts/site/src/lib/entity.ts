import { HOME } from "./home-copy";
import { LOCALES, type Locale } from "./i18n";
import { REGISTRY } from "./products";
import { BRAND, CONTACT_EMAIL, homeUrl, SITE, SOCIAL_IMAGE, TAGLINE, WISHES_APP_URL, WISHES_LIVE } from "./site";

/**
 * The entity layer: one description of who Petit Mokus is, for search engines
 * and AI assistants. The homepage, the About page and the Journal all point
 * at the same Organization node through its @id, so they read as one brand.
 * Every fact here comes from copy already on the site (lib/home-copy.ts and
 * data/products.json): nothing is stated here that a visitor cannot read.
 */
export const ORGANIZATION_ID = `${SITE}/#organization`;
export const WEBSITE_ID = `${SITE}/#website`;

/**
 * The brand's other official addresses: the product hosts outside
 * petitmokus.com, read from the registry, plus the Wishes app once it is
 * live. Social profiles belong here too, once their addresses are in the repo.
 */
export function sameAs(): string[] {
  const hosts = REGISTRY.products
    .filter((p) => p.status === "live" && p.url !== null && new URL(p.url.replace("{locale}", "en")).origin !== SITE)
    .map((p) => new URL(p.url!).origin);
  if (WISHES_LIVE) hosts.push(new URL(WISHES_APP_URL).origin);
  return [...new Set(hosts)];
}

export function organizationNode(locale: Locale): Record<string, unknown> {
  return {
    "@type": "Organization",
    "@id": ORGANIZATION_ID,
    name: BRAND,
    url: `${SITE}${homeUrl(locale)}`,
    slogan: TAGLINE,
    description: HOME[locale].description,
    logo: { "@type": "ImageObject", url: SOCIAL_IMAGE, width: 512, height: 512 },
    image: SOCIAL_IMAGE,
    email: CONTACT_EMAIL,
    foundingLocation: { "@type": "Place", name: "Amsterdam" },
    knowsLanguage: [...LOCALES],
    sameAs: sameAs(),
  };
}

export function websiteNode(): Record<string, unknown> {
  return {
    "@type": "WebSite",
    "@id": WEBSITE_ID,
    name: BRAND,
    url: `${SITE}/`,
    inLanguage: [...LOCALES],
    publisher: { "@id": ORGANIZATION_ID },
  };
}

/** The short reference a Journal article uses for its publisher. */
export function publisherRef(): Record<string, unknown> {
  return { "@type": "Organization", "@id": ORGANIZATION_ID, name: BRAND, url: `${SITE}${homeUrl("en")}`, logo: { "@type": "ImageObject", url: SOCIAL_IMAGE } };
}
