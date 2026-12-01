#!/usr/bin/env python3
"""Verify every translation has the same key structure as en.json and keeps ref markers/placeholders."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def keys(o, p=""):
    """Return the set of nested key paths (lists indexed) of a JSON value."""
    if isinstance(o, dict):
        return set().union(*[{p + "/" + k} | keys(v, p + "/" + k) for k, v in o.items()]) if o else set()
    if isinstance(o, list):
        return set().union(*[keys(v, f"{p}[{i}]") for i, v in enumerate(o)]) if o else set()
    return set()


def tokens(o):
    """Collect [XX1] ref markers and {placeholders} that must survive translation."""
    return sorted(re.findall(r"\[[A-Z]{2}\d\]|\{n\}|\{total\}", json.dumps(o, ensure_ascii=False)))


en = json.loads((ROOT / "i18n/en.json").read_text("utf-8"))
bad = 0
for f in sorted((ROOT / "i18n").glob("*.json")):
    t = json.loads(f.read_text("utf-8"))
    miss, extra = keys(en) - keys(t), keys(t) - keys(en)
    tok = tokens(en) == tokens(t)
    if miss or extra or not tok:
        bad += 1
        print(f"{f.name}: missing={sorted(miss)[:5]} extra={sorted(extra)[:5]} tokens_ok={tok}")
print(f"checked {len(list((ROOT / 'i18n').glob('*.json')))} files, {bad} with problems")
sys.exit(1 if bad else 0)
