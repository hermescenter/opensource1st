#!/usr/bin/env python3
"""Check every source URL (data.json refs, country instruments and new sources) and print a Markdown report.

Used by the weekly workflow. Some official portals block automated clients (403) or need JavaScript:
treat those as "manual check", not as dead links.
"""
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
urls: dict[str, str] = {rid: url for rid, url in json.loads((ROOT / "data.json").read_text("utf-8"))["refs"]}
for f in sorted((ROOT / "countries").glob("*.json")):
    c = json.loads(f.read_text("utf-8"))
    for i in c.get("instruments", []):
        urls[f"{c['code']}:{i['id']}"] = i["url"]
    for n in c.get("new_sources", []):
        urls[n["id"]] = n["url"]


def probe(item: tuple[str, str]) -> tuple[str, str, str]:
    """Return (ref, status, url) for one source."""
    rid, url = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; opensource1st-linkcheck)"})
        status = str(urllib.request.urlopen(req, timeout=30).status)
    except Exception as exc:  # report, never crash: the report is the output
        status = f"ERROR {getattr(exc, 'code', '')} {type(exc).__name__}"
    return rid, status, url


print("| Ref | Status | URL |\n|---|---|---|")
with ThreadPoolExecutor(8) as ex:
    for rid, status, url in ex.map(probe, urls.items()):
        print(f"| {rid} | {status} | {url} |")
