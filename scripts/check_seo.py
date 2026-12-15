#!/usr/bin/env python3
"""Check the built site (_site) for the SEO/GEO signals so they never regress (issue #13).

Every indexable HTML page: valid JSON-LD, canonical on the site's own base URL, description, og:image, listed in
sitemap.xml. Every sitemap URL and hreflang alternate exists. Redirect pages and 404.html are noindex and stay out of
the sitemap. robots.txt, llms.txt, llms-full.txt and the IndexNow key file exist. No link to the old github.io address.
Run after ``scripts/build.py``: ``python3 scripts/check_seo.py``.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BASE, CONFIG, OUT  # noqa: E402

OLD = "hermescenter.github.io/opensource1st"


def url_to_file(url: str) -> Path:
    rel = url[len(BASE):].lstrip("/")
    return OUT / (rel + "index.html" if rel == "" or rel.endswith("/") else rel)


def main() -> int:
    errs: list[str] = []
    sm = (OUT / "sitemap.xml").read_text("utf-8")
    locs = set(re.findall(r"<loc>([^<]+)</loc>", sm))
    alts = set(re.findall(r'hreflang="[^"]+" href="([^"]+)"', sm))
    for u in sorted(locs | alts):
        if not u.startswith(BASE + "/"):
            errs.append(f"sitemap: {u} not on {BASE}")
        elif not url_to_file(u).exists():
            errs.append(f"sitemap: {u} has no file")
    n = 0
    for p in sorted(OUT.rglob("*.html")):
        rel = str(p.relative_to(OUT))
        s = p.read_text("utf-8", errors="ignore")
        url = f"{BASE}/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        if OLD in s:
            errs.append(f"{rel}: links to the old address {OLD}")
        if 'http-equiv="refresh"' in s or rel == "404.html":
            if "noindex" not in s:
                errs.append(f"{rel}: redirect/404 page without noindex")
            if url in locs:
                errs.append(f"{rel}: redirect/404 page in sitemap")
            continue
        n += 1
        if url not in locs:
            errs.append(f"{rel}: not in sitemap")
        m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        if not m or not m.group(1).startswith(BASE + "/"):
            errs.append(f"{rel}: canonical missing or not on {BASE}")
        for tag in ('<meta name="description"', 'property="og:image"', "<title>"):
            if tag not in s:
                errs.append(f"{rel}: missing {tag}")
        og = re.search(r'property="og:image" content="([^"]+)"', s)
        lang = (re.search(r'<html lang="([^"]+)"', s) or [None, "en"])[1]
        if og:  # #18: the preview exists and speaks the page's language (country cards are English, like their pages)
            if not og.group(1).startswith(BASE + "/") or not (OUT / og.group(1)[len(BASE) + 1:]).exists():
                errs.append(f"{rel}: og:image {og.group(1)} not in the build")
            elif "/assets/og/" in og.group(1) and not re.search(rf"/assets/og/({lang}|country-[a-z]{{2}})\.jpg$", og.group(1)):
                errs.append(f"{rel}: og:image {og.group(1)} is not in the page language ({lang})")
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        if not blocks:
            errs.append(f"{rel}: no JSON-LD")
        for b in blocks:
            try:
                json.loads(b)
            except ValueError as exc:
                errs.append(f"{rel}: JSON-LD does not parse ({exc})")
        for h in re.findall(r'<link rel="alternate" hreflang="[^"]+" href="([^"]+)"', s):
            if h.startswith(BASE + "/") and not url_to_file(h).exists():
                errs.append(f"{rel}: hreflang target {h} missing")
    files = ["robots.txt", "llms.txt", "llms-full.txt", "404.html"]
    if CONFIG.get("indexnow_key"):
        files.append(f"{CONFIG['indexnow_key']}.txt")
    for f in files:
        if not (OUT / f).exists():
            errs.append(f"missing {f}")
    if f"Sitemap: {BASE}/sitemap.xml" not in (OUT / "robots.txt").read_text("utf-8"):
        errs.append("robots.txt: no Sitemap line")
    for x in errs:
        print("SEO:", x, file=sys.stderr)
    print(f"check_seo: {n} indexable pages, {len(locs)} sitemap URLs, {len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
