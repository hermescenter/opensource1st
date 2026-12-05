#!/usr/bin/env python3
"""Validate countries/*.json against research/COUNTRY-SCHEMA.md (structure, enums, sources, URLs)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = {"agent-draft", "human-reviewed", "outdated"}
VERDICT = {"confirmed", "corrected", "uncertain"}
ITYPE = {"statute", "regulation", "decree", "guideline", "policy", "case-law", "audit", "other"}
BINDING = {"binding", "binding-central-only", "soft-law", "policy"}
ISTATUS = {"in-force", "repealed", "pending", "not-yet-in-force"}
CONF = {"high", "medium", "low"}
ANALYSIS = ["scope_and_addressees", "core_obligation", "binding_force", "justification_and_exceptions",
            "oversight_and_enforcement", "interplay_with_procurement_law", "regional_and_local_level",
            "practice_and_evidence"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL = re.compile(r"^https://[^\s]+$")


def check(path: Path, known: set[str]) -> list[str]:
    """Return a list of problems for one country file."""
    errs: list[str] = []
    try:
        d = json.loads(path.read_text("utf-8"))
    except json.JSONDecodeError as ex:
        return [f"invalid JSON: {ex}"]
    code = path.stem.upper()
    if d.get("code") != code:
        errs.append(f"code {d.get('code')!r} != filename {code}")
    for k in ("name", "summary"):
        if not str(d.get(k, "")).strip():
            errs.append(f"missing {k}")
    if d.get("status") not in STATUS:
        errs.append("bad status")
    if not DATE.match(str(d.get("last_verified", ""))):
        errs.append("bad last_verified")
    if not d.get("categories") or not set(d["categories"]) <= set("ABCDE"):
        errs.append("bad categories")
    ec = d.get("existing_entry_check", {})
    if ec.get("verdict") not in VERDICT:
        errs.append("bad existing_entry_check.verdict")
    if ec.get("verdict") == "corrected" and not ec.get("proposed_text"):
        errs.append("corrected verdict needs proposed_text")
    ids = set()
    for i, ins in enumerate(d.get("instruments", [])):
        w = f"instruments[{i}]"
        ids.add(ins.get("id"))
        for k in ("id", "title", "citation", "provision", "official_language"):
            if not str(ins.get(k, "")).strip():
                errs.append(f"{w} missing {k}")
        if ins.get("type") not in ITYPE:
            errs.append(f"{w} bad type")
        if ins.get("binding") not in BINDING:
            errs.append(f"{w} bad binding")
        if ins.get("status") not in ISTATUS:
            errs.append(f"{w} bad status")
        if not URL.match(str(ins.get("url", ""))):
            errs.append(f"{w} url must be https")
        if not DATE.match(str(ins.get("consulted", ""))):
            errs.append(f"{w} bad consulted")
        if ins.get("in_force_from") is not None and not DATE.match(str(ins["in_force_from"])):
            errs.append(f"{w} bad in_force_from")
    if len(ids) != len(d.get("instruments", [])):
        errs.append("duplicate or missing instrument ids")
    if not d.get("instruments"):
        errs.append("no instruments")
    for k in ANALYSIS:
        if len(str(d.get("analysis", {}).get(k, "")).strip()) < 40:
            errs.append(f"analysis.{k} missing/too short")
    if d.get("confidence") not in CONF:
        errs.append("bad confidence")
    if not isinstance(d.get("open_questions"), list) or not d["open_questions"]:
        errs.append("open_questions must be a non-empty list")
    new_ids = set()
    for i, ns in enumerate(d.get("new_sources", [])):
        new_ids.add(ns.get("id"))
        if not re.match(rf"^{code}\d+$", str(ns.get("id", ""))):
            errs.append(f"new_sources[{i}] id must be {code}<n>")
        if ns.get("id") in known:
            errs.append(f"new_sources[{i}] id {ns.get('id')} already in data.json")
        if not URL.match(str(ns.get("url", ""))) or not str(ns.get("title", "")).strip():
            errs.append(f"new_sources[{i}] needs title and https url")
    for s in d.get("sources", []):
        if s not in known and s not in new_ids:
            errs.append(f"unknown source id {s}")
    return errs


def main() -> int:
    """Check every country file; exit 1 on any problem."""
    known = {r[0] for r in json.loads((ROOT / "data.json").read_text("utf-8"))["refs"]}
    files = sorted((ROOT / "countries").glob("*.json"))
    bad = 0
    for f in files:
        errs = check(f, known)
        if errs:
            bad += 1
            print(f"{f.name}:\n  - " + "\n  - ".join(errs))
    print(f"checked {len(files)} country files, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
