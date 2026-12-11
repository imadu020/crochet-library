#!/usr/bin/env python3
"""Crochet Library — reference data for the tools pages.
Terminology: Craft Yarn Council US/UK equivalents.
Hook chart: the standard published conversion (mm is the only exact
measurement; US letter sizes and old UK numbers are the conventional
equivalents printed by hook manufacturers)."""

# (us_name, us_abbr, uk_name, uk_abbr, stitch_slug_or_None, note)
TERMS = [
    ("Chain stitch", "ch", "Chain stitch", "ch", "chain-stitch", "Identical in both systems — the one stitch nobody argues about."),
    ("Slip stitch", "sl st", "Slip stitch", "ss", "slip-stitch", "Same stitch; only the abbreviation changes (ss in UK patterns)."),
    ("Single crochet", "sc", "Double crochet", "dc", "single-crochet", "The famous one: a US single crochet IS a UK double crochet. Same hands, different name."),
    ("Half double crochet", "hdc", "Half treble crochet", "htr", "half-double-crochet", "US 'half double' = UK 'half treble'."),
    ("Double crochet", "dc", "Treble crochet", "tr", "double-crochet", "US double crochet = UK treble. If your 'dc' fabric looks too tall, you are reading the wrong country's pattern."),
    ("Treble crochet", "tr", "Double treble crochet", "dtr", "treble-crochet", "US treble = UK double treble (two yarn overs)."),
    ("Double treble crochet", "dtr", "Treble treble crochet", "trtr", "double-treble-crochet", "US double treble = UK treble treble (three yarn overs)."),
    ("Front post double crochet", "FPdc", "Front post treble crochet", "FPtr", "front-post-double-crochet", "Post stitches follow the same renaming as their base stitch."),
    ("Back post double crochet", "BPdc", "Back post treble crochet", "BPtr", "back-post-double-crochet", "Post stitches follow the same renaming as their base stitch."),
    ("Single crochet 2 together (decrease)", "sc2tog", "Double crochet 2 together", "dc2tog", "single-crochet", "Decreases rename with their base stitch too."),
    ("Double crochet 2 together (decrease)", "dc2tog", "Treble crochet 2 together", "tr2tog", "double-crochet", "Also the building block of cluster stitches."),
    ("Magic ring (adjustable ring)", "mr", "Magic ring (adjustable ring)", "mr", "magic-ring", "Same name and technique in both systems."),
    ("Granny square", "—", "Granny square", "—", "granny-square", "Named identically worldwide."),
]

# (abbr, us_meaning, uk_meaning_or_note)
GLOSSARY = [
    ("beg", "beginning", "beginning"),
    ("BLO", "back loop only", "back loop only"),
    ("BPdc / BPtr", "back post double crochet", "back post treble crochet (same stitch)"),
    ("ch", "chain stitch", "chain stitch"),
    ("ch-sp", "chain space", "chain space"),
    ("cl", "cluster", "cluster"),
    ("cont", "continue", "continue"),
    ("dc", "double crochet (= UK treble)", "double crochet (= US single crochet) — the same abbreviation names two different stitches. Check the pattern's origin!"),
    ("dc2tog", "double crochet 2 together (decrease)", "treble crochet 2 together"),
    ("dec", "decrease", "decrease"),
    ("dtr", "double treble crochet", "treble treble crochet"),
    ("FLO", "front loop only", "front loop only"),
    ("FPdc / FPtr", "front post double crochet", "front post treble crochet (same stitch)"),
    ("hdc", "half double crochet", "half treble crochet (htr)"),
    ("inc", "increase (2 stitches in one place)", "increase"),
    ("lp(s)", "loop(s)", "loop(s)"),
    ("mr", "magic ring", "magic ring"),
    ("pc", "popcorn stitch", "popcorn stitch"),
    ("PM", "place marker", "place marker"),
    ("prev", "previous", "previous"),
    ("rem", "remaining", "remaining"),
    ("rep", "repeat", "repeat"),
    ("rnd(s)", "round(s)", "round(s)"),
    ("RS", "right side", "right side"),
    ("sc", "single crochet (= UK double crochet)", "not used in UK patterns — a UK pattern calls this stitch dc"),
    ("sc2tog", "single crochet 2 together (decrease)", "double crochet 2 together"),
    ("sk / miss", "skip (sk)", "miss — UK patterns say 'miss' where US patterns say 'skip'"),
    ("sl st / ss", "slip stitch", "slip stitch (abbreviated ss)"),
    ("sp(s)", "space(s)", "space(s)"),
    ("st(s)", "stitch(es)", "stitch(es)"),
    ("tog", "together", "together"),
    ("tr", "treble crochet (= UK double treble)", "treble crochet (= US double crochet) — same abbreviation, different stitch height"),
    ("WS", "wrong side", "wrong side"),
    ("yo / yoh", "yarn over (yo)", "yarn over hook (yoh) in many UK books; yo in modern ones"),
    ("gauge / tension", "gauge (stitches per 10 cm / 4 in)", "tension — the same measurement, a different word"),
]

