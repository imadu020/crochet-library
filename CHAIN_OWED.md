# Launch chain owed — Crochet Library (LIVE https://crochet-library.pages.dev; updated 11 Dec 2026)

All steps need the owner's signed-in Chrome / fleet accounts, per the
standard fleet chain. Nothing here blocks the build; the site is complete
and verified locally (spot-check 189/189, all key routes 200, 44/44
illustrations present).

1. ~~**GitHub repo**~~ DONE (imadu020/crochet-library, pushing from main). Was: `imadu020/crochet-library` — create in the cloud browser
   (the fleet PAT cannot create repos), then push this repo (branch `main`).
2. ~~**Cloudflare Pages**~~ DONE (crochet-library.pages.dev live). Was: project `crochet-library` (legacy import flow,
   production branch `main`, framework None, build command EMPTY, output `/`)
   → confirms the live URL https://crochet-library.pages.dev. If the name is
   taken and a suffixed URL is issued instead, update `BASE` in build.py,
   rebuild, and re-push before continuing.
3. **IndexNow** — ping all sitemap URLs once live (key
   `02194c792292ea9b2975feefd70de952`, key file already at repo root;
   `python3 tools/submit_indexnow.py`).
4. **GSC** — create property, verify (account token meta already in every
   head: `4cG-Xgdo_...`), submit sitemap.
5. **Bing** — add + verify (msvalidate meta already in every head), submit sitemap.
6. **GA4** — create a property in account "Imad's Websites" (417567704),
   then add the gtag block to `head()` in build.py (marked in code), rebuild, push.
7. **Adsterra** — register the site (adult OFF; NO popunder/social bar),
   paste invoke keys into `assets/js/ads.js` + the labelled footer Smartlink
   in build.py `foot()`, rebuild, push. Units owed (slot structure for all
   of these is already in the pages; every slot is an EMPTY placeholder
   until its key is pasted in): 728×90 (page-top), 300×250 + Native
   (page-bottom), 300×250 in-content ×3 (stitch-after-steps on stitch
   pages, pattern-after-instructions on pattern pages,
   builder-after-counter on the Pattern Builder), and the Smartlink key.
8. **WebMint hub card** — add Crochet Library to webmintpk.pages.dev (colour
   #880E4F) and bump the hub service worker version.
9. **Sibling directories** — sibling sites add Crochet Library to their fleet
   directories on their next rebuild (its own directory already lists the
   whole fleet, including Word Solver, Can Dogs Eat?, CookTimes, Party
   Questions Hub, Times Tables World and Nomes do Brasil).
10. **Pinterest** — crochet is a top-5 Pinterest category; a pin pack
    (one pin per stitch + per pattern, using the on-site illustrations)
    is the natural growth follow-up once the site is live.
