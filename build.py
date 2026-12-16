#!/usr/bin/env python3
"""Crochet Library — stitch dictionary + free patterns, US & UK terms side by side.
Static build, fleet pattern. Colour #880E4F (hard plum) on pure white.
Launched 7 December 2026.

Terminology follows the Craft Yarn Council: US single crochet = UK double
crochet, US double crochet = UK treble, US half double = UK half treble,
US treble = UK double treble, US double treble = UK treble treble.
Every pattern is original to this site."""
import json, os
import re
from data_stitches import STITCHES, CATS
from data_stitches2 import STITCHES_2
from data_stitches3 import STITCHES_3
from data_patterns import PATTERNS, PATTERN_TYPES
from data_tools import TERMS, GLOSSARY, HOOKS, YARN_WEIGHTS, LEARN_PATH

ALL_STITCHES = STITCHES + STITCHES_2 + STITCHES_3
BY_SLUG = {s["slug"]: s for s in ALL_STITCHES}
PBY_SLUG = {p["slug"]: p for p in PATTERNS}
CAT_NAME = {k: n for k, n, _ in CATS}
CAT_BLURB = {k: b for k, _, b in CATS}

BASE = "https://crochet-library.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "11 December 2026"
INDEXNOW_KEY = "02194c792292ea9b2975feefd70de952"
BRAND = "Crochet Library"
N_STITCHES = len(ALL_STITCHES)
N_PATTERNS = len(PATTERNS)

NAV = [("Stitch Dictionary", "/stitches/"), ("Free Patterns", "/patterns/"),
       ("Pattern Builder", "/pattern-builder/"),
       ("Learn in Order", "/learn/"), ("US ↔ UK Terms", "/us-uk-terms/"),
       ("Hook Sizes", "/hook-sizes/")]


def img_exists(slug):
    return os.path.exists(os.path.join(ROOT, "assets", "img", "stitches", slug + ".jpg"))


def img_dims(slug):
    """(width, height) of a stitch JPEG from its SOF marker — stdlib only."""
    try:
        with open(os.path.join(ROOT, "assets", "img", "stitches", slug + ".jpg"), "rb") as f:
            data = f.read(65536)
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h = int.from_bytes(data[i + 5:i + 7], "big")
                w = int.from_bytes(data[i + 7:i + 9], "big")
                return w, h
            length = int.from_bytes(data[i + 2:i + 4], "big")
            i += 2 + length
    except OSError:
        pass
    # Fallback only (missing file): stitch illustrations are 1200px wide
    # since the 11 Dec perf resize; real files are read from SOF above.
    return 1200, 800


def fit_title(full, short):
    """SEO title <= 60 chars: prefer the branded form, fall back to short."""
    return full if len(full) <= 60 else short


def fit_desc(text, pad):
    """Meta description 140-160 chars: trim at a word boundary, pad if short."""
    text = " ".join(text.split())
    if len(text) > 160:
        text = text[:157].rsplit(" ", 1)[0].rstrip(",;:") + "."
    while len(text) < 140:
        text = text.rstrip(".") + " " + pad
        if len(text) > 160:
            text = text[:157].rsplit(" ", 1)[0].rstrip(",;:") + "."
            break
    return text


def head(title, desc, path, ld_extra="", noindex=False, og_image=None, og_alt=None):
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"Crochet Library","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    # GA property is created in the launch chain; the gtag block is added then (fleet pattern).
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Crochet Library">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{og_image or BASE + '/assets/og.png'}">
<meta property="og:image:alt" content="{og_alt or 'Crochet Library — stitch dictionary and free patterns with US and UK terms'}">
<meta name="theme-color" content="#880E4F">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_image or BASE + '/assets/og.png'}">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/assets/img/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><span class="logo-mark"><img src="/assets/img/logo.svg" alt="" width="38" height="38"></span>Crochet<span>Library</span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main tabindex="-1" id="main">
"""


SISTERS = [
    ("Mehndi Studio", "M", "#7F1D1D", "https://mehndi-studio-bh9.pages.dev", "A design library for mehndi — hundreds of illustrated designs, like our stitch library"),
    ("Times Tables World", "T", "#00B0FF", "https://times-tables-world.pages.dev", "Learn step by step, in five languages — the same patient teaching, for maths"),
    ("Party Questions Hub", "P", "#E91E63", "https://party-questions.pages.dev", "Clean family party games — for when the crochet circle turns into a party"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire', 'https://scholarship-deadline-wire.pages.dev', 'Verified scholarship deadlines, dated'),
   ('Test Arena', 'https://test-arena-1nz.pages.dev', 'Every type of test, every level — timed mocks'),
   ('Result Hub', 'https://result-hub.pages.dev', 'Board notifications, past papers & study PDFs'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire', 'https://gulf-settlement-wire.pages.dev', 'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('Family Rights Atlas', 'https://family-rights-atlas.pages.dev', 'Spouse & dependant rights abroad')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Word Solver', 'https://word-solver-94j.pages.dev', 'Unscrambler, anagram solver & Wordle helper'),
   ('Nomes do Brasil', 'https://nomes-brasil.pages.dev', 'Brazilian baby name meanings'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun, Food & Family',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire', 'https://anime-watch-order-wire.pages.dev', 'Anime watch orders & filler skips'),
   ('Mehndi Studio', 'https://mehndi-studio-bh9.pages.dev', 'Mehndi designs for every occasion'),
   ('Can Dogs Eat?', 'https://can-dogs-eat.pages.dev', 'Which foods are safe for dogs — instant verdicts'),
   ('CookTimes', 'https://cooking-times-alh.pages.dev', 'Cooking times & temperatures, answered instantly'),
   ('Party Questions Hub', 'https://party-questions.pages.dev', 'Clean family party question games'),
   ('Times Tables World', 'https://times-tables-world.pages.dev', 'Times tables in five languages'),
   ('Crochet Library', 'https://crochet-library.pages.dev', 'Stitch dictionary & free patterns, US & UK terms'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc2(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc2(n)}</strong> — {esc2(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc2(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


def foot():
    # Smartlink: when this site's Adsterra Smartlink key exists, add the labelled
    # "Sponsored" footer link here (fleet pattern — see assets/js/ads.js config).
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <div class="site-foot-in">
  <p><strong>Crochet Library</strong> — every stitch with its US and UK names side by side, step-by-step instructions, and free original patterns. Terminology checked against Craft Yarn Council standards {CHECKED}.</p>
  <p class="foot-note">Patterns are written in US terms; the UK equivalent of every stitch is shown on its dictionary page and in the <a href="/us-uk-terms/">US ↔ UK converter</a>.</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/app.js" defer></script>
<script src="/assets/js/builder.js" defer></script>
</body>
</html>
"""


def breadcrumb_ld(title, path):
    label = title.split(" — ")[0].split(" | ")[0]
    items = [{"@type": "ListItem", "position": 1, "name": "Crochet Library", "item": BASE + "/"}]
    for prefix, name in {"/stitches/": "Stitch Dictionary", "/patterns/": "Free Patterns"}.items():
        if path.startswith(prefix) and path != prefix:
            items.append({"@type": "ListItem", "position": 2, "name": name, "item": BASE + prefix})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": label, "item": BASE + path})
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


# 16 Dec 2026 ads audit: the 728x90 leader sits BELOW the hero, never
# above it (fleet pattern). head() no longer emits it; page() inserts
# it after the hero section, or at the top of the body on hero-less
# pages. The loader viewport-gates it on phones.
LEADER_SLOT = '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n'


def _leader_below_hero(body):
    i = body.find('class="hero')
    if i == -1:
        i = body.find("hero-band")
    if i == -1:
        return LEADER_SLOT + body
    start = body.rfind("<section", 0, i)
    if start == -1:
        return LEADER_SLOT + body
    depth = 0
    for m in re.finditer(r"</?section\b[^>]*>", body[start:]):
        depth += -1 if m.group(0).startswith("</") else 1
        if depth == 0:
            end = start + m.end()
            return body[:end] + "\n" + LEADER_SLOT + body[end:]
    return LEADER_SLOT + body