# (mm, us_size, uk_old_size)
HOOKS = [
    ("2.00", "—", "14"),
    ("2.25", "B-1", "13"),
    ("2.50", "—", "12"),
    ("2.75", "C-2", "11"),
    ("3.00", "—", "11"),
    ("3.25", "D-3", "10"),
    ("3.50", "E-4", "9"),
    ("3.75", "F-5", "8"),
    ("4.00", "G-6", "8"),
    ("4.50", "7", "7"),
    ("5.00", "H-8", "6"),
    ("5.50", "I-9", "5"),
    ("6.00", "J-10", "4"),
    ("6.50", "K-10½", "3"),
    ("7.00", "—", "2"),
    ("8.00", "L-11", "0"),
    ("9.00", "M/N-13", "00"),
    ("10.00", "N/P-15", "000"),
]

# (number, name, also_called, hook_range_mm, typical_uses)
YARN_WEIGHTS = [
    ("0", "Lace", "Thread, fingering-weight lace", "1.6–2.25 mm (steel hooks for thread)", "Doilies, heirloom lace, filet crochet"),
    ("1", "Super Fine", "Fingering, sock, 4-ply, baby", "2.25–3.5 mm", "Socks, shawls, baby clothes, lace"),
    ("2", "Fine", "Sport, baby", "3.5–4.5 mm", "Baby garments, light tops, soft toys"),
    ("3", "Light", "DK, light worsted", "4.5–5.5 mm", "Garments, blankets, amigurumi — the all-rounder"),
    ("4", "Medium", "Worsted, aran, afghan", "5.5–6.5 mm", "Blankets, scarves, hats, bags, amigurumi (worked a size down)"),
    ("5", "Bulky", "Chunky, craft, rug", "6.5–9 mm", "Fast scarves, cowls, blankets, baskets"),
    ("6", "Super Bulky", "Super chunky, roving", "9–15 mm", "Statement blankets, cowls, rugs"),
    ("7", "Jumbo", "Jumbo, arm-knitting yarns", "15 mm and up", "Extreme blankets and arm crochet"),
]

# Beginner path: (stitch_slug, why_this_step)
LEARN_PATH = [
    ("chain-stitch", "Everything starts here. Chain for ten minutes until your loops come out even — tension is the only real beginner skill, and this is where it forms."),
    ("single-crochet", "The first real stitch. Work a square of single crochet rows; you will learn turning, counting and straight edges all at once."),
    ("half-double-crochet", "One extra yarn over. Notice how much faster the fabric grows — and find the third loop while you are here."),
    ("double-crochet", "The stitch of stitches: granny squares, blankets, garments. Master this and most patterns in the world open up."),
    ("slip-stitch", "Thirty seconds to learn, used forever: joins, seams and invisible travel across your work."),
    ("magic-ring", "Now work in the round with no hole in the middle — hats, coasters and amigurumi all start here."),
    ("granny-square", "Your first motif. Clusters, corners and colour changes in one small square — then make our Classic Granny Square Blanket."),
    ("treble-crochet", "Taller stitches for lace and shawls, and the key to reading filet charts."),
    ("moss-stitch", "Your first pattern stitch: two things you already know, woven into a fabric that never curls."),
    ("front-post-double-crochet", "Post stitches unlock ribbing, waffle and basketweave — the whole texture shelf of the dictionary."),
    ("shell-stitch", "The prettiest easy stitch: shells for baby blankets, edgings and shawls."),
    ("puff-stitch", "Your first cluster-family stitch — soft texture for hats and blankets, and the gateway to bobbles and sunbursts."),
]
