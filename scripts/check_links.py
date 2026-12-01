#!/usr/bin/env python3
"""Check every source URL in data.json and print a Markdown report (used by the weekly workflow)."""
import json, urllib.request
from pathlib import Path

data = json.loads((Path(__file__).resolve().parent.parent / "data.json").read_text("utf-8"))
print("| Ref | Status | URL |\n|---|---|---|")
for rid, url in data["refs"]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "opensource1st-linkcheck"})
        status = urllib.request.urlopen(req, timeout=30).status
    except Exception as exc:  # report, never crash: the report is the output
        status = f"ERROR {getattr(exc, 'code', '')} {type(exc).__name__}"
    print(f"| {rid} | {status} | {url} |")