def page(title, desc, path, body, ld_extra="", og_image=None, og_alt=None):
    body = _leader_below_hero(body)
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path)
    return head(title, desc, path, ld_extra, og_image=og_image, og_alt=og_alt) + body + (directory() if path == "/" else "") + foot()


def faq_ld(faqs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def faq_html(faqs):
    return "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)


def itemlist_ld(name, items):
    data = {"@context": "https://schema.org", "@type": "ItemList", "name": name,
            "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u}
                                for i, (n, u) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def howto_ld(st):
    data = {"@context": "https://schema.org", "@type": "HowTo",
            "name": f'How to crochet the {st["us"].lower()}',
            "description": st["blurb"],
            "image": f'{BASE}/assets/img/stitches/{st["slug"]}.jpg' if img_exists(st["slug"]) else BASE + "/assets/og.png",
            "step": [{"@type": "HowToStep", "position": i + 1, "text": s}
                     for i, s in enumerate(st["steps"])]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


# Standard crochet chart symbols (inline SVG), drawn to the usual conventions:
# chain = open oval, slip stitch = filled dot, sc = plus, hdc = plain T,
# dc = T with one bar, tr = T with two bars, dtr = T with three bars.
def symbol_svg(key):
    if not key:
        return ""
    def t(bars):
        lines = "".join(f'<line x1="9" y1="{22 - i * 6}" x2="27" y2="{16 - i * 6}" stroke="#880E4F" stroke-width="2.4"/>' for i in range(bars))
        return (f'<line x1="18" y1="6" x2="18" y2="34" stroke="#880E4F" stroke-width="2.6"/>'
                f'<line x1="7" y1="8" x2="29" y2="8" stroke="#880E4F" stroke-width="2.6"/>{lines}')
    shapes = {
        "chain": '<ellipse cx="18" cy="20" rx="11" ry="6.5" fill="none" stroke="#880E4F" stroke-width="2.6"/>',
        "slst": '<circle cx="18" cy="20" r="5" fill="#880E4F"/>',
        "sc": '<line x1="18" y1="8" x2="18" y2="32" stroke="#880E4F" stroke-width="2.6"/><line x1="8" y1="20" x2="28" y2="20" stroke="#880E4F" stroke-width="2.6"/>',
        "hdc": t(0), "dc": t(1), "tr": t(2), "dtr": t(3),
    }
    if key not in shapes:
        return ""
    return (f'<span class="symbol-box" title="Standard crochet chart symbol">'
            f'<svg viewBox="0 0 36 40" width="36" height="40" aria-hidden="true">{shapes[key]}</svg>'
            f'<span class="symbol-cap">chart symbol</span></span>')


# ------------------------------------------------------------ pattern builder
def stitch_reminder(st):
    """The stitch's real row/round-repeat guidance, pulled verbatim from its
    own dictionary steps — never invented. Falls back to the final step
    (usually the repeat/edge note) when no step names a row or round."""
    picks = [s for s in st["steps"]
             if any(k in s.lower() for k in ("repeat", "row", "round"))]
    return picks[:3] if picks else st["steps"][-1:]


def stitch_data_json():
    data = [{"slug": s["slug"], "us": s["us"], "uk": s["uk"],
             "abbr_us": s["abbr_us"], "abbr_uk": s["abbr_uk"], "diff": s["diff"],
             "steps": s["steps"],
             "reminder": stitch_reminder(s), "good_for": s["good_for"],
             "url": f'/stitches/{s["slug"]}/'} for s in ALL_STITCHES]
    return json.dumps(data)


def stitch_options(selected=""):
    return "".join(
        f'<option value="{s["slug"]}"{" selected" if s["slug"] == selected else ""}>'
        f'{esc(s["us"])} (US) · {esc(s["uk"])} (UK)</option>' for s in ALL_STITCHES)


BUILDER_FAQS = [
    ("Is the Pattern Builder free?",
     "Yes — the row counter and project saving are completely free, with no sign-up and no account. No account, no email gate."),
    ("Where are my projects saved?",
     "On this device only, in your browser's local storage. They are not uploaded anywhere and there is no account to sign into — which also means they will not follow you to another phone or computer, and clearing your browser data deletes them."),
    ("Does the counter remember where I stopped?",
     "Yes. Every tap is saved on this device as you go, so you can close the page, come back tomorrow, and the counter — and every project under My Projects — is exactly where you left it."),
    ("How does the Pattern Generator work?",
     "Pick a stitch and a number of rows (and optionally a second stitch for alternating bands of 2 rows) and the generator assembles a complete written pattern. Every instruction line is quoted verbatim from that stitch's own published step-by-step guide in this library — the generator invents nothing. You can count the pattern row by row with the counter, save it as a project, or print the pattern card."),
    ("How much yarn do I need for a crochet blanket?",
     "It depends on the blanket size, yarn weight, stitch and your tension, so no single number is honest. Pick a finished size from the blanket sizes chart on this page, work a swatch, and put your own stitch and row counts into the gauge & yardage calculator — it scales them to your size and estimates the yarn. Buy a little more than the estimate, in the same dye lot."),
    ("How accurate is the gauge & yardage calculator?",
     "It is an estimate, and the page says so: it assumes each stitch uses about three times its own width in yarn, which is a common rule of thumb. Your tension, the stitch pattern and the yarn itself all change how much yarn a project actually uses, so buy a little more than the estimate."),
]


def builder_page():
    body = f"""
<section class="hero">
  <p class="kicker">Free · No sign-up · Saved on this device only</p>
  <h1>Pattern Builder — count rows, <span>finish the project</span></h1>
  <p class="lede">Pick any of the {N_STITCHES} stitches in the dictionary, tap the big counter as you finish
  each row, and watch your project grow toward its target. Your counter and your projects are saved
  on this device only, in your browser — close the page and come back, and everything is where you left it.
  Pair it with any of the {N_PATTERNS} free patterns, or start straight from a stitch below.</p>
</section>
<section class="tool builder" data-builder>
  <h2>Row counter</h2>
  <div class="filters">
    <label class="fld">Project name
      <input type="text" data-pb-name placeholder="e.g. Sunday blanket" autocomplete="off">
    </label>
    <label class="fld">Stitch
      <select data-pb-stitch>{stitch_options()}</select>
    </label>
    <label class="fld">Target rows (optional)
      <input type="number" data-pb-target min="0" step="1" inputmode="numeric" placeholder="e.g. 94">
    </label>
  </div>
  <div class="pb-reminder" data-pb-reminder></div>
  <div class="pb-counter">
    <button type="button" class="pb-btn" data-pb-minus aria-label="Subtract one row">−</button>
    <div class="pb-count-box"><span class="pb-count" data-pb-count>0</span><span class="pb-count-label">rows done</span></div>
    <button type="button" class="pb-btn" data-pb-plus aria-label="Add one row">+</button>
  </div>
  <div class="pb-progress"><div class="pb-bar" data-pb-bar></div></div>
  <p class="calc-out" data-pb-progress-text></p>
  <div class="pb-current" data-pb-current hidden></div>
  <p>
    <button type="button" class="btn" data-pb-save>Save project</button>
    <button type="button" class="btn ghost" data-pb-reset>Reset counter</button>
  </p>
  <p class="small" data-pb-status role="status"></p>
  <p class="small">Honest limitation: projects are saved on this device only (browser local storage) —
  they do not sync to other devices, and clearing your browser data deletes them. No account, nothing uploaded.</p>
</section>
<div class="ad-slot" data-slot="builder-after-counter"></div>
<section class="tool generator" id="pattern-generator" data-generator>
  <h2>Pattern Generator — make a pattern from any stitch</h2>
  <p>Pick a stitch and how many rows you want, and the generator assembles a complete written
  pattern for you: a foundation row, then row-by-row instructions. Every instruction line is quoted
  <strong>verbatim from that stitch's own published step-by-step guide</strong> in this library — the
  generator invents nothing. Add a second stitch and the pattern alternates between the two in
  bands of 2 rows. Then count it with the row counter above (it shows the current row's instruction
  as you go), save it as a project, or print the pattern card.</p>
  <div class="filters">
    <label class="fld">Stitch
      <select data-pg-stitch>{stitch_options("double-crochet")}</select>
    </label>
    <label class="fld">Second stitch for alternating bands (optional)
      <select data-pg-stitch2><option value="">None — one stitch throughout</option>{stitch_options()}</select>
    </label>
    <label class="fld">Rows
      <input type="number" data-pg-rows min="1" max="500" step="1" inputmode="numeric" value="20">
    </label>
  </div>
  <p><button type="button" class="btn" data-pg-make>Generate pattern</button></p>
  <p class="small" data-pg-status role="status"></p>
  <div data-pg-out></div>
</section>
<section class="tool gauge-calc" id="gauge-calculator" data-gauge>
  <h2>Gauge &amp; yardage calculator</h2>
  <p>Work a swatch, count it, and this calculator turns your own numbers into the size of the job:
  how many stitches per row, how many rows, and roughly how much yarn. Pure arithmetic on the
  numbers you type — nothing is looked up or guessed about your project.</p>
  <div class="filters">
    <label class="fld">Swatch: stitches per 10 cm
      <input type="number" data-gc-sts min="0" step="any" inputmode="decimal" placeholder="e.g. 20">
    </label>
    <label class="fld">Swatch: rows per 10 cm
      <input type="number" data-gc-rows min="0" step="any" inputmode="decimal" placeholder="e.g. 24">
    </label>
    <label class="fld">Finished width (cm)
      <input type="number" data-gc-width min="0" step="any" inputmode="decimal" placeholder="e.g. 50">
    </label>
    <label class="fld">Finished length (cm)
      <input type="number" data-gc-length min="0" step="any" inputmode="decimal" placeholder="e.g. 60">
    </label>
    <label class="fld">One ball of your yarn (metres of yarn per ball)
      <input type="number" data-gc-ball min="0" step="any" inputmode="decimal" placeholder="e.g. 200">
    </label>
  </div>
  <p><button type="button" class="btn" data-gc-calc>Calculate</button></p>
  <p class="calc-out" data-gc-out></p>
  <p class="small"><strong>Assumptions, stated plainly:</strong> stitches per row and total rows are
  your swatch counts scaled to your finished size, rounded to whole stitches and rows. The yarn
  estimate assumes each stitch uses about 3 times its own width in yarn — a common rule of thumb.
  <strong>It is an estimate, not a promise:</strong> it varies with your tension, the stitch pattern
  and the yarn itself, so buy a little more than the estimate and keep the dye lot the same.</p>
</section>
<section id="blanket-sizes">
  <h2>Crochet blanket sizes chart</h2>
  <p>Standard finished sizes most patterns quote. Sizes vary a little between sources, so treat
  these as targets, not rules — then put your chosen width and length into the
  <a href="#gauge-calculator">gauge &amp; yardage calculator</a> above with your own swatch counts
  to get stitches per row, total rows and a yarn estimate for <em>your</em> tension.</p>
  <table class="data"><thead><tr><th>Blanket</th><th>Inches</th><th>Centimetres</th></tr></thead>
  <tbody>
  <tr><th>Lovey / comforter</th><td>12 × 12 in</td><td>30 × 30 cm</td></tr>
  <tr><th>Baby / receiving</th><td>30 × 36 in</td><td>76 × 91 cm</td></tr>
  <tr><th>Crib</th><td>36 × 54 in</td><td>91 × 137 cm</td></tr>
  <tr><th>Lapghan / toddler</th><td>36 × 48 in</td><td>91 × 122 cm</td></tr>
  <tr><th>Throw</th><td>50 × 60 in</td><td>127 × 152 cm</td></tr>
  <tr><th>Twin</th><td>66 × 90 in</td><td>168 × 229 cm</td></tr>
  <tr><th>Full / double</th><td>80 × 90 in</td><td>203 × 229 cm</td></tr>
  <tr><th>Queen</th><td>90 × 100 in</td><td>229 × 254 cm</td></tr>
  <tr><th>King</th><td>108 × 100 in</td><td>274 × 254 cm</td></tr>
  </tbody></table>
  <p class="small">Making one? Start from a stitch in the <a href="/stitches/">dictionary</a> or a
  complete <a href="/patterns/">free blanket pattern</a>.</p>
</section>
<section>
  <h2>My Projects</h2>
  <p class="small">Saved on this device only. Tap “Resume counting” to pick a project up exactly where you left it.</p>
  <p data-pb-empty>No saved projects yet — set up the counter above and press “Save project”.</p>
  <div class="cards" data-pb-list></div>
</section>
<section class="band">
  <p class="eyebrow">Questions</p>
  <h2>Common questions</h2>
  {faq_html(BUILDER_FAQS)}
</section>
<script type="application/json" id="stitch-data">{stitch_data_json()}</script>"""
    return page("Crochet Pattern Generator & Row Counter | Crochet Library",
                "Free crochet pattern generator and row counter: make a pattern from any stitch, count rows, check gauge and yardage, and save projects on your device.",
                "/pattern-builder/", body, faq_ld(BUILDER_FAQS))


# ------------------------------------------------------------ stitch pages
def stitch_faqs(st):
    faqs = [
        (f'What is {st["us"].lower()} called in UK crochet terms?',
         f'In UK terms the same stitch is called {st["uk"].lower()} (abbreviated {st["abbr_uk"]}). '
         f'In US terms it is {st["us"].lower()} ({st["abbr_us"]}). The stitch itself is identical — only the name changes.'),
        (f'Is {st["us"].lower()} suitable for beginners?',
         {"Beginner": "Yes — this is one of the first stitches beginners learn, and this page teaches it step by step.",
          "Easy": "Yes, with a little practice — learn the basic stitches first (chain, single crochet, double crochet), then this one.",
          "Intermediate": "It is an intermediate stitch: learn the basic stitches first, then come back — the steps below assume you can already work them.",
          "Advanced": "This is an advanced stitch. Master the cluster family first; patience and a smooth yarn make it far easier."}[st["diff"]]),
        (f'What is {st["us"].lower()} used for?',
         st["good_for"]),
    ]
    return faqs


def stitch_page(st):
    slug = st["slug"]
    path = f"/stitches/{slug}/"
    steps_html = "".join(
        f'<div class="step"><strong>Step {i + 1}</strong>{esc(s)}</div>'
        for i, s in enumerate(st["steps"]))
    img_html = ""
    if img_exists(slug):
        cap = ("Step illustration generated for Crochet Library — an artist's impression to show the stitch's "
               "texture and working direction. For exact hand movements, follow the written steps"
               + (" and the chart symbol above." if st["symbol"] else "."))
        img_html = f"""<figure class="stitch-fig">
  <img src="/assets/img/stitches/{slug}.jpg" alt="Illustration of {esc(st['us'])} crochet stitch" width="{img_dims(slug)[0]}" height="{img_dims(slug)[1]}" loading="lazy">
  <figcaption>{cap}</figcaption>
</figure>"""
    used = ""
    if st["used_in"]:
        cards = "".join(pattern_card(PBY_SLUG[p]) for p in st["used_in"])
        used = f'<section><h2>Free patterns that use this stitch</h2><div class="cards">{cards}</div></section>'
    sibs = [s for s in ALL_STITCHES if s["cat"] == st["cat"] and s["slug"] != slug][:6]
    rel = "".join(stitch_card(s) for s in sibs)
    faqs = stitch_faqs(st)
    _base = st["us"].split(" (")[0]
    _low = st["us"].lower().replace("c2c", "C2C")
    title = next(t for t in (f'How to crochet {_low} — US & UK | Crochet Library',
                             f'How to crochet {_low} — US & UK terms',
                             f'How to crochet {_base.lower()} — US & UK terms',
                             f'How to crochet {_base.lower()} — US & UK',
                             f'{_base} — US & UK Terms') if len(t) <= 60)
    desc = fit_desc(f'How to crochet {st["us"].lower()} (US) = {st["uk"].lower()} (UK), abbreviation {st["abbr_us"]}/{st["abbr_uk"]}: '
                    f'step-by-step instructions, yarn & hook notes, and free patterns that use it.',
                    "Free, with both term systems shown.")
    body = f"""
<section class="hero">
  <p class="kicker">{esc(CAT_NAME[st['cat']])} · {esc(st['diff'])} · checked {CHECKED}</p>
  <h1>{esc(st['us'])}</h1>
  <p class="lede">{esc(st['blurb'])}</p>
  <div class="answer-grid">
    <div class="answer-cell"><span class="answer-label">US term</span><span class="answer-big">{esc(st['us'])}</span><span class="answer-sub">abbreviation: {esc(st['abbr_us'])}</span></div>
    <div class="answer-cell"><span class="answer-label">UK term</span><span class="answer-big">{esc(st['uk'])}</span><span class="answer-sub">abbreviation: {esc(st['abbr_uk'])}</span></div>
    <div class="answer-cell"><span class="answer-label">Difficulty</span><span class="answer-big">{esc(st['diff'])}</span><span class="answer-sub">{esc(CAT_NAME[st['cat']])} {symbol_svg(st['symbol'])}</span></div>
  </div>
  <p class="small">New to the US/UK split? A US single crochet is a UK double crochet — <a href="/us-uk-terms/">the full converter explains it</a>.</p>
  <p><a class="btn" href="/pattern-builder/?stitch={slug}">Start a project with this stitch</a>
  <button type="button" class="btn ghost" data-print>Print this stitch guide</button>
  <span class="small">Free row counter — no sign-up, projects saved on this device only.</span></p>
</section>
{img_html}
<section>
  <h2>How to crochet {esc(st['us'].lower())} step by step (US terms)</h2>
  <div class="steps">{steps_html}</div>
</section>
<div class="ad-slot" data-slot="stitch-after-steps"></div>
<section class="safe-box">
  <h2>Yarn &amp; hook notes</h2>
  <p>{esc(st['yarn'])}</p>
  <p class="small"><strong>Good for:</strong> {esc(st['good_for'])}</p>
</section>
{used}
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>
<section>
  <h2>More {esc(CAT_NAME[st['cat']].lower())}</h2>
  <div class="cards">{rel}</div>
</section>"""
    return page(title, desc, path, body, faq_ld(faqs) + howto_ld(st),
                og_image=f"{BASE}/assets/img/stitches/{slug}.jpg" if img_exists(slug) else None,
                og_alt=f"Illustration of {st['us']} crochet stitch")


def stitch_card(st):
    media = ""
    if img_exists(st["slug"]):
        media = (f'<span class="card-media"><img src="/assets/img/stitches/{st["slug"]}.jpg" '
                 f'alt="Illustration of {esc(st["us"])} crochet" width="{img_dims(st["slug"])[0]}" height="{img_dims(st["slug"])[1]}" loading="lazy"></span>')
    return (f'<a class="card item-card" href="/stitches/{st["slug"]}/" '
            f'data-search="{esc((st["us"] + " " + st["uk"] + " " + st["abbr_us"] + " " + st["abbr_uk"]).lower())}" '
            f'data-diff="{esc(st["diff"])}" data-cat="{esc(st["cat"])}">'
            f'{media}'
            f'<span class="card-title">{esc(st["us"])}</span>'
            f'<span class="card-time">UK: {esc(st["uk"])} · {esc(st["abbr_us"])}</span>'
            f'<span class="card-ex">{esc(st["blurb"])}</span>'
            f'<span class="card-go">{esc(st["diff"])} — learn it step by step →</span></a>')


def stitches_index():
    cat_blocks = ""
    for k, n, b in CATS:
        cards = "".join(stitch_card(s) for s in ALL_STITCHES if s["cat"] == k)
        cat_blocks += f'<section><h2>{esc(n)}</h2><p>{esc(b)}</p><div class="cards">{cards}</div></section>'
    body = f"""
<section class="hero">
  <p class="kicker">The Dictionary</p>
  <h1>Crochet stitch dictionary — <span>every stitch, both languages</span></h1>
  <p class="lede">{N_STITCHES} stitches, each with its US term and its UK term side by side, step-by-step
  instructions, an illustration, yarn and hook notes, and the free patterns that use it. The US/UK split —
  where a US single crochet is a UK double crochet — is shown on every single page, because it is the
  number one reason crochet projects come out the wrong size.</p>
  <label class="fld fld-big finder">Find a stitch
    <input type="text" data-finder placeholder="e.g. waffle, bobble, sc, treble…" autocomplete="off">
  </label>
  <div class="filters">
    <label class="fld">Difficulty <select data-filter-diff><option value="">All levels</option><option>Beginner</option><option>Easy</option><option>Intermediate</option><option>Advanced</option></select></label>
    <label class="fld">Family <select data-filter-cat><option value="">All families</option>{''.join(f'<option value="{k}">{esc(n)}</option>' for k, n, _ in CATS)}</select></label>
  </div>
  <p class="dict-status" data-finder-status role="status"></p>
</section>
{cat_blocks}"""
    return page("Crochet Stitch Dictionary — How to Crochet Each Stitch",
                f"{N_STITCHES} crochet stitches with US and UK terms side by side, step-by-step instructions, illustrations and free patterns — from chain stitch to the bullion stitch.",
                "/stitches/", body,
                itemlist_ld("Crochet stitch dictionary", [(x["us"], f'/stitches/{x["slug"]}/') for x in ALL_STITCHES]))


# ------------------------------------------------------------ pattern pages
def pattern_page(p):
    slug = p["slug"]
    path = f"/patterns/{slug}/"
    palette = "".join(
        f'<span class="swatch" style="background:{c}" title="Suggested yarn colour {c}"></span>' for c in p["colours"])
    mats = "".join(f"<li>{esc(m)}</li>" for m in p["materials"])
    ins = "".join(f'<div class="step">{esc(s)}</div>' for s in p["instructions"])
    st_cards = "".join(stitch_card(BY_SLUG[s]) for s in p["stitches"])
    sibs = [q for q in PATTERNS if q["ptype"] == p["ptype"] and q["slug"] != slug][:4]
    rel = "".join(pattern_card(q) for q in sibs)
    faqs = [
        (f'Is the {p["name"]} pattern really free?',
         "Yes — every pattern in Crochet Library is free, complete, and printable from this page. No sign-up, no email gate, no missing second half."),
        (f'What skill level is the {p["name"]}?',
         f'It is rated {p["level"]}. Every stitch it uses is linked below to its step-by-step dictionary page, so you can learn as you go.'),
        (f'Can I sell items I make from this pattern?',
         "Yes — you may sell finished items you make by hand from Crochet Library patterns. Please do not redistribute the pattern text itself; link to this page instead."),
    ]
    title = fit_title(f'{p["name"]} — Free Crochet Pattern | Crochet Library',
                      f'{p["name"]} | Free Crochet Pattern')
    if len(title) > 60:
        title = f'{p["name"]} — Free Pattern'
    desc = fit_desc(f'Free pattern: {p["name"]} ({p["level"]}). Materials, gauge, finished size and '
                    f'row-by-row instructions in US terms, with UK stitch names linked on every stitch.',
                    "Complete and printable.")
    body = f"""
<section class="hero">
  <p class="kicker">Free pattern · {esc(p['ptype'])} · {esc(p['level'])}</p>
  <h1>{esc(p['name'])}</h1>
  <p class="lede">{esc(p['intro'])}</p>
  <div class="answer-grid">
    <div class="answer-cell"><span class="answer-label">Finished size</span><span class="answer-big-sm">{esc(p['size'])}</span><span class="answer-sub">adjust per the instructions</span></div>
    <div class="answer-cell"><span class="answer-label">Hook</span><span class="answer-big-sm">{esc(p['hook'])}</span><span class="answer-sub">or size needed for gauge</span></div>
    <div class="answer-cell"><span class="answer-label">Gauge</span><span class="answer-big-sm">{esc(p['gauge'])}</span><span class="answer-sub">check before you start</span></div>
  </div>
  <p><strong>Suggested yarn colours:</strong> <span class="palette">{palette}</span></p>
  <p><button type="button" class="btn" data-print>Print this pattern</button>
  <span class="small">Prints the pattern itself — materials, instructions and finishing — without the menus.</span></p>
</section>
<section>
  <h2>Materials</h2>
  <ul class="notes">{mats}</ul>
  <p class="small">All instructions are in US terms. Every stitch below links to its dictionary page, where the UK name is shown — a US single crochet is a UK double crochet.</p>
</section>
<section>
  <h2>Stitches used</h2>
  <div class="cards">{st_cards}</div>
</section>
<section>
  <h2>How to crochet it — row-by-row instructions</h2>
  <div class="steps steps-1col">{ins}</div>
</section>
<div class="ad-slot" data-slot="pattern-after-instructions"></div>
<section class="safe-box">
  <h2>Finishing</h2>
  <p>{esc(p['finishing'])}</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>
<section>
  <h2>More {esc(p['ptype'].lower())} patterns</h2>
  <div class="cards">{rel}</div>
</section>"""
    _og = next((f"{BASE}/assets/img/stitches/{x}.jpg" for x in p["stitches"] if img_exists(x)), None)
    return page(title, desc, path, body, faq_ld(faqs) + howto_ld_pattern(p), og_image=_og,
                og_alt=f"{p['name']} — free crochet pattern")


def howto_ld_pattern(p):
    data = {"@context": "https://schema.org", "@type": "HowTo",
            "name": f'How to crochet: {p["name"]}',
            "description": p["intro"],
            "image": next((f'{BASE}/assets/img/stitches/{x}.jpg' for x in p["stitches"] if img_exists(x)), BASE + "/assets/og.png"),
            "step": [{"@type": "HowToStep", "position": i + 1, "text": s}
                     for i, s in enumerate(p["instructions"])]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def pattern_card(p):
    media = ""
    for s in p["stitches"]:
        if img_exists(s):
            media = (f'<span class="card-media"><img src="/assets/img/stitches/{s}.jpg" '
                     f'alt="Illustration of the {esc(BY_SLUG[s]["us"])} stitch used in this pattern" width="{img_dims(s)[0]}" height="{img_dims(s)[1]}" loading="lazy"></span>')
            break
    return (f'<a class="card item-card" href="/patterns/{p["slug"]}/" '
            f'data-search="{esc((p["name"] + " " + p["ptype"] + " " + p["level"]).lower())}" '
            f'data-diff="{esc(p["level"])}" data-cat="{esc(p["ptype"])}">'
            f'{media}'
            f'<span class="card-title">{esc(p["name"])}</span>'
            f'<span class="card-time">{esc(p["ptype"])} · {esc(p["level"])} · {esc(p["hook"])}</span>'
            f'<span class="card-ex">{esc(p["intro"])}</span>'
            f'<span class="card-go">Free pattern →</span></a>')


def patterns_index():
    cards = "".join(pattern_card(p) for p in PATTERNS)
    body = f"""
<section class="hero">
  <p class="kicker">Free Patterns</p>
  <h1>Free crochet patterns, <span>actually free</span></h1>
  <p class="lede">{N_PATTERNS} original patterns written for this site — complete on the page, with materials,
  gauge, finished size and row-by-row instructions. No sign-up, no email gate, no "part 2 in the paid version".
  Every stitch links to its dictionary page with US and UK names.</p>
  <label class="fld fld-big finder">Find a pattern
    <input type="text" data-finder placeholder="e.g. blanket, beanie, baby, tote…" autocomplete="off">
  </label>
  <div class="filters">
    <label class="fld">Level <select data-filter-diff><option value="">All levels</option><option>Beginner</option><option>Easy</option><option>Intermediate</option></select></label>
    <label class="fld">Project type <select data-filter-cat><option value="">All types</option>{''.join(f'<option>{t}</option>' for t in PATTERN_TYPES)}</select></label>
  </div>
  <p class="dict-status" data-finder-status role="status"></p>
</section>
<section><div class="cards" data-finder-grid>{cards}</div></section>"""
    return page("Free Crochet Patterns for Beginners & Beyond",
                f"{N_PATTERNS} free, complete, original crochet patterns for beginners and beyond: blankets, baby makes, beanies, totes and coasters, with gauge and sizes.",
                "/patterns/", body,
                itemlist_ld("Free crochet patterns", [(x["name"], f'/patterns/{x["slug"]}/') for x in PATTERNS]))


# ------------------------------------------------------------ tools pages
def terms_page():
    rows = ""
    for us, ua, uk, ka, slug, note in TERMS:
        link = f' <a href="/stitches/{slug}/">stitch guide →</a>' if slug else ""
        rows += (f"<tr><th>{esc(us)}<br><span class='small'>abbr: {esc(ua)}</span></th>"
                 f"<td><strong>{esc(uk)}</strong><br><span class='small'>abbr: {esc(ka)}</span></td>"
                 f"<td>{esc(note)}{link}</td></tr>")
    terms_json = json.dumps([{"us": t[0], "ua": t[1], "uk": t[2], "ka": t[3], "slug": t[4]} for t in TERMS])
    faqs = [
        ("Why do US and UK crochet terms differ?",
         "The names grew up separately in the 19th century. British terms name a stitch by how many loops the finished stitch resembles; American terms were re-standardised later and count differently. The stitches themselves are identical — only the labels moved by one step, which is why every conversion is a shift of exactly one stitch height."),
        ("How do I know if my pattern is US or UK?",
         "Look for 'single crochet'. If the pattern uses single crochet (sc), it is US terms — UK patterns never use that name; their shortest everyday stitch is 'double crochet'. Also check spelling of 'fibre/fiber' and whether hook sizes are given in mm only (often UK) or letters (usually US)."),
        ("Can I convert a whole pattern between US and UK terms?",
         "Yes — paste it into the whole-pattern converter above. Abbreviations, counts like 3dc, decreases like dc2tog, post stitches and words like skip/miss and gauge/tension are all rewritten in one pass, in your browser. Pick the direction that matches your pattern's source, then check the result against its stitch counts."),
        ("What is a UK treble in US terms?",
         "A UK treble crochet is a US double crochet — yarn over once, work through two loops twice. The converter above covers every standard stitch."),
    ]
    body = f"""
<section class="hero">
  <p class="kicker">The #1 crochet confusion, fixed</p>
  <h1>US ↔ UK crochet <span>terms converter</span></h1>
  <p class="lede">A US single crochet <strong>is</strong> a UK double crochet. A US double crochet is a UK treble.
  Same stitches, names shifted by one — and the reason a blanket worked from the wrong country's pattern
  comes out half the expected size. Convert any stitch instantly below, or read the full chart.</p>
</section>
<section class="tool" id="converter">
  <h2>Instant converter</h2>
  <div class="filters">
    <label class="fld">I have a <select data-conv-dir><option value="us">US term</option><option value="uk">UK term</option></select></label>
    <label class="fld">Stitch <select data-conv-term></select></label>
  </div>
  <p class="calc-out" data-conv-out>—</p>
  <p class="small">The rule behind the whole chart: UK names sit one step taller than US names for the same stitch.</p>
</section>
<section class="tool" id="pattern-converter">
  <h2>Convert a whole pattern</h2>
  <p>Paste a line, a round or a whole pattern and every stitch term is rewritten in the other
  system — abbreviations (<strong>3dc</strong>, <strong>dc2tog</strong>, <strong>FPdc</strong>), full names,
  and the everyday words that differ (<strong>skip/miss</strong>, <strong>gauge/tension</strong>, <strong>yo/yoh</strong>).
  Each term is converted exactly once, so nothing shifts twice. It all runs in your browser;
  nothing you paste is sent anywhere.</p>
  <div class="filters">
    <label class="fld">My pattern is written in
      <select data-pattern-dir><option value="us-uk">US terms → convert to UK</option><option value="uk-us">UK terms → convert to US</option></select>
    </label>
  </div>
  <label class="fld">Paste your pattern
    <textarea data-pattern-in rows="6" placeholder="e.g. Row 1: ch 3, dc in next 4 sts, sc in next st, skip 2, 3dc in next st…"></textarea>
  </label>
  <label class="fld">Converted pattern
    <textarea data-pattern-out rows="6" readonly placeholder="Your converted pattern appears here as you type."></textarea>
  </label>
  <p><button type="button" class="btn" data-pattern-copy>Copy converted pattern</button></p>
  <p class="small" data-pattern-status role="status"></p>
  <p class="small"><strong>Honest limits:</strong> the converter cannot tell which system your pattern
  uses — pick the direction that matches its source — and it does not convert Tunisian terms or
  named special stitches (bobble, puff, shell keep their names in both systems). Always check the
  result against the pattern's stitch counts.</p>
</section>
<section>
  <h2>The full conversion chart</h2>
  <table class="data"><thead><tr><th>US term</th><th>UK term</th><th>Notes</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p class="small">Equivalents follow the Craft Yarn Council standards, checked {CHECKED}. Every stitch page in the <a href="/stitches/">dictionary</a> shows both names.</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>
<script type="application/json" id="terms-data">{terms_json}</script>"""
    return page("US to UK Crochet Terms Converter & Chart | Crochet Library",
                "Convert crochet terms instantly: US single crochet = UK double crochet, US double crochet = UK treble. Whole-pattern converter plus the full chart.",
                "/us-uk-terms/", body, faq_ld(faqs))


def abbreviations_page():
    rows = "".join(f"<tr><th>{esc(a)}</th><td>{esc(u)}</td><td>{esc(k)}</td></tr>" for a, u, k in GLOSSARY)
    faqs = [
        ("What does dc mean in crochet?",
         "It depends on the country. In US terms dc is double crochet (yarn over once, pull through two loops twice). In UK terms dc is double crochet too — but the UK stitch of that name is the short stitch Americans call single crochet. If the pattern also uses sc, it is US terms; if it uses htr, it is UK terms."),
        ("What does sc mean in crochet?",
         "sc is US single crochet, the shortest everyday stitch: insert hook, pull up a loop, yarn over, pull through both loops. UK patterns call the same stitch double crochet (dc) and never use the name single crochet — so sc in a pattern tells you it is written in US terms."),
        ("What does ch, st and tog mean in a crochet pattern?",
         "ch means chain, st (or sts) means stitch (or stitches), and tog means together — so dc2tog in US terms means work two double crochets together into one stitch, a decrease. The table above decodes the rest."),
    ]
    body = f"""
<section class="hero">
  <p class="kicker">Reference</p>
  <h1>Crochet <span>abbreviations</span> glossary</h1>
  <p class="lede">Every abbreviation used in this library — and the ones that change meaning across the
  Atlantic, flagged in the UK column. Filter the table as you type.</p>
  <label class="fld fld-big finder">Filter abbreviations
    <input type="text" data-glossary-filter placeholder="e.g. dc, tog, BLO…" autocomplete="off">
  </label>
</section>
<section>
  <table class="data" data-glossary><thead><tr><th>Abbreviation</th><th>US meaning</th><th>UK meaning / note</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p class="small">The dangerous three: <strong>sc</strong>, <strong>dc</strong> and <strong>tr</strong> all shift by one stitch between systems — see the <a href="/us-uk-terms/">converter</a>.</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>"""
    return page("Crochet Abbreviations — US & UK Meanings | Crochet Library",
                "Every common crochet abbreviation with its US meaning and its UK meaning — including sc, dc and tr, which change meaning between US and UK patterns.",
                "/abbreviations/", body, faq_ld(faqs))


def hooks_page():
    rows = "".join(f"<tr><th>{mm} mm</th><td>{esc(us)}</td><td>{esc(uk)}</td></tr>" for mm, us, uk in HOOKS)
    faqs = [
        ("Which hook size is a US H-8 in mm?",
         "A US H-8 hook is 5.00 mm (old UK size 6). Millimetres are the only exact measurement — US letter sizes vary slightly between brands, so when a pattern gives mm, trust the mm."),
        ("Are UK hook sizes still used?",
         "Old UK (imperial) sizes survive in vintage patterns and second-hand hooks. Modern UK patterns give millimetres, like the rest of the world. This chart converts all three systems."),
        ("What size crochet hook should I use for worsted or DK yarn?",
         "Worsted (weight 4) usually takes a 5.0–5.5 mm hook (US H-8 to I-9); DK (weight 3) usually takes 4.0–4.5 mm (US G-6 to 7). The yarn label prints its recommended hook — start there, then swatch: for amigurumi go one or two sizes smaller so the fabric closes up, and for drapey lace go larger."),
        ("My hook has no size printed — how can I tell?",
         "Measure the shaft diameter with a ruler or a knitting needle gauge: the shaft (not the head) in millimetres IS the hook size."),
    ]
    body = f"""
<section class="hero">
  <p class="kicker">Reference</p>
  <h1>Crochet hook <span>size conversion</span> chart</h1>
  <p class="lede">Millimetres, US letter sizes and old UK numbers for every standard hook. Millimetres are
  exact; the letter and old-UK columns are the conventional equivalents printed by manufacturers.</p>
</section>
<section>
  <table class="data"><thead><tr><th>Metric</th><th>US size</th><th>Old UK size</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p class="small">Steel hooks for thread crochet use a different numbering (higher number = finer hook) and are not covered by this chart.</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>"""
    return page("Crochet Hook Size Chart — mm, US & UK | Crochet Library",
                "Convert crochet hook sizes: 5.00 mm = US H-8 = UK 6; 4.00 mm = US G-6; 6.00 mm = US J-10. The full standard chart in mm, US letters and old UK numbers.",
                "/hook-sizes/", body, faq_ld(faqs))


def yarn_page():
    faqs = [
        ("What is DK yarn in US terms?",
         "DK (double knitting) is yarn weight 3, called light or light worsted in the US system. It sits between sport (2) and worsted (4) and usually works on a 4.0–4.5 mm hook."),
        ("What is worsted weight yarn?",
         "Worsted is yarn weight 4, also called medium or aran. It is the most common crochet yarn — blankets, scarves, bags and beanies — and usually works on a 5.0–5.5 mm hook (US H-8 to I-9)."),
        ("Can I substitute a different yarn weight in a pattern?",
         "You can, but the finished size and yarn quantity will change. Match the weight number first, then crochet a gauge swatch and compare your stitches per 10 cm with the pattern's gauge before starting the real piece."),
    ]
    rows = "".join(
        f"<tr><th>{n} — {esc(name)}</th><td>{esc(aka)}</td><td>{esc(hooks)}</td><td>{esc(uses)}</td></tr>"
        for n, name, aka, hooks, uses in YARN_WEIGHTS)
    body = f"""
<section class="hero">
  <p class="kicker">Reference</p>
  <h1>Yarn weight <span>chart</span></h1>
  <p class="lede">The standard yarn weight system (0–7) used on modern labels, with the names you will meet
  in patterns — DK is weight 3, worsted is weight 4, chunky is weight 5 — and the hook sizes that suit each.</p>
</section>
<section>
  <table class="data"><thead><tr><th>Weight</th><th>Also called</th><th>Hook range</th><th>Typical uses</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p class="small">System: the Craft Yarn Council standard yarn weight system. When substituting yarn, match the weight number first, then check your gauge with a swatch.</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>"""
    return page("Yarn Weight Chart — DK, Worsted, Chunky | Crochet Library",
                "The yarn weight chart 0–7: lace, super fine, fine, light (DK), medium (worsted), bulky (chunky), super bulky and jumbo — hook ranges and uses.",
                "/yarn-weights/", body, faq_ld(faqs))


def learn_page():
    faqs = [
        ("How do I start crocheting as a complete beginner?",
         "One ball of smooth, light-coloured worsted or DK yarn and the hook on its label (usually 5 mm, US H-8). Learn the chain stitch first, then single crochet, half double and double crochet — the 12 steps on this page are in that order, and each step only uses the ones before it."),
        ("What is the easiest crochet stitch for beginners?",
         "Chain stitch is the foundation, and single crochet (UK double crochet) is the easiest working stitch. A first project of single or half double crochet rows — a dishcloth or scarf — teaches tension without shaping."),
        ("What yarn and hook should a beginner buy?",
         "Smooth, light-coloured worsted (weight 4) yarn so you can see your stitches, with a 5.0 mm (US H-8) hook. Avoid black, fluffy or splitty yarn for the first project."),
    ]
    items = ""
    for i, (slug, why) in enumerate(LEARN_PATH):
        st = BY_SLUG[slug]
        items += (f'<div class="step learn-step"><strong>Step {i + 1} — <a href="/stitches/{slug}/">{esc(st["us"])}</a></strong>'
                  f'<span class="small">UK: {esc(st["uk"])} · {esc(st["diff"])}</span><p>{esc(why)}</p></div>')
    body = f"""
<section class="hero">
  <p class="kicker">Start Here</p>
  <h1>How to crochet for beginners — <span>learn in order</span></h1>
  <p class="lede">Twelve steps, each one using only the steps before it. No random jumping between videos,
  no stitch that assumes three others. Finish step 8 and you can make the blanket; finish step 12 and the
  whole dictionary is yours.</p>
</section>
<section><div class="steps steps-1col">{items}</div></section>
<section class="safe-box">
  <h2>What you need to start</h2>
  <p>One ball of smooth, light-coloured worsted or DK yarn (not black, not fluffy — you need to see your
  stitches) and the hook size on its label, usually 5 mm (US H-8). That is the entire shopping list.
  Yarn weights are explained in the <a href="/yarn-weights/">yarn weight chart</a>.</p>
</section>
<section>
  <h2>Common questions</h2>
  {faq_html(faqs)}
</section>"""
    howto = {"@context": "https://schema.org", "@type": "HowTo",
             "name": "How to crochet for beginners — learn in order",
             "description": "Twelve steps in order, from chain stitch to texture stitches.",
             "step": [{"@type": "HowToStep", "position": i + 1,
                       "name": BY_SLUG[slug]["us"], "text": why,
                       "url": f"{BASE}/stitches/{slug}/"}
                      for i, (slug, why) in enumerate(LEARN_PATH)]}
    return page("How to Crochet for Beginners — 12-Step Path",
                "Learn how to crochet for beginners in the right order: chain, single crochet, half double, double, magic ring, granny square — 12 steps, no jumping around.",
                "/learn/", body,
                faq_ld(faqs) + '<script type="application/ld+json">' + json.dumps(howto) + '</script>')


# ------------------------------------------------------------ home / about / privacy / 404
HOME_FAQS = [
    ("What is the difference between US and UK crochet terms?",
     "Only the names. A US single crochet is worked exactly like a UK double crochet; a US double crochet is a UK treble. The names shift by one stitch height between the two systems. Every page in this library shows both names side by side, and the converter covers the whole chart."),
    ("Are the patterns really free?",
     "Yes. Every pattern is complete on its page — materials, gauge, sizes and row-by-row instructions — with no sign-up and no paid second half. No account, no email gate."),
    ("I am a complete beginner. Where do I start?",
     "With the Learn in Order path: chain stitch first, then single crochet, half double and double. One ball of light-coloured yarn and a 5 mm (US H-8) hook is all you need."),
    ("Can I sell what I make from these patterns?",
     "Yes, finished items you make by hand may be sold. Please link back to the pattern page rather than copying the pattern text."),
]

POPULAR_STITCHES = ["double-crochet", "granny-square", "magic-ring", "waffle-stitch", "bobble-stitch", "moss-stitch"]
POPULAR_PATTERNS = ["granny-square-blanket", "ribbed-beanie", "amigurumi-bunny", "moss-stitch-dishcloth"]


def home_page():
    pop_st = "".join(stitch_card(BY_SLUG[s]) for s in POPULAR_STITCHES)
    pop_pa = "".join(pattern_card(PBY_SLUG[s]) for s in POPULAR_PATTERNS)
    cat_cards = "".join(
        f'<a class="card" href="/stitches/"><span class="card-title">{esc(n)}</span>'
        f'<span class="card-ex">{esc(b)}</span><span class="card-go">{len([s for s in ALL_STITCHES if s["cat"] == k])} stitches →</span></a>'
        for k, n, b in CATS)
    panel_figs = "".join(
        f'<figure><a href="/stitches/{s}/"><img src="/assets/img/stitches/{s}.jpg" '
        f'alt="Illustration of {esc(BY_SLUG[s]["us"])} crochet" width="{img_dims(s)[0]}" height="{img_dims(s)[1]}" loading="lazy">'
        f'<figcaption><strong>{esc(BY_SLUG[s]["us"])}</strong>'
        f'<span>UK: {esc(BY_SLUG[s]["uk"])} · {esc(BY_SLUG[s]["diff"])}</span></figcaption></a></figure>'
        for s in POPULAR_STITCHES if img_exists(s))
    body = f"""
<section class="hero hero-deep">
  <p class="kicker">Free · No sign-up · US &amp; UK terms on every page</p>
  <h1>Make a pattern from <span>any stitch</span>.</h1>
  <p class="lede">A stitch dictionary of {N_STITCHES} stitches — each with its US term <em>and</em> its UK term,
  step-by-step instructions and an illustration — plus {N_PATTERNS} free original patterns. Built because
  "US single crochet = UK double crochet" has ruined more blankets than bad yarn ever will.</p>
  <p><a class="btn on-deep" href="/pattern-builder/#pattern-generator">Make a pattern →</a> <a class="btn ghost" href="/learn/">Start learning — step 1</a></p>
  <div class="proof">
    <div class="stat"><b>{N_STITCHES}</b><span>stitches, each one illustrated</span></div>
    <div class="stat"><b>{N_PATTERNS}</b><span>free original patterns, complete on the page</span></div>
    <div class="stat"><b>US · UK</b><span>both term systems, side by side on every page</span></div>
    <div class="stat"><b>12</b><span>steps in the learn-in-order beginner path</span></div>
  </div>
  <div class="hero-panel">
    <h2>The stitches, illustrated</h2>
    <div class="panel-grid">{panel_figs}</div>
    <div class="panel-foot">
      <a class="btn" href="/stitches/">Find a stitch →</a>
      <a class="btn ghost" href="/learn/">Learn in order — the beginner path</a>
      <a href="/us-uk-terms/">Convert a US ↔ UK term</a>
    </div>
  </div>
</section>
<section class="after-panel">
  <p class="eyebrow">01 · Make</p>
  <h2>Two ways to start a project.</h2>
  <div class="tool builder-teaser" data-builder-picker>
    <h3>Start a project — pick a stitch, start counting</h3>
    <p>The free <a href="/pattern-builder/">Pattern Builder</a> turns any stitch into a project: a big
    tap-friendly row counter, the stitch's own row-repeat reminder, an optional target with progress %,
    and projects you can resume any time.</p>
    <div class="filters">
      <label class="fld">Pick a stitch
        <select data-builder-stitch>{stitch_options("double-crochet")}</select>
      </label>
    </div>
    <p><button type="button" class="btn" data-builder-start>Start counting →</button></p>
    <p class="small">Free · No sign-up · Projects are saved on this device only — they do not sync between devices.</p>
  </div>
  <div class="tool builder-teaser">
    <h3>Generate the pattern itself</h3>
    <p>The <a href="/pattern-builder/#pattern-generator">Pattern Generator</a> turns any stitch in the
    library into a complete written pattern — foundation row plus row-by-row instructions quoted
    verbatim from the stitch's own guide, with an optional second stitch for alternating bands.
    Count it row by row, save it as a project, print the pattern card — and check your yarn with
    the <a href="/pattern-builder/#gauge-calculator">gauge &amp; yardage calculator</a> on the same page.</p>
    <p><a class="btn" href="/pattern-builder/#pattern-generator">Make a pattern →</a></p>
  </div>
</section>
<section class="band">
  <p class="eyebrow">02 · The Dictionary</p>
  <h2>Most-loved stitches.</h2>
  <div class="cards">{pop_st}</div>
</section>
<section>
  <p class="eyebrow">03 · Free Patterns</p>
  <h2>Start with a pattern.</h2>
  <div class="cards">{pop_pa}</div>
</section>
<section class="band">
  <p class="eyebrow">04 · Browse</p>
  <h2>Browse the dictionary.</h2>
  <div class="cards">{cat_cards}</div>
</section>
<section>
  <p class="eyebrow">05 · Reference</p>
  <h2>The reference shelf.</h2>
  <div class="cards">
    <a class="card" href="/us-uk-terms/"><span class="card-title">US ↔ UK Terms Converter</span><span class="card-ex">The full conversion chart plus an instant converter.</span><span class="card-go">Convert →</span></a>
    <a class="card" href="/hook-sizes/"><span class="card-title">Hook Size Chart</span><span class="card-ex">Millimetres, US letters and old UK numbers, converted.</span><span class="card-go">Convert →</span></a>
    <a class="card" href="/yarn-weights/"><span class="card-title">Yarn Weight Chart</span><span class="card-ex">DK, worsted, chunky — what the numbers 0–7 actually mean.</span><span class="card-go">Read →</span></a>
    <a class="card" href="/abbreviations/"><span class="card-title">Abbreviations Glossary</span><span class="card-ex">Every abbreviation, with the ones that change meaning across the Atlantic flagged.</span><span class="card-go">Look up →</span></a>
  </div>
</section>
<section class="band">
  <p class="eyebrow">06 · Honest Answers</p>
  <h2>Questions, answered honestly.</h2>
  {faq_html(HOME_FAQS)}
</section>
<section class="closing">
  <p class="eyebrow">Crochet Library</p>
  <h2>Both names, every stitch, every time.</h2>
  <p>Make a pattern from any stitch, count it row by row, and never lose a project to the US/UK
  name shift again — every page shows both terms, side by side.</p>
  <p><a class="btn on-deep" href="/stitches/">Browse the stitch dictionary</a></p>
  <p class="fine">Free forever · No sign-up · Every pattern is original to Crochet Library, and finished items you make from them may be sold.</p>
</section>"""
    return page("Crochet Library — Stitch Dictionary & Free Patterns",
                f"{N_STITCHES} crochet stitches with US and UK terms side by side, step-by-step instructions, plus {N_PATTERNS} free original patterns, a US↔UK converter and charts.",
                "/", body, faq_ld(HOME_FAQS))


def about_page():
    body = f"""
<section class="hero"><p class="kicker">Both names, every time</p><h1>About <span>Crochet Library</span></h1></section>
<section>
<p>Crochet Library exists because of a naming accident. In the 19th century, British and American publishers
standardised crochet terms differently, and the two systems have confused crocheters ever since: a US
<strong>single crochet</strong> is a UK <strong>double crochet</strong>; a US <strong>double crochet</strong> is a UK
<strong>treble</strong>. Work a pattern in the wrong system and every stitch comes out one step too tall.
This site puts both names on every page, always, so the confusion has nowhere to live.</p>
<h2>How the content is made</h2>
<ul class="notes">
<li><strong>Terminology</strong> — follows the Craft Yarn Council's published US/UK equivalents, checked {CHECKED}.</li>
<li><strong>Stitch instructions</strong> — written for this site and checked against standard stitch references; the written steps are the authority on every page.</li>
<li><strong>Illustrations</strong> — generated for this site and labelled as illustrations. They show a stitch's texture and working direction; the numbered written steps and (for the core stitches) the standard chart symbol show the exact hand movements.</li>
<li><strong>Patterns</strong> — all {N_PATTERNS} launch patterns are original to Crochet Library, with materials, gauge and finished sizes stated on the page. You may sell finished items you make from them.</li>
<li><strong>Charts</strong> — hook sizes use the standard published conversions (millimetres are exact; US letters and old UK numbers are the conventional equivalents). Yarn weights use the Craft Yarn Council 0–7 system.</li>
</ul>
<h2>The rule of the site</h2>
<p>Both names, every time. If a page on this site ever shows a stitch with only one country's term,
that is a bug — the whole point is that the pair travels together.</p>
<p class="small">Facts checked {CHECKED}.</p>
</section>"""
    return page("About Crochet Library — US & UK Terms, Honest Illustrations",
                "Why Crochet Library shows US and UK crochet terms on every page, how its stitch instructions, illustrations, patterns and charts are made and checked.",
                "/about/", body)


def privacy_page():
    body = """
<section class="hero"><p class="kicker">Plain and simple</p><h1>Privacy</h1></section>
<section>
<p>The tools on Crochet Library — the term converter, the dictionary filters and the glossary search — run
entirely in your browser. Nothing you type is sent to a server, logged, or shared. There is no account
and we ask for no personal details. Marked advertising slots are reserved on pages; if ads are shown in them,
the ad partner may use cookies to show and measure those ads.</p>
<p>The Pattern Builder's row counter and saved projects are stored in your browser's local storage,
on this device only. They are never uploaded or shared; clearing your browser data deletes them.</p>
</section>"""
    return page("Privacy — Crochet Library",
                "Crochet Library's tools run entirely in your browser: nothing you type or paste is sent anywhere, projects stay on your device, and there is no account.",
                "/privacy/", body)


def not_found():
    return head("Page not found — Crochet Library", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><p class="kicker">Page not found</p><h1>404 — <span>that stitch got dropped</span></h1>
<p class="lede">The page does not exist, but the stitch or pattern you want probably does:</p>
<p><a class="btn" href="/stitches/">Browse the stitch dictionary</a> <a class="btn ghost" href="/patterns/">Free patterns</a></p></section>""" + foot()


PAGES = {}
PAGES["index.html"] = home_page()
PAGES["stitches/index.html"] = stitches_index()
for _st in ALL_STITCHES:
    PAGES[f'stitches/{_st["slug"]}/index.html'] = stitch_page(_st)
PAGES["patterns/index.html"] = patterns_index()
for _p in PATTERNS:
    PAGES[f'patterns/{_p["slug"]}/index.html'] = pattern_page(_p)
PAGES["us-uk-terms/index.html"] = terms_page()
PAGES["abbreviations/index.html"] = abbreviations_page()
PAGES["hook-sizes/index.html"] = hooks_page()
PAGES["yarn-weights/index.html"] = yarn_page()
PAGES["learn/index.html"] = learn_page()
PAGES["pattern-builder/index.html"] = builder_page()
PAGES["about/index.html"] = about_page()
PAGES["privacy/index.html"] = privacy_page()
PAGES["404.html"] = not_found()


def build():
    import re
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    _REF = ["us-uk-terms/index.html", "abbreviations/index.html", "hook-sizes/index.html",
            "yarn-weights/index.html", "learn/index.html", "pattern-builder/index.html"]
    _CLUSTER = {
        "us-uk-terms/index.html": ["abbreviations/index.html", "stitches/index.html", "learn/index.html", "hook-sizes/index.html"],
        "abbreviations/index.html": ["us-uk-terms/index.html", "stitches/index.html", "learn/index.html", "yarn-weights/index.html"],
        "hook-sizes/index.html": ["yarn-weights/index.html", "learn/index.html", "pattern-builder/index.html", "us-uk-terms/index.html"],
        "yarn-weights/index.html": ["hook-sizes/index.html", "pattern-builder/index.html", "patterns/index.html", "learn/index.html"],
        "learn/index.html": ["stitches/index.html", "patterns/index.html", "hook-sizes/index.html", "yarn-weights/index.html"],
        "pattern-builder/index.html": ["stitches/index.html", "patterns/index.html", "yarn-weights/index.html", "us-uk-terms/index.html"],
        "stitches/index.html": ["learn/index.html", "us-uk-terms/index.html", "patterns/index.html", "abbreviations/index.html"],
        "patterns/index.html": ["learn/index.html", "pattern-builder/index.html", "stitches/index.html", "yarn-weights/index.html"],
        "about/index.html": ["stitches/index.html", "patterns/index.html", "learn/index.html", "us-uk-terms/index.html"],
        "privacy/index.html": ["about/index.html", "stitches/index.html", "patterns/index.html", "learn/index.html"],
    }
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html") and "Related pages" not in html:
            # stitch/pattern pages already link siblings + each other; give them the reference shelf
            _picks = _CLUSTER.get(rel, _REF[:4])
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" — ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc><lastmod>2026-12-11</lastmod></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY + "\n")
    manifest = {"name": "Crochet Library", "short_name": "CrochetLib", "start_url": "/",
                "display": "standalone", "background_color": "#ffffff", "theme_color": "#880E4F",
                "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    with open(os.path.join(ROOT, "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    imgs = sum(1 for s in ALL_STITCHES if img_exists(s["slug"]))
    print(f"Crochet Library built: {len(PAGES)} pages (incl. 404), {N_STITCHES} stitches ({imgs} illustrated), {N_PATTERNS} patterns")


if __name__ == "__main__":
    build()
