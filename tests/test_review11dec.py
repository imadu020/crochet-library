#!/usr/bin/env python3
"""11 Dec 2026 deep-review regressions: SEO lengths, print CSS, truth claims,
glossary correctness, pattern arithmetic, converter UI presence."""
import glob, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)

pages = [f for f in sorted(glob.glob("**/*.html", recursive=True)) if f != "404.html"]
check("72 indexable pages", len(pages) == 72)
for f in pages:
    s = open(f).read()
    t = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    d = html.unescape(re.search(r'name="description" content="(.*?)"', s, re.S).group(1))
    check(f"seo {f}", len(t) <= 60 and 140 <= len(d) <= 160)
titles = [re.search(r"<title>(.*?)</title>", open(f).read(), re.S).group(1) for f in pages]
check("titles unique", len(set(titles)) == len(titles))

css = open("assets/css/style.css").read()
check("print does not blank pages", "visibility:hidden" not in css and "@media print" in css)
check("nav touch target 44px", "min-height:44px" in css)
check("textarea 16px", ".fld textarea{font-size:16px" in css)
check("reduced motion", "prefers-reduced-motion" in css)

allhtml = "".join(open(f).read() for f in pages)
check("no false ads claim", "supported by the ads" not in allhtml and "shows ads served" not in allhtml)
check("print buttons on patterns+stitches", allhtml.count("data-print") == 44 + 17)
check("imgs carry dimensions", all('width="' in i for f in pages for i in re.findall(r"<img[^>]+>", open(f).read())))

terms = open("us-uk-terms/index.html").read()
check("whole-pattern converter UI", "data-pattern-in" in terms and "data-pattern-out" in terms)
abbr = open("abbreviations/index.html").read()
check("glossary dc correct", "UK dc does not exist" not in abbr)
check("glossary miss/gauge", "miss" in abbr and "tension" in abbr)

sys.path.insert(0, ROOT)
from data_patterns import PATTERNS
P = {p["slug"]: p for p in PATTERNS}
def has(slug, frag):
    return any(frag in x for x in P[slug]["instructions"]) or frag in P[slug]["size"]
check("moss chain 44", has("moss-stitch-dishcloth", "Chain 44"))
check("beanie 72 sts", has("ribbed-beanie", "(72.)"))
check("tote handles sum 112", has("market-tote-bag", "16 + 24 + 32 + 24 + 16 = 112"))
check("v-stitch chain 113 / 36 Vs", has("v-stitch-baby-blanket", "Chain 113") and has("v-stitch-baby-blanket", "36 V-stitches"))
check("bobble 53 sts 8/9 bobbles", has("bobble-stitch-pillow", "(8 bobbles.)") and has("bobble-stitch-pillow", "(9 bobbles"))
check("chevron chain 130 10 peaks", has("chevron-baby-blanket", "chain 130") and has("chevron-baby-blanket", "10 peaks"))
check("c2c 50 blocks", has("c2c-blanket", "50 blocks"))
check("puff counts 26/32", has("puff-stitch-beanie", "(26 puffs.)") and has("puff-stitch-beanie", "(32 puffs"))
check("filet 40 dc chain 43", has("filet-crochet-table-runner", "Chain 43") and has("filet-crochet-table-runner", "40 double crochets"))

sm = open("sitemap.xml").read()
check("sitemap 72 urls", sm.count("<loc>") == 72)
print("\n" + ("ALL REVIEW CHECKS PASSED" if not fails else f"{len(fails)} FAILURES: {fails}"))
sys.exit(1 if fails else 0)
