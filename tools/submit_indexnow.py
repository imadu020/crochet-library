#!/usr/bin/env python3
"""Submit all Crochet Library sitemap URLs to IndexNow. Run ONLY after the
site is live and the key file is reachable at the site root."""
import re, urllib.request, json
BASE = "https://crochet-library.pages.dev"
KEY = "02194c792292ea9b2975feefd70de952"
import os
sm = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sitemap.xml")).read()
urls = re.findall(r"<loc>(.*?)</loc>", sm)
payload = {"host": "crochet-library.pages.dev", "key": KEY,
           "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow",
                             data=json.dumps(payload).encode(),
                             headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow:", r.status, f"({len(urls)} URLs)")
