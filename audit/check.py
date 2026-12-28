#!/usr/bin/env python3
"""Integrity and losslessness checks for the audit observatory module (issue #21).

1. Import intact: every file of audit/import/2026-12-22/ matches MANIFEST.json (SHA-256 and size), except START_HERE.md,
   whose only change (a private preview URL removed) must give the hash recorded in audit/import/PROVENANCE.md.
2. Lossless: the original site/data/dataset.json is rebuilt from audit/data/ alone and compared in canonical JSON
   (so true/1, null/missing key and key order inside records are all checked); the registry, links and rechecks too.
3. Relations: unique IDs; every country code, source_id, source_key and chunk_id resolves; every URL of the dataset and
   every URL written in the research notes is in the source registry.
Run after audit/build.py: python3 audit/check.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import I18N, IMP, JURIS_MAP, OUT, REVIEW, ROOT, TABLES, read_jl, translatable  # noqa: E402

REDACTED = {"START_HERE.md"}


def canon(x: object) -> str:
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def main() -> int:
    errs: list[str] = []
    man = json.loads((IMP / "MANIFEST.json").read_text("utf-8"))
    prov = (ROOT / "audit/import/PROVENANCE.md").read_text("utf-8")
    for f in man["files"]:
        p = IMP / f["path"]
        if not p.exists():
            errs.append(f"import: missing {f['path']}")
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        if f["path"] in REDACTED:
            if h not in prov:
                errs.append(f"import: {f['path']} hash {h} not recorded in PROVENANCE.md")
        elif h != f["sha256"] or p.stat().st_size != f["bytes"]:
            errs.append(f"import: {f['path']} differs from MANIFEST")
    listed = {f["path"] for f in man["files"]} | {"MANIFEST.json"}
    extra = sorted(str(p.relative_to(IMP)) for p in IMP.rglob("*") if p.is_file() and str(p.relative_to(IMP)) not in listed)
    if extra:
        errs.append(f"import: files not in MANIFEST: {extra}")

    ds = json.loads((IMP / "site/data/dataset.json").read_text("utf-8"))
    inv = {v: k for k, v in JURIS_MAP.items()}
    countries = []
    for i, c in enumerate(ds["countries"]):
        j = json.loads((OUT / "jurisdictions" / f"{c['code']}.json").read_text("utf-8"))
        order = j["os1st"]["source_dataset"]["original_key_order"]
        flat = {}
        for b, block in j.items():
            if isinstance(block, dict) and b != "os1st":
                for f, v in block.items():
                    flat[inv[(b, f)]] = v
        if set(flat) != set(order):
            errs.append(f"jurisdictions/{c['code']}: fields {sorted(set(flat) ^ set(order))} lost or added")
        countries.append({k: flat[k] for k in order if k in flat})
        if json.dumps(countries[-1], ensure_ascii=False) != json.dumps(c, ensure_ascii=False):
            errs.append(f"jurisdictions/{c['code']}: differs from the original record (value, type or key order)")
    rebuilt = {k: ds[k] for k in ds if k not in ("countries", *TABLES, "methodology")}
    rebuilt["countries"] = countries
    tables = {}
    for t in TABLES:
        rows = read_jl(OUT / f"{t}.jsonl")
        tables[t] = rows
        rebuilt[t] = [{k: v for k, v in r.items() if k != "os1st"} for r in rows]
        ids = [r.get("id") for r in rows]
        if len(ids) != len(set(ids)):
            errs.append(f"{t}: duplicate ids")
    rebuilt["methodology"] = json.loads((OUT / "methodology.json").read_text("utf-8"))
    if canon(rebuilt) != canon(ds):
        for k in ds:
            if canon(rebuilt.get(k)) != canon(ds[k]):
                errs.append(f"round trip: '{k}' differs from the original dataset.json")
    for name, src in (("source_registry", "knowledge_base/source_registry.jsonl"), ("source_links", "knowledge_base/source_links.jsonl")):
        if canon(read_jl(OUT / f"{name}.jsonl")) != canon(read_jl(IMP / src)):
            errs.append(f"{name}: differs from {src}")
    rc = [{k: v for k, v in r.items() if k != "os1st"} for r in read_jl(OUT / "rechecks.jsonl")]
    if canon(rc) != canon(json.loads((IMP / "research_notes/verified_core_sources.json").read_text("utf-8"))):
        errs.append("rechecks: differs from research_notes/verified_core_sources.json")

    codes = {c["code"] for c in ds["countries"]}
    src_ids = {s["id"] for s in ds["sources"]}
    reg = {r["source_key"]: r for r in read_jl(OUT / "source_registry.jsonl")}
    reg_urls = {r["url"] for r in reg.values()}
    chunks = {json.loads(x)["id"] for x in (IMP / "knowledge_base/corpus.jsonl").read_text("utf-8").splitlines() if x.strip()}
    chunks |= {json.loads(x)["id"] for x in (IMP / "knowledge_base/source_index_corpus.jsonl").read_text("utf-8").splitlines() if x.strip()}
    for t in ("institutions", "audit_cases", "sources"):
        for r in tables[t]:
            if r["country_code"] not in codes:
                errs.append(f"{t}/{r['id']}: unknown country {r['country_code']}")
    for a in tables["audit_cases"]:
        if a["source_id"] not in src_ids:
            errs.append(f"audit_cases/{a['id']}: source_id {a['source_id']} not in sources")
    for t in TABLES:
        for r in tables[t]:
            for u in [r.get("url"), r.get("source_url"), r.get("website"), r.get("contact_url")]:
                if u and u.startswith("http") and u not in reg_urls:
                    errs.append(f"{t}/{r['id']}: URL not in registry: {u}")
            if "url" in r and r["os1st"].get("source_key") is None:
                errs.append(f"{t}/{r['id']}: no source_key for {r['url']}")
    for ln in read_jl(OUT / "source_links.jsonl"):
        if ln["source_key"] not in reg:
            errs.append(f"source_links: unknown source_key {ln['source_key']}")
        if ln["chunk_id"] not in chunks:
            errs.append(f"source_links: unknown chunk {ln['chunk_id']}")
    notes_urls = set()
    for f in (IMP / "research_notes").glob("*.json"):
        for u in re.findall(r"https?://[^\s\"'<>\]]+", f.read_text("utf-8")):
            while u.endswith(")") and u.count(")") > u.count("("):  # keep balanced parentheses, e.g. DOIs "...(2022)"
                u = u[:-1]
            notes_urls.add(u.rstrip(".,;"))
    missing = sorted(u for u in notes_urls if u not in reg_urls and u.rstrip(".,;") not in reg_urls)
    if missing:
        errs.append(f"research notes: {len(missing)} URLs not in the registry, e.g. {missing[:3]}")

    # 4. Translations: complete, and URLs, e-mails and figures carried over unchanged.
    rechecks = json.loads((IMP / "research_notes/verified_core_sources.json").read_text("utf-8"))
    texts = translatable(ds, rechecks)
    tr_stats = []
    for f in sorted(I18N.glob("*.json")) if I18N.exists() else []:
        tr = json.loads(f.read_text("utf-8"))
        miss = [k for k in texts if not (tr.get(k) or "").strip()]
        extra = [k for k in tr if k not in texts]
        if miss:
            errs.append(f"i18n/{f.name}: {len(miss)} texts not translated, e.g. {miss[:3]}")
        if extra:
            errs.append(f"i18n/{f.name}: {len(extra)} keys that are not in the source, e.g. {extra[:3]}")
        for k, src in texts.items():
            t = tr.get(k) or ""
            for tok in set(re.findall(r"https?://\S+|[\w.+-]+@[\w-]+\.[\w.]+", src)):
                if tok.rstrip(".,;)") not in t:
                    errs.append(f"i18n/{f.name}: {k} lost {tok[:60]}")
        tr_stats.append(f"{f.stem} {len(texts) - len(miss)}/{len(texts)}")
    # 5. Review layer points at existing records.
    case_ids = {a["id"] for a in tables["audit_cases"]}
    for r in read_jl(REVIEW / "case_reviews.jsonl") if (REVIEW / "case_reviews.jsonl").exists() else []:
        if r["case_id"] not in case_ids:
            errs.append(f"review: unknown case {r['case_id']}")
    for r in read_jl(REVIEW / "source_checks.jsonl") if (REVIEW / "source_checks.jsonl").exists() else []:
        if r["source_key"] not in reg:
            errs.append(f"review: unknown source_key {r['source_key']}")
    for r in read_jl(REVIEW / "gap_findings.jsonl") if (REVIEW / "gap_findings.jsonl").exists() else []:
        if r["code"] not in codes:
            errs.append(f"review: unknown jurisdiction {r['code']}")

    seen = set()
    for name in ("new_case_candidates.jsonl", "pending_case_candidates.jsonl"):
        for r in read_jl(REVIEW / name) if (REVIEW / name).exists() else []:
            if r["id"] in seen:
                errs.append(f"review: duplicate candidate {r['id']}")
            seen.add(r["id"])
            if r["country_code"] not in codes:
                errs.append(f"review: unknown jurisdiction {r['country_code']} in {name}")
            if not str(r.get("url", "")).startswith("https://"):
                errs.append(f"review: candidate {r['id']} has no https URL")
            if name.startswith("pending") and "accepted" in r:
                errs.append(f"review: pending candidate {r['id']} is marked accepted")
    for e in errs:
        print("AUDIT:", e, file=sys.stderr)
    print(f"check_audit: {len(ds['countries'])} jurisdictions, " + ", ".join(f"{len(tables[t])} {t}" for t in TABLES)
          + f", {len(reg)} registered URLs, {len(notes_urls)} URLs in research notes, translations {', '.join(tr_stats) or 'none'}; {len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
