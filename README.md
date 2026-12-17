# Crochet Library

**Every stitch, both languages** — a crochet stitch dictionary and free
pattern library built around the #1 confusion in crochet: US and UK terms
name the same stitches differently. A US single crochet **is** a UK double
crochet; every page of this site shows both names side by side.

- Colour: **#880E4F** (hard plum) on pure white — Crochet Library's own fleet colour.
- **Stitch dictionary: 44 stitches** in `data_stitches.py` / `data_stitches2.py` /
  `data_stitches3.py` — the basics (chain → double treble, magic ring, post stitches),
  12 texture stitches, 6 shells & lace, 5 clusters/bobbles/puffs, and 11 squares,
  motifs & special techniques (granny square, sunburst, C2C, Tunisian, filet…).
  Each stitch page carries: US term + abbreviation, UK term + abbreviation,
  difficulty, category, numbered step-by-step instructions (HowTo JSON-LD),
  a generated illustration (labelled as an illustration on the page), the
  standard chart symbol for the 7 core stitches (drawn as inline SVG in
  `build.py`), yarn & hook notes, "good for", FAQ (FAQPage JSON-LD), and
  cards linking the free patterns that use the stitch.
- **Free patterns: 17 originals** in `data_patterns.py` — granny square blanket,
  first scarf, moss stitch dishcloth, ribbed beanie, market tote, V-stitch baby
  blanket, coasters, amigurumi bunny, bobble pillow, star cowl, waffle blanket,
  chevron baby blanket, C2C blanket, puff beanie, Tunisian washcloth, sunburst
  cushion, filet table runner. Each has materials, gauge, finished size,
  a suggested yarn-colour palette, stitches-used cards (with UK names) and
  full row-by-row instructions. No sign-up, no paid second half.
- **Pattern Builder (`/pattern-builder/`, added 7 Dec 2026):** the winner-pattern
  workflow on top of the library — every stitch page carries a "Start a project
  with this stitch" button and the homepage hero has a pick-a-stitch picker,
  both opening the builder with that stitch loaded. Big tap-friendly +/− row
  counter, the stitch's own row/round-repeat reminder pulled verbatim from its
  dictionary steps (never invented), optional target rows with progress %,
  and projects (name, stitch, rows, target, last-updated) saved in the
  visitor's browser localStorage only — honestly labelled "saved on this
  device only", no sign-up, counter auto-persists across reloads. Logic in
  `assets/js/builder.js` (storage core exposed as `window.CrochetProjects`);
  tests: `python3 tests/test_builder.py` (204 checks incl. reminder ==
  dictionary-steps fidelity) + `node tests/test_builder_js.js` (20 checks:
  save/resume/delete, progress %, persistence across a simulated reload).
- **Tools:** US ↔ UK terms converter (instant, client-side) + full chart;
  abbreviations glossary with a live filter (the dangerous sc/dc/tr shifts
  flagged); hook-size conversion chart (mm / US / old UK); yarn-weight chart
  (CYC 0–7); a 12-step **Learn Crochet in Order** beginner path; finder +
  difficulty/family filters on the dictionary and pattern indexes.
- **Terminology is the product's accuracy core** and follows the Craft Yarn
  Council equivalents: sc US = dc UK, dc US = tr UK, hdc US = htr UK,
  tr US = dtr UK, dtr US = trtr UK. Hook chart values are the standard
  published conversions (5.00 mm = US H-8 = UK 6, etc.).
- Build: `python3 build.py` → 73 static pages + sitemap.xml (72 URLs) +
  robots.txt + IndexNow key file. Data lives in the `data_*.py` modules;
  tools run from `assets/js/app.js` (shared with the pages).
- Verify (all passing, 7 Dec 2026): `python3 tests/spotcheck.py` — **189 checks**:
  core terminology vs CYC equivalents, converter table == dictionary data,
  hook chart vs standard conversions, counts (44 stitches / 17 patterns),
  unique slugs, all cross-links resolve, every stitch has substantive steps,
  every pattern is complete. Local serve check: all key routes return 200,
  and all 44 stitch illustrations are present and valid JPEGs.
- Illustrations: 44 generated images (one per stitch) in
  `assets/img/stitches/<slug>.jpg`, plum-yarn flat-vector style, honestly
  captioned as illustrations on every page — the written steps are the
  authority. Pattern pages show yarn-colour palette strips, not fake photos.
- Ads: fleet Adsterra slot pattern (page-top 728×90, page-bottom 300×250 +
  Native, labelled footer Smartlink). Slots are empty placeholders until
  this site's own invoke keys are pasted into `assets/js/ads.js` during the
  launch chain. **No popunder, no social bar — ever.**
- Assumed production URL: https://crochet-library.pages.dev (confirm at Pages
  creation; if the project name differs, update `BASE` in build.py and rebuild).
- IndexNow key: `02194c792292ea9b2975feefd70de952` (key file at repo root;
  submit with `tools/submit_indexnow.py` once live).
- Assets: `python3 tools/gen_assets.py` regenerates og.png + favicons (PIL;
  the icon is a drawn yarn ball).

Live at https://crochet-library.pages.dev (verified 11 Dec 2026). Deep review
11 Dec: see `REVIEW_11DEC.md` — whole-pattern US↔UK converter added, print
stylesheet fixed (was blank), glossary + 10 pattern-arithmetic faults fixed,
SEO titles/descriptions brought to 72/72 in range. Adsterra slots remain empty
pending this site's own keys (see `CHAIN_OWED.md`).

## Question pages (fleet push slot 31, 17 Dec 2026)

- **How much yarn for a blanket?** `/how-much-yarn-for-a-blanket/` — estimator by
  size/stitch/yarn weight with skeins-to-buy, plus a swatch-weigh calculator
  (your tension beats every chart). Ranges stated honestly; model on the page.
- **What size hook for amigurumi?** — table on `/hook-sizes/` (one to two sizes
  below the label, light test).
- **What do I need to start crochet?** `/what-do-i-need-to-start-crochet/` —
  beginner kit, now generated by `build.py` (was an orphan page).
