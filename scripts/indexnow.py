#!/usr/bin/env python3
"""Notify IndexNow (Bing, Yandex, Seznam, Naver, Yep…) of every URL in the live sitemap.

Run after a deploy: ``python3 scripts/indexnow.py [--dry-run]``. Google and Baidu do not use IndexNow:
they read ``sitemap.xml`` from their webmaster consoles (see docs/SEARCH-VISIBILITY.md).
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "site.json").read_text("utf-8"))
BASE = CONFIG["base_url"].rstrip("/")
KEY = CONFIG["indexnow_key"]

def fetch(url: str, tries: int = 10, wait: int = 30) -> str:
    """GET with retries: right after a deploy (or a domain/HTTPS switch) the site may not answer yet."""
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=30).read().decode()
        except Exception as exc:  # noqa: BLE001 - DNS, TLS, 404 while Pages propagates
            print(f"{url}: {exc} (try {i + 1}/{tries})")
            time.sleep(wait)
    sys.exit(f"{url} not reachable; deploy first")


sitemap = fetch(f"{BASE}/sitemap.xml")
urls = sorted(set(re.findall(r"<loc>([^<]+)</loc>", sitemap)))
print(len(urls), "URLs in sitemap")
if "--dry-run" in sys.argv:
    sys.exit(0)
live = fetch(f"{BASE}/{KEY}.txt").strip()
if live != KEY:
    sys.exit("IndexNow key file not live yet; deploy first")
body = json.dumps({"host": urlparse(BASE).netloc, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls[:10000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print("IndexNow HTTP", r.status)
except urllib.error.HTTPError as exc:  # 202 accepted is fine; report everything else
    print("IndexNow HTTP", exc.code, exc.read()[:200])
    sys.exit(0 if exc.code in (200, 202) else 1)
