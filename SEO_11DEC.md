# Crochet Library — SEO / Query Pass, 11 Dec 2026

Live: https://crochet-library.pages.dev · Branch `main` · Colour #880E4F (unchanged)
Builds on REVIEW_11DEC.md (same day: titles ≤60 + descriptions 140–160 already 72/72).
No ranking promised — aim only. Counts honest: 44 stitches, 17 patterns, 72 indexable
pages + 404. Ads slots exactly as settled and still **empty** (no Adsterra keys exist
for this site; none invented; no popunder/social bar).

## Query map (top how-to queries → page that answers them)
1. "how to crochet for beginners" → /learn/ (retitled; H1 now query-led; FAQ + HowTo schema added)
2. "how to crochet [stitch]" (magic ring, granny square, double crochet…) → /stitches/<slug>/
   (all 44 titles now "How to crochet … — US & UK…", ≤60 chars; H2 "How to crochet X step by step")
3. "US to UK crochet terms converter / what is UK treble in US" → /us-uk-terms/ (already strong; kept)
4. "free crochet patterns for beginners" → /patterns/ (retitled; honest "& Beyond", levels filterable)
5. "crochet hook size chart / what hook for worsted/DK" → /hook-sizes/ (worsted/DK FAQ added)
6. "how much yarn for a blanket / crochet blanket sizes" → /pattern-builder/#blanket-sizes
   (new standard sizes chart, inches+cm, feeding the existing gauge & yardage calculator;
   FAQ states plainly why no single yardage number is honest)
7. "what does dc/sc mean in crochet" → /abbreviations/ (FAQ section + schema added; was none)
8. "DK yarn US equivalent / worsted weight" → /yarn-weights/ (FAQ section + schema added; was none)
9. "crochet pattern generator / row counter" → /pattern-builder/ (retitled to name both tools)

Competitor ideas only (whole-pattern converter already matched in REVIEW_11DEC;
blanket-sizes + yarn-estimate pairing is the standard calculator pattern, original text).

## Fixes shipped
- Titles: 44/44 stitch titles query-led; learn/patterns/builder/dictionary retitled;
  all 72 titles unique ≤60, descriptions 140–160 (re-verified, tests/test_seo11dec.py, 546 checks).
- OG/Twitter: stitch + pattern pages now use their own illustration as og:image
  (was one generic image sitewide); twitter:image, og:image:alt, og:locale, theme-color added.
- Schema: breadcrumbs 3-level on stitch/pattern pages (Home → Dictionary/Patterns → page);
  ItemList on /stitches/ (44) and /patterns/ (17); HowTo image on stitch/pattern/learn;
  FAQPage added to abbreviations, yarn-weights, learn (visible text matches schema).
- Internal linking: "Related pages" was arbitrary next-5-in-file-order; now topical
  clusters (reference shelf ↔ each other; stitch/pattern pages → converter/glossary/
  hook/yarn reference). All internal links resolve (0 broken, checked in test run).
- Sitemap: exact 72 URLs, honest `<lastmod>2026-12-11</lastmod>` added (pages changed
  this pass). robots.txt unchanged, points at sitemap. Canonicals on all 72; 404 noindex.
- Alt text de-duplicated ("Illustration of Double crochet crochet stitch" → "…Double crochet crochet"
  on cards; main figure keeps full label). Logo alt="" is decorative beside brand text — correct.
- Mobile/speed: unchanged layout; lazy images with width/height already in place.
  Illustration recompression (1920px → ~1200px WebP) remains a deferred optimisation —
  not done this pass to avoid binary churn alongside the SEO diff.

## YOUR OWN RESULT evidence
- Converter: tests/test_converter_js.js — 11 exact conversions incl. round-trip, PASS.
- Builder/generator/gauge: test_builder(.py/_js), test_generator(.py/_js) PASS;
  calculator arithmetic is the visitor's own swatch numbers scaled, assumptions stated on page.
- Print: print CSS hides nav/footer/ads/buttons, prints page content (fixed in REVIEW_11DEC);
  Print buttons on 44 stitch + 17 pattern pages. Not re-rendered in a real browser this pass.
- spotcheck + test_review11dec + new test_seo11dec (546 checks) all PASS.

## Parked / deferrals (owner chain, unchanged)
- GSC + Bing property/sitemap submission: PARKED (needs owner's signed-in accounts;
  verification metas already in every head). IndexNow submitted after deploy.
- GA4 property, Adsterra registration + keys, Pinterest pin pack, WebMint hub card: owed (CHAIN_OWED.md).
- Left-handed instructions, video, image recompression: future.

Agent-claimed, awaiting Imad's verdict.
