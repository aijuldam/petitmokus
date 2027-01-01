# Country baby-name articles

The 16 "most popular baby names in <country>" Journal articles (7 languages each, 112 files in
`artifacts/site/src/content/journal/`) are generated, not written by hand.

- `names.json`: the lists as published on Petit Mokus BabyNaming (`/en/top-names/<country>/<girls|boys>`), read on 2026-12-31.
- `parse.py <folder of downloaded list pages> names.json`: rebuilds `names.json` from those pages.
- `gen_countries.py names.json <journal folder>`: writes the 112 Markdown files. All wording, country names and slugs per language are in this file.

- `gen_art.py names.json <site folder>`: draws the 112 share images (flag, national symbol, the two number-one names) into
  `public/journal/names/`, one per article and language. The flags and symbols are drawn in `art.py`. Needs Google Chrome and Pillow.

To refresh after a list changes (for example Spain 2025): download the pages, run `parse.py`, then `gen_countries.py` and `gen_art.py`, then build the site.
A new year changes the slugs, so add redirects or keep the old files.
