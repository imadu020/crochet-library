# Crochet Library — Deep Review, 11 Dec 2026 (queue #56)

Live: https://crochet-library.pages.dev · Branch `main` · Colour #880E4F (unchanged)

## Inventory (recomputed)
- 73 HTML pages (72 indexable + 404); sitemap exactly 72 URLs, 0 missing/extra.
- **44 stitches** (basics 10, texture 12, shells & lace 6, clusters/bobbles/puffs 5,
  squares/motifs/special 11), each illustrated (44/44 JPEGs present), US+UK terms,
  steps, HowTo + FAQ schema. **17 original patterns**, materials/gauge/size/row-by-row.
- Tools: Pattern Builder (row counter + saved projects), Pattern Generator
  (verbatim stitch steps), gauge & yardage calculator, US↔UK converter + chart,
  abbreviations glossary, hook-size chart, yarn-weight chart, 12-step Learn path.
- Ads: slots present (page-top ×73, page-bottom ×73, stitch-after-steps ×44,
  pattern-after-instructions ×17, builder-after-counter ×1) but **empty** — no
  Adsterra keys for this site in repo or fleet records; none invented. No
  popunder/social bar. Smartlink unwired (no key; no genuine download on site).

## YOUR OWN RESULT findings (fixed)
1. **Print was blank**: print CSS hid everything except `.pattern-card`, so
   printing any stitch/pattern page produced an empty sheet despite "printable"
   claims. Rewritten: prints the page content, hides nav/footer/ads/buttons.
   Added Print buttons to all 44 stitch + 17 pattern pages.
2. **Glossary errors**: dc row claimed "UK dc does not exist" (false — UK dc =
   US sc); tr/sc rows muddled; sk UK given as "skip" (UK: miss). Fixed, added
   gauge/tension + yo/yoh rows.
3. **Pattern arithmetic** (each recomputed from its own gauge/counts):
   moss dishcloth chain 36→44 (≈22 cm at stated gauge); beanie 60→72 sts
   (circumference 43→51 cm, fits stated 54–58 cm head with stretch) + taller;
   tote base/body/handle geometry made consistent (112 sts, handles sum
   16+24+32+24+16); V-stitch blanket chain 114→113 so the row ends correctly
   (36 Vs); bobble pillow 53 sts with bobble rows landing exactly (8/9 bobbles);
   chevron foundation rebuilt (chain 130, 10 peaks, rows end symmetrically);
   C2C 55→50 diagonal blocks for 100 cm + missing continue-across instruction;
   puff beanie counts 27/34→26/32 exact; filet chain 44→43 (40 dc = 13 blocks)
   and thread size corrected 30×90→16×95 cm per its own gauge; scarf fringe
   30→72 strands (12 groups per end).
4. **Truth**: pages claimed "supported by the ads" / privacy "shows ads served
   by Adsterra" while all slots are empty. Reworded honestly (conditional).
   CHECKED date updated to 11 Dec 2026 after re-verification.
5. US/UK terminology for all 44 stitches + converter table verified against
   Craft Yarn Council equivalents (sc=dc, hdc=htr, dc=tr, tr=dtr, dtr=trtr,
   post stitches, decreases) — correct, including alpine FPtr (US) / FPdtr (UK).
   Hook chart and yarn-weight (CYC 0–7) values verified. Copyright: patterns
   original to the site; illustrations generated + labelled; no copied text.

## Competitor gap closed
Competitors (CozyStitchPatterns, Filana, Crochets.app) lead with a
**whole-pattern paste converter**. Ours converted one stitch at a time. Added
whole-pattern US↔UK converter on /us-uk-terms/: single-pass (never
double-shifts), handles counts (3dc), decreases (dc2tog), post stitches,
full names, skip/miss, gauge/tension, yo/yoh; copy button; honest limits
stated. 11 exact JS tests incl. round-trip.

## Six-axis
- Interface: winner craft already in place (deep plum field, white canvas);
  kept. Animation: added prefers-reduced-motion.
- Working: fixes above; all internal links resolve (0 broken).
- Mobile: nav targets ≥44px, tables scroll horizontally, textarea 16px
  (no iOS zoom), overflow-x clip already present, inputs ≥16px.
- SEO: was 59/72 titles >60 chars, 55/72 descriptions outside 140–160.
  Now **72/72 titles ≤60 (unique), 72/72 descriptions 140–160**; schema
  (WebSite/Breadcrumb/FAQ/HowTo), canonicals, sitemap exact; IndexNow key
  present, submitted after deploy. All 581 images now carry width/height (CLS).
- Ads: settled slots untouched, still empty pending keys (owner chain).

## Tests
spotcheck, test_builder, test_generator, test_builder_js, test_generator_js
(all pre-existing, passing) + new test_review11dec.py (SEO/print/truth/
arithmetic regressions) + test_converter_js.js (11 exact conversions).

## Deferrals (owner chain, unchanged)
Adsterra registration + keys for this site; GA4 property; GSC/Bing sitemap
submission; Pinterest pin pack. Illustrations are 1920px+/250–465 KB each —
lazy-loaded with dimensions now; recompressing to ~1200px WebP is a safe
future optimisation. Left-handed instructions and video remain competitor
features not attempted.
