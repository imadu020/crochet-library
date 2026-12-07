#!/usr/bin/env python3
"""Pattern Builder checks (added with the winner-pattern upgrade).

1. The builder page exists, carries the counter tool, the stitch data JSON
   and the honest "saved on this device only" labelling.
2. Data fidelity: the reminder shown for every stitch is pulled verbatim
   from that stitch's own dictionary steps — nothing invented.
3. Every stitch page links into the builder with its own slug; the
   homepage hero picker offers all 44 stitches and jumps to the builder.
4. Real-data counts only: 44 stitches / 17 patterns, and the sitemap
   includes the builder URL.
Run: python3 tests/test_builder.py  (exit 0 = all pass; run build.py first)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_stitches import STITCHES
from data_stitches2 import STITCHES_2
from data_stitches3 import STITCHES_3
from data_patterns import PATTERNS
from build import stitch_reminder, ALL_STITCHES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" — " + detail) if (detail and not cond) else ""))
    if not cond:
        fails.append(label)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


# --- 1. Builder page + tool markup ---
check("builder page built", os.path.exists(os.path.join(ROOT, "pattern-builder", "index.html")))
b = read("pattern-builder/index.html")
for needle, label in [
    ("data-builder", "builder tool root"),
    ("data-pb-plus", "big + button"), ("data-pb-minus", "big − button"),
    ("data-pb-count", "row count display"), ("data-pb-target", "target rows input"),
    ("data-pb-name", "project name input"), ("data-pb-stitch", "stitch select"),
    ("data-pb-reminder", "pattern reminder box"), ("data-pb-bar", "progress bar"),
    ("data-pb-save", "save project button"), ("data-pb-list", "my projects list"),
    ("My Projects", "my projects heading"),
    ("saved on this device only", "honest device-only label"),
    ("No sign-up", "no-signup stated"), ("Free", "free stated"),
    ("builder.js", "builder script loaded"),
    ('id="stitch-data"', "stitch data JSON embedded"),
]:
    check(f"builder page: {label}", needle in b)

# --- 2. Stitch data fidelity ---
m = re.search(r'<script type="application/json" id="stitch-data">(.*?)</script>', b, re.S)
data = json.loads(m.group(1)) if m else []
check("stitch data has 44 stitches", len(data) == 44, f"got {len(data)}")
BY = {s["slug"]: s for s in ALL_STITCHES}
check("stitch data slugs match dictionary", {d["slug"] for d in data} == set(BY))
for d in data:
    st = BY[d["slug"]]
    check(f"data terms {d['slug']}",
          (d["us"], d["uk"], d["abbr_us"], d["abbr_uk"]) == (st["us"], st["uk"], st["abbr_us"], st["abbr_uk"]))
    check(f"reminder is real data {d['slug']}",
          d["reminder"] == stitch_reminder(st) and len(d["reminder"]) >= 1
          and all(r in st["steps"] for r in d["reminder"])
          and all(not any(c in r for c in "<>&") for r in d["reminder"]))
    check(f"data good_for {d['slug']}", d["good_for"] == st["good_for"] and d["url"] == f"/stitches/{d['slug']}/")

# --- 3. Entry points ---
for s in ALL_STITCHES:
    html = read(f"stitches/{s['slug']}/index.html")
    check(f"stitch CTA {s['slug']}",
          f'href="/pattern-builder/?stitch={s["slug"]}"' in html and "Start a project with this stitch" in html)
home = read("index.html")
check("home hero picker present", "data-builder-picker" in home and "data-builder-start" in home)
check("home picker offers 44 stitches",
      home.count('<option value="') >= 44 and 'data-builder-stitch' in home)
check("home states device-only saving", "saved on this device only" in home)
check("home counts are the real ones", f"{len(ALL_STITCHES)} stitches" in home and f"{len(PATTERNS)} free original patterns" in home)
check("builder counts are the real ones", "44 stitches" in b and "17 free patterns" in b)

# --- 4. Sitemap / privacy / nav ---
sm = read("sitemap.xml")
check("sitemap includes builder", "https://crochet-library.pages.dev/pattern-builder/" in sm)
check("privacy explains local storage", "local storage" in read("privacy/index.html"))
check("nav links builder", 'href="/pattern-builder/"' in b)

print()
print(f"{'ALL BUILDER CHECKS PASSED' if not fails else 'FAILURES: ' + ', '.join(fails[:12])}")
sys.exit(1 if fails else 0)
