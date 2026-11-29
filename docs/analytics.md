# Analytics (GA4)

One GA4 property, `G-7BEQT7FNFW`, covers all of petitmokus.com:

- Parent site (homepages, Journal, Updates, Wishes page, 404):
  `artifacts/site/src/components/Analytics.astro`, included by `layouts/Base.astro`.
  Loads only on the host `petitmokus.com`, so `*.pages.dev` previews and local
  builds send nothing.
- Kids (`/{locale}/kids/`): the same tag in `artifacts/petit-mokus/index.html`.

## New pages are tagged automatically

Any page built with `layouts/Base.astro` gets the tag with no extra step, and
new Kids screens live inside the Kids shell, which already has it. A build check
makes sure nothing slips through: `artifacts/site/scripts/check-analytics.mjs`
runs after `astro build` and again over the assembled site (Kids included), and
fails the build when a page has no GA4 tag or names another GA4 property. A page
that must stay untagged goes in its `EXEMPT` list with a written reason.

BabyNaming and PlanIt are out of scope on purpose: they keep cookieless Vercel
Web Analytics (decision of 29 Nov 2026). Atelier uses Fourthwall's analytics.

Settings on both: Consent Mode v2 (ads denied, analytics granted, no banner
yet), IP anonymised, Google signals and ad personalisation off.

## Where traffic comes from

GA4 sorts every session into a channel by itself. Read it in
**Reports > Acquisition > Traffic acquisition**:

| What you want                    | Dimension                     | Values you will see                                                                                                      |
| -------------------------------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Channel totals                   | Session default channel group | Organic Search, Organic Social, Direct, Referral                                                                         |
| Instagram vs Pinterest vs Google | Session source / medium       | `l.instagram.com / referral`, `instagram / social`, `pinterest.com / referral`, `pinterest / social`, `google / organic` |
| One campaign or post             | Session campaign              | the `utm_campaign` value                                                                                                 |

Instagram and Pinterest referrals land in **Organic Social** automatically.
Google, Bing, DuckDuckGo and Ecosia land in **Organic Search**.

### Why UTM tags still matter

The Instagram app opens links in its own browser and often sends no referrer,
so untagged Instagram visits show up as **Direct**. Every link we post
ourselves should carry UTM tags. Use lowercase, always the same spelling.

| Where                | URL                                                                                                   |
| -------------------- | ----------------------------------------------------------------------------------------------------- |
| Instagram bio        | `https://petitmokus.com/en/?utm_source=instagram&utm_medium=social&utm_campaign=bio`                  |
| Instagram story link | `https://petitmokus.com/en/journal/<slug>/?utm_source=instagram&utm_medium=social&utm_campaign=story` |
| Pinterest pin        | `https://petitmokus.com/en/journal/<slug>/?utm_source=pinterest&utm_medium=social&utm_campaign=pin`   |
| Pinterest profile    | `https://petitmokus.com/en/?utm_source=pinterest&utm_medium=social&utm_campaign=profile`              |
| Newsletter (later)   | `?utm_source=newsletter&utm_medium=email&utm_campaign=<issue>`                                        |

`utm_medium=social` with source `instagram` or `pinterest` is what GA4 needs to
file the session under Organic Social. Paid posts would use `utm_medium=paid`
instead (Paid Social).

Links between products (BabyNaming, PlanIt, Wishes) already carry
`utm_source=petitmokus` from the suite registry; that is internal navigation,
not an acquisition channel.

## One-time GA4 admin steps (in the GA4 web interface)

1. **Admin > Data streams > the web stream**: check that it is for
   `https://petitmokus.com` and that Enhanced measurement is on (page views,
   scrolls, outbound clicks, site search).
2. **Admin > Data settings > Data retention**: set event data to 14 months
   (the default is 2).
3. **Admin > Data streams > Configure tag settings > List unwanted referrals**:
   add `petitmokus.com` so moving between the site and its subdomains does not
   start a new "referral" session.
4. Optional, for a one-click Instagram / Pinterest split:
   **Admin > Data display > Channel groups > Create new channel group**, copy
   the default group and add two channels above Organic Social:
   - `Instagram`: Session source matches regex `instagram`
   - `Pinterest`: Session source matches regex `pinterest`
     Then pick that group in Traffic acquisition.
5. Optional: link Google Search Console (`sc-domain:petitmokus.com`) under
   **Admin > Product links > Search Console links** to see search queries.
