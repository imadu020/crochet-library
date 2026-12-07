#!/usr/bin/env python3
"""Generate Crochet Library's og.png + favicon/icon PNGs (PIL).
Run once; outputs are committed. Colour #880E4F on pure white.
The icon is a yarn ball: plum circle, white strand arcs, two hook lines."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACCENT = (136, 14, 79)       # #880E4F
DARK = (94, 10, 52)          # #5E0A34
INK = (43, 18, 32)
WHITE = (255, 255, 255)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT = next((f for f in FONT_CANDIDATES if os.path.exists(f)), None)


def font(size):
    return ImageFont.truetype(FONT, size) if FONT else ImageFont.load_default()


def yarn_ball(d, cx, cy, r, strand=WHITE, width=None):
    """Draw a yarn ball: filled circle + curved strand lines clipped to it."""
    w = width or max(3, r // 9)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT)
    # strand arcs: three tilted ellipses + two arcs, drawn in strand colour
    for k, (dx, dy, tilt) in enumerate([(-0.25, -0.1, 0), (0.2, 0.25, 0), (0, 0.55, 0)]):
        bbox = [cx - r * 1.05 + dx * r, cy - r * 0.62 + dy * r, cx + r * 1.05 + dx * r, cy + r * 0.62 + dy * r]
        d.arc(bbox, start=15 + k * 12, end=165 + k * 12, fill=strand, width=w)
        d.arc(bbox, start=195 + k * 12, end=345 + k * 12, fill=strand, width=w)
    for k in range(2):
        bbox = [cx - r * 0.6 + k * r * 0.5, cy - r * 1.05, cx + r * 0.6 + k * r * 0.5, cy + r * 1.05]
        d.arc(bbox, start=75, end=105, fill=strand, width=w)
        d.arc(bbox, start=255, end=285, fill=strand, width=w)
    # loose strand curling away
    d.arc([cx + r * 0.55, cy + r * 0.45, cx + r * 1.5, cy + r * 1.35], start=90, end=300, fill=ACCENT, width=w)


def make_og():
    img = Image.new("RGB", (1200, 630), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1200, 26], fill=ACCENT)
    d.rectangle([0, 604, 1200, 630], fill=ACCENT)
    yarn_ball(d, 130, 130, 62)
    d.text((215, 105), "Crochet Library", font=font(72), fill=INK)
    d.text((218, 168), "Stitch dictionary & free patterns", font=font(36), fill=DARK)
    d.text((70, 268), "US single crochet = UK double crochet.", font=font(50), fill=INK)
    stats = [("44 stitches", "both terms, step by step"), ("17 patterns", "free & complete"), ("US ↔ UK", "instant converter")]
    x = 70
    for big, small in stats:
        d.rounded_rectangle([x, 380, x + 330, 520], radius=18, fill=ACCENT)
        d.text((x + 26, 408), big, font=font(46), fill=WHITE)
        d.text((x + 26, 472), small, font=font(27), fill=WHITE)
        x += 360
    d.text((70, 552), "Every stitch in both languages · no sign-up · patterns free forever",
           font=font(28), fill=(122, 84, 104))
    img.save(os.path.join(ROOT, "assets", "og.png"))
    print("og.png written")


def make_icon(size, path):
    img = Image.new("RGB", (size, size), WHITE)
    d = ImageDraw.Draw(img)
    yarn_ball(d, size // 2, size // 2, int(size * 0.38))
    img.save(os.path.join(ROOT, path))
    print(path, "written")


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets", "img"), exist_ok=True)
    make_og()
    make_icon(16, "favicon-16.png")
    make_icon(32, "favicon-32.png")
    make_icon(180, "apple-touch-icon.png")
    make_icon(192, "icon-192.png")
    make_icon(512, "icon-512.png")
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="13" fill="#ffffff"/>'
           '<circle cx="32" cy="32" r="24" fill="#880E4F"/>'
           '<path d="M12 26a26 14 0 0 0 40 0M12 38a26 14 0 0 1 40 0" stroke="#ffffff" stroke-width="3" fill="none"/>'
           '</svg>')
    with open(os.path.join(ROOT, "assets", "img", "favicon.svg"), "w") as fh:
        fh.write(svg)
    print("favicon.svg written")
