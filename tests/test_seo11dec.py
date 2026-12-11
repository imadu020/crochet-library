#!/usr/bin/env python3
"""SEO/query pass 11 Dec 2026 regressions: query-led titles, OG/schema, sitemap."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

pages = sorted(set(glob.glob("**/index.html", recursive=True) + ["index.html", "404.html"]))
check("73 pages", len(pages) == 73)
titles = {}
for p in pages:
    h = open(p).read()
    t = re.search(r"<title>(.*?)</title>", h).group(1)
    d = re.search(r'name="description" content="([^"]*)"', h).group(1)
    titles[p] = t
    if p != "404.html":
        check(f"title<=60 {p}", len(t) <= 60)
        check(f"desc 140-160 {p}", 140 <= len(d) <= 160)
        check(f"canonical {p}", 'rel="canonical"' in h)
    check(f"twitter:image {p}", 'twitter:image' in h)
    check(f"theme-color {p}", 'theme-color' in h)
    check(f"one h1 {p}", h.count("<h1") == 1)
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        json.loads(m)  # raises on invalid schema JSON
check("unique titles", len(set(titles.values())) == len(titles))
stitch = [p for p in pages if p.startswith("stitches/") and p != "stitches/index.html"]
check("44 stitch pages", len(stitch) == 44)
check("all stitch titles how-to", all(titles[p].startswith("How to crochet") for p in stitch))
check("C2C preserved", "(C2C)" in titles["stitches/corner-to-corner-c2c/index.html"])
for p in stitch:
    h = open(p).read()
    check(f"stitch og image {p}", "/assets/img/stitches/" in re.search(r'og:image" content="([^"]*)"', h).group(1))
    check(f"3-level breadcrumb {p}", '"position": 3' in h)
for p, frag in [("learn/index.html", "How to Crochet for Beginners"),
                ("patterns/index.html", "Free Crochet Patterns for Beginners"),
                ("pattern-builder/index.html", "Pattern Generator"),
                ("stitches/index.html", "How to Crochet Each Stitch")]:
    check(f"query title {p}", frag in titles[p])
for p in ["abbreviations/index.html", "yarn-weights/index.html", "learn/index.html"]:
    check(f"FAQ schema {p}", '"FAQPage"' in open(p).read())
check("ItemList stitches", '"ItemList"' in open("stitches/index.html").read())
check("ItemList patterns", '"ItemList"' in open("patterns/index.html").read())
check("blanket sizes chart", 'id="blanket-sizes"' in open("pattern-builder/index.html").read())
sm = open("sitemap.xml").read()
check("sitemap 72 loc + lastmod", sm.count("<loc>") == 72 and sm.count("<lastmod>") == 72)
check("robots sitemap", "Sitemap: https://crochet-library.pages.dev/sitemap.xml" in open("robots.txt").read())
# ad slots exactly as settled (empty, no keys invented)
for slot, n in [("page-top", 73), ("page-bottom", 73), ("stitch-after-steps", 44),
                ("pattern-after-instructions", 17), ("builder-after-counter", 1)]:
    check(f"ad slot {slot} x{n}", sum(open(p).read().count(f'data-slot="{slot}"') for p in pages) == n)
print("\n" + ("ALL SEO CHECKS PASSED" if not fails else f"{len(fails)} FAILURES"))
sys.exit(1 if fails else 0)
