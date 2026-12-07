#!/usr/bin/env python3
"""Crochet Library spot-checks — the accuracy core of the site.

1. US/UK terminology for the core stitches, against the Craft Yarn Council
   standard equivalents (the facts this whole site stands on).
2. The converter table (data_tools.TERMS) agrees with the dictionary data.
3. The hook-size chart against the standard published conversions.
4. Structural integrity: counts, unique slugs, cross-links resolve,
   every stitch has real steps.
Run: python3 tests/spotcheck.py  (exit 0 = all pass)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data_stitches import STITCHES
from data_stitches2 import STITCHES_2
from data_stitches3 import STITCHES_3
from data_patterns import PATTERNS
from data_tools import TERMS, HOOKS

ALL = STITCHES + STITCHES_2 + STITCHES_3
BY = {s["slug"]: s for s in ALL}
PB = {p["slug"]: p for p in PATTERNS}
fails = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" — " + detail) if (detail and not cond) else ""))
    if not cond:
        fails.append(label)


# --- 1. Terminology (CYC standard equivalents) ---
EXPECT = {
    "single-crochet": ("Single crochet", "sc", "Double crochet", "dc"),
    "double-crochet": ("Double crochet", "dc", "Treble crochet", "tr"),
    "half-double-crochet": ("Half double crochet", "hdc", "Half treble crochet", "htr"),
    "treble-crochet": ("Treble crochet", "tr", "Double treble crochet", "dtr"),
    "double-treble-crochet": ("Double treble crochet", "dtr", "Treble treble crochet", "trtr"),
    "slip-stitch": ("Slip stitch", "sl st", "Slip stitch", "ss"),
    "chain-stitch": ("Chain stitch", "ch", "Chain stitch", "ch"),
    "front-post-double-crochet": ("Front post double crochet", "FPdc", "Front post treble crochet", "FPtr"),
    "back-post-double-crochet": ("Back post double crochet", "BPdc", "Back post treble crochet", "BPtr"),
}
for slug, (us, ua, uk, ka) in EXPECT.items():
    s = BY.get(slug)
    check(f"term {slug}", bool(s) and (s["us"], s["abbr_us"], s["uk"], s["abbr_uk"]) == (us, ua, uk, ka),
          f"got {(s['us'], s['abbr_us'], s['uk'], s['abbr_uk']) if s else None}")

# --- 2. Converter table agrees with the dictionary (primary row per slug) ---
_seen_slugs = set()
for us, ua, uk, ka, slug, note in TERMS:
    if slug and slug in BY and slug not in _seen_slugs:
        _seen_slugs.add(slug)
        s = BY[slug]
        check(f"converter==dictionary {slug}",
              s["us"] == us and s["abbr_us"] == ua and s["uk"] == uk and s["abbr_uk"] == ka,
              f"TERMS {us}/{ua}/{uk}/{ka} vs dict {s['us']}/{s['abbr_us']}/{s['uk']}/{s['abbr_uk']}")

# --- 3. Hook chart (standard published conversions) ---
HOOK_EXPECT = {"5.00": ("H-8", "6"), "4.00": ("G-6", "8"), "6.00": ("J-10", "4"),
               "3.50": ("E-4", "9"), "2.25": ("B-1", "13"), "5.50": ("I-9", "5"),
               "8.00": ("L-11", "0"), "10.00": ("N/P-15", "000")}
HD = {mm: (u, k) for mm, u, k in HOOKS}
for mm, exp in HOOK_EXPECT.items():
    check(f"hook {mm}mm", HD.get(mm) == exp, f"got {HD.get(mm)}")
mms = [float(mm) for mm, _, _ in HOOKS]
check("hook chart strictly increasing mm", mms == sorted(mms) and len(set(mms)) == len(mms))

# --- 4. Structure ---
check("44 stitches", len(ALL) == 44, f"got {len(ALL)}")
check("17 patterns", len(PATTERNS) == 17, f"got {len(PATTERNS)}")
check("unique stitch slugs", len(BY) == len(ALL))
check("unique pattern slugs", len(PB) == len(PATTERNS))
for s in ALL:
    check(f"steps {s['slug']}", len(s["steps"]) >= 3 and sum(len(x) for x in s["steps"]) > 200)
    for pslug in s["used_in"]:
        check(f"used_in resolves {s['slug']}->{pslug}", pslug in PB)
for p in PATTERNS:
    check(f"pattern complete {p['slug']}",
          len(p["instructions"]) >= 5 and len(p["materials"]) >= 2 and bool(p["gauge"]) and bool(p["size"]))
    for sslug in p["stitches"]:
        check(f"pattern stitch resolves {p['slug']}->{sslug}", sslug in BY)

print()
print(f"{'ALL CHECKS PASSED' if not fails else 'FAILURES: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
