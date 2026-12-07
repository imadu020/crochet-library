#!/usr/bin/env python3
"""Pattern Generator + Gauge Calculator checks (Beyond Winners Wave A).

1. The builder page carries the generator and calculator tools, with the
   verbatim promise and the calculator's honest-assumptions line on-page.
2. Data fidelity: the steps embedded in the page's stitch-data JSON are
   exactly each stitch's own published steps — the generator may only
   ever quote these, so this is the pool its output is tested against
   in test_generator_js.js.
3. The homepage surfaces the generator ("Make a pattern from any stitch").
Run: python3 tests/test_generator.py  (exit 0 = all pass; run build.py first)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build import ALL_STITCHES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" — " + detail) if (detail and not cond) else ""))
    if not cond:
        fails.append(label)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


b = read("pattern-builder/index.html")
for needle, label in [
    ("data-generator", "generator tool root"),
    ("data-pg-stitch", "generator stitch select"),
    ("data-pg-stitch2", "generator second-stitch select"),
    ("data-pg-rows", "generator rows input"),
    ("data-pg-make", "generate button"),
    ("data-pg-out", "generator output"),
    ("verbatim from that stitch's own published step-by-step guide", "verbatim promise on page"),
    ("alternating bands", "alternating bands explained"),
    ("data-gauge", "calculator tool root"),
    ("data-gc-sts", "calc swatch stitches input"),
    ("data-gc-rows", "calc swatch rows input"),
    ("data-gc-width", "calc width input"),
    ("data-gc-length", "calc length input"),
    ("data-gc-ball", "calc ball length input"),
    ("data-gc-calc", "calc button"),
    ("data-gc-out", "calc output"),
    ("Assumptions, stated plainly", "calc assumptions heading"),
    ("It is an estimate, not a promise", "calc honest limitation line"),
    ("varies with your tension", "calc tension caveat"),
    ("data-pb-current", "counter current-row display"),
]:
    check(f"builder page: {label}", needle in b)

# --- steps JSON fidelity: the generator's only allowed source text ---
m = re.search(r'<script type="application/json" id="stitch-data">(.*?)</script>', b, re.S)
data = json.loads(m.group(1)) if m else []
check("stitch data has 44 stitches", len(data) == 44, f"got {len(data)}")
BY = {s["slug"]: s for s in ALL_STITCHES}
for d in data:
    st = BY[d["slug"]]
    check(f"steps verbatim {d['slug']}", d["steps"] == st["steps"] and len(d["steps"]) >= 3)
    check(f"reminder subset of steps {d['slug']}",
          all(r in st["steps"] for r in d["reminder"]))

# --- homepage surfaces the generator ---
home = read("index.html")
check("home surfaces generator heading", "Make a pattern from any stitch" in home)
check("home links generator anchor", 'href="/pattern-builder/#pattern-generator"' in home)
check("home links calculator anchor", 'href="/pattern-builder/#gauge-calculator"' in home)

print()
print(f"{'ALL GENERATOR CHECKS PASSED' if not fails else 'FAILURES: ' + ', '.join(fails[:12])}")
sys.exit(1 if fails else 0)
