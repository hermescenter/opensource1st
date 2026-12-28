#!/usr/bin/env python3
"""Normalize the European public audit knowledge base (import 2026-12-22) into audit/data/ (issue #21).

Input  : audit/import/2026-12-22/ (the package as received; canonical file site/data/dataset.json, v1.0.0)
Output : audit/data/  meta.json, jurisdictions/XX.json, institutions.jsonl, audit_cases.jsonl, sources.jsonl,
         research.jsonl, methodology.json, rechecks.jsonl, source_registry.jsonl, source_links.jsonl, backlog.jsonl
         audit/BACKLOG.md, audit/CONFLICTS.md (generated)

Rules (HANDOFF_AI.md, AGENTS.md):
* lossless: every original field is kept, under its original name or in a mapped block; an unmapped field stops the build;
  audit/check.py rebuilds the original dataset.json from audit/data/ and compares it value by value;
* everything this project adds sits under the key ``os1st`` (records) or in separate blocks (jurisdictions), never mixed
  with the original values; original IDs are kept; null stays null (unknown is never turned into false);
* derived classifications (the evidence ladder) only restate the original qualifications, and default to "not_assessed".
Run: python3 audit/build.py && python3 audit/check.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMP = ROOT / "audit" / "import" / "2026-12-22"
OUT = ROOT / "audit" / "data"
DATASET_ID = "eu-public-audit-kb-2026-12-22"

# Original country field -> (block, field in block). Blocks follow HANDOFF_AI.md protocol step 2.
JURIS_MAP: dict[str, tuple[str, str]] = {
    "code": ("identity", "code"), "country": ("identity", "name"), "country_code": ("identity", "country_code"),
    "scope": ("identity", "scope"), "as_of": ("identity", "as_of"), "case_count": ("identity", "case_count"),
    "institution": ("identity", "institution"), "website": ("identity", "website"),
    "model_label": ("identity", "model_label"), "jurisdiction_model": ("identity", "jurisdiction_model"),
    "mandate": ("mandate", "text"), "mandate_matrix_source": ("mandate", "matrix_source"),
    "jurisdictional_function": ("mandate", "jurisdictional_function"), "ex_ante_audit": ("mandate", "ex_ante_audit"),
    "parliamentary_oversight_structure": ("mandate", "parliamentary_oversight_structure"),
    "national_sai_central": ("mandate", "national_sai_central"), "national_sai_regional": ("mandate", "national_sai_regional"),
    "national_sai_local": ("mandate", "national_sai_local"), "national_sai_municipalities": ("mandate", "national_sai_municipalities"),
    "territorial_matrix_note": ("mandate", "territorial_matrix_note"),
    "intervention": ("powers_and_actions", "text"),
    "citizen_route": ("citizen_access", "citizen_route"), "contact_url": ("citizen_access", "contact_url"),
    "contact_details": ("citizen_access", "contact_details"), "directory_url": ("citizen_access", "directory_url"),
    "territorial": ("territorial", "text"), "territorial_directory": ("territorial", "directory"),
    "procurement": ("procurement", "text"), "premarket_type": ("procurement", "premarket_type"),
    "premarket_legal": ("procurement", "premarket_legal"),
    "technical_capabilities": ("technical_capacity", "declared_and_structure"),
    "technical_observed": ("technical_capacity", "observed_activity"),
    "technical_capacity_status": ("technical_capacity", "status"),
    "technical_capacity_status_note": ("technical_capacity", "status_note"),
    "itwg_member": ("technical_capacity", "itwg_member"), "itwg_note": ("technical_capacity", "itwg_note"),
    "gaps": ("gaps", "research_priorities"), "data_gaps": ("gaps", "data_gaps"),
}
BLOCKS = ["identity", "mandate", "powers_and_actions", "citizen_access", "territorial", "procurement", "technical_capacity", "gaps"]
TABLES = ["institutions", "audit_cases", "sources", "research"]

LEVEL_TYPE = {"SAI nazionale": "national_sai", "SAI sovranazionale": "supranational_sai", "Land": "regional_audit_body",
              "Comunidad Autónoma": "regional_audit_body", "Directory territoriale": "territorial_directory",
              "Directory regionale": "territorial_directory", "Directory locale / provinciale": "territorial_directory"}

ECONOMY_TAGS = {"cost", "TCO", "tco", "pricing", "economy", "costi", "costo", "costi lifecycle", "comparazione prezzi",
                "cost-overrun", "danno erariale", "spesa ICT", "benchmark"}


REVIEW = ROOT / "audit" / "review"
I18N = ROOT / "audit" / "i18n"
ISO = {"UK": "GB", "EU": None}
TRANSLATABLE = {
    "countries": ["citizen_route", "territorial", "mandate", "intervention", "procurement", "gaps", "technical_capabilities",
                  "territorial_matrix_note", "model_label", "itwg_note", "premarket_legal", "technical_observed",
                  "technical_capacity_status_note", "data_gaps", "contact_details", "country"],
    "institutions": ["territory", "citizen_route", "source_status", "mandate_note", "level"],
    "audit_cases": ["summary", "oss_evidence", "premarket_evidence", "evidence_note"],
    "research": ["summary", "kind"], "sources": ["kind"],
}


def translatable(ds: dict, rechecks: list[dict]) -> dict[str, str]:
    """Every Italian text of the package, by stable key (table/id/field). Source titles stay in their original languages."""
    out: dict[str, str] = {}

    def add(k: str, v: object) -> None:
        if isinstance(v, str) and v.strip():
            out[k] = v
    for t, fields in TRANSLATABLE.items():
        for r in ds[t]:
            for f in fields:
                add(f"{t}/{r.get('id') or r.get('code')}/{f}", r.get(f))
    for i, sct in enumerate(ds["methodology"]["sections"]):
        add(f"methodology/sections/{i}/title", sct["title"])
        add(f"methodology/sections/{i}/text", sct.get("text"))
        for j, x in enumerate(sct.get("items", [])):
            add(f"methodology/sections/{i}/items/{j}", x)
    for i, x in enumerate(ds["methodology"]["technical_checklist"]):
        add(f"methodology/technical_checklist/{i}/title", x["title"])
        add(f"methodology/technical_checklist/{i}/text", x["text"])
    for i, r in enumerate(rechecks):
        for f in ("issuer", "locator", "evidence", "qualification"):
            add(f"rechecks/{i}/{f}", r[f])
    return out


def review(name: str) -> list[dict]:
    f = REVIEW / name
    return read_jl(f) if f.exists() else []


def jl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=False) + "\n" for r in rows), "utf-8")


def read_jl(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text("utf-8").splitlines() if x.strip()]


def ladder(case: dict, rechecked_urls: set[str], rv: dict | None = None) -> dict:
    """Operative evidence ladder (HANDOFF_AI.md, 'Output atteso'). Each step restates an original qualification."""
    tags, cats = set(case.get("tags") or []), set(case.get("categories") or [])
    oss = {"direct": "direct", "adoption_or_project": "oss_adoption_or_project_not_comparison",
           "not_demonstrated": "not_demonstrated", "unknown": "unknown"}
    local = {"direct_category_not_price": "category_comparison_without_price", "not_demonstrated": "not_demonstrated"}
    return {
        "ict_audit": {"value": "documented" if case["source_status"] == "official_report_or_summary" else "lead_to_verify",
                      "basis": f"source_status = {case['source_status']}"},
        "technical_or_economic_comparison": {"value": "reported_in_research_notes" if "alternatives" in cats else "not_assessed",
                                             "basis": "category 'alternatives' in the original classification" if "alternatives" in cats else "no original classification"},
        "explicit_oss_comparison": {"value": oss.get(case["oss_comparison_status"], case["oss_comparison_status"]),
                                    "basis": f"oss_comparison_status = {case['oss_comparison_status']} (direct = explicit reference, not proof of net saving)"},
        "local_provider_comparison": {"value": local.get(case["local_provider_comparison_status"], case["local_provider_comparison_status"]),
                                      "basis": f"local_provider_comparison_status = {case['local_provider_comparison_status']}"},
        "economy_finding": {"value": "signal_in_research_tags" if tags & ECONOMY_TAGS else "not_assessed",
                            "basis": ("tags " + ", ".join(sorted(tags & ECONOMY_TAGS))) if tags & ECONOMY_TAGS else "no cost/value tag; report not re-read"},
        "concrete_action": {"value": "signal_in_research_tags" if "follow-up" in tags else "not_assessed",
                            "basis": "tag 'follow-up'" if "follow-up" in tags else "action and follow-up not verified in the original report"},
        "verified_result": {"value": "core_page_rechecked" if case["url"] in rechecked_urls else "not_verified",
                            "basis": "official page re-read on 2026-12-22 (research_notes/verified_core_sources.json)" if case["url"] in rechecked_urls
                            else "primary report not re-read for this import; no claim-level locator"},
    } | (review_steps(rv) if rv else {})


def review_steps(rv: dict) -> dict:
    """Steps updated by a primary-source review (audit/review/case_reviews.jsonl); the import-time values stay in the import."""
    out = {"verified_result": {"value": {"confirmed": "primary_confirmed", "partially_confirmed": "primary_partially_confirmed",
                                          "not_confirmed": "primary_not_confirmed", "contradicted": "primary_contradicts_notes",
                                          "not_accessible": "primary_not_accessible"}.get(rv["verdict"], rv["verdict"]),
                               "basis": f"primary source reviewed {rv['checked']}: {rv.get('primary_url') or 'not found'} ({rv.get('locator') or 'no locator'})"}}
    if rv["verdict"] in ("confirmed", "partially_confirmed"):
        if rv.get("oss_comparison_in_text") in ("explicit", "adoption_only", "none"):
            out["explicit_oss_comparison"] = {"value": {"explicit": "direct", "adoption_only": "oss_adoption_or_project_not_comparison",
                                                        "none": "not_in_primary_text"}[rv["oss_comparison_in_text"]], "basis": f"primary text reviewed {rv['checked']}"}
        if rv.get("local_provider_comparison_in_text") in ("explicit", "none"):
            out["local_provider_comparison"] = {"value": "explicit" if rv["local_provider_comparison_in_text"] == "explicit" else "not_in_primary_text",
                                                "basis": f"primary text reviewed {rv['checked']}"}
        if rv.get("amounts") or rv.get("finding_type") == "economy":
            out["economy_finding"] = {"value": "in_primary_text", "basis": "amounts or economy finding recorded from the primary text: "
                                      + "; ".join(f"{a.get('value')} {a.get('currency', '')} ({a.get('kind')})" for a in rv.get("amounts") or [])}
        if rv.get("action_type") not in (None, "unknown"):
            out["concrete_action"] = {"value": "none_in_primary_text" if rv["action_type"] == "none" else rv["action_type"],
                                      "basis": f"primary text reviewed {rv['checked']}; follow-up: {rv.get('follow_up_status') or 'not verified'}"}
    return out


def main() -> int:
    ds = json.loads((IMP / "site/data/dataset.json").read_text("utf-8"))
    manifest = json.loads((IMP / "MANIFEST.json").read_text("utf-8"))
    registry = read_jl(IMP / "knowledge_base/source_registry.jsonl")
    links = read_jl(IMP / "knowledge_base/source_links.jsonl")
    plan = read_jl(IMP / "knowledge_base/retrieval_plan.jsonl")
    rechecks = json.loads((IMP / "research_notes/verified_core_sources.json").read_text("utf-8"))
    by_url = {r["url"]: r["source_key"] for r in registry}
    rechecked = {r["url"] for r in rechecks}
    os1st = {f.stem.upper(): json.loads(f.read_text("utf-8")) for f in (ROOT / "countries").glob("*.json")}
    case_rv = {r["case_id"]: r for r in review("case_reviews.jsonl")}
    src_ck = {r["source_key"]: r for r in review("source_checks.jsonl")}
    gap_f = defaultdict(list)
    for r in review("gap_findings.jsonl"):
        gap_f[r["code"]].append(r)
    res = review("resolutions.jsonl")
    cands = defaultdict(list)
    for r in review("new_case_candidates.jsonl"):
        cands[r["country_code"]].append(r)
    pend = defaultdict(list)
    for r in review("pending_case_candidates.jsonl"):
        pend[r["country_code"]].append(r)
    rbod = defaultdict(list)
    for r in review("regional_bodies.jsonl"):
        rbod[r["country_code"]].append(r)

    if OUT.exists():
        for f in sorted(OUT.rglob("*"), reverse=True):
            f.unlink() if f.is_file() else f.rmdir()
    (OUT / "jurisdictions").mkdir(parents=True)

    def prov(table: str, i: int) -> dict:
        return {"dataset": DATASET_ID, "pointer": f"site/data/dataset.json#/{table}/{i}"}

    # Tables: original record untouched + "os1st" block.
    out: dict[str, list[dict]] = {}
    for t in TABLES:
        rows = []
        for i, r in enumerate(ds[t]):
            if "os1st" in r:
                sys.exit(f"{t}[{i}] already has an 'os1st' key")
            add: dict = {"source_dataset": prov(t, i)}
            if "url" in r:
                add["source_key"] = by_url.get(r["url"])
                if add["source_key"] in src_ck:
                    add["check"] = src_ck[add["source_key"]]
            if t == "institutions":
                add["level_type"] = LEVEL_TYPE.get(r["level"])
            if t == "audit_cases":
                add["evidence_ladder"] = ladder(r, rechecked, case_rv.get(r["id"]))
                if r["id"] in case_rv:
                    add["review"] = case_rv[r["id"]]
                add["rechecks"] = [k for k, x in enumerate(rechecks) if x["url"] == r["url"]]
            if t in ("institutions", "audit_cases", "sources") and r.get("country_code") in os1st:
                add["legal_analysis"] = f"countries/{r['country_code']}.json"
            rows.append({**r, "os1st": add})
        out[t] = rows
        jl(OUT / f"{t}.jsonl", rows)

    # Jurisdictions: one file each, original fields split into blocks; unmapped field = error.
    idx = defaultdict(lambda: defaultdict(list))
    for t in ("institutions", "audit_cases", "sources"):
        for r in ds[t]:
            idx[r["country_code"]][t].append(r["id"])
    for i, c in enumerate(ds["countries"]):
        unknown = set(c) - set(JURIS_MAP)
        if unknown:
            sys.exit(f"countries[{i}] {c.get('code')}: unmapped fields {sorted(unknown)} — add them to JURIS_MAP")
        rec: dict = {"code": c["code"], "name": c["country"]}
        for b in BLOCKS:
            rec[b] = {}
        for k, v in c.items():
            b, f = JURIS_MAP[k]
            rec[b][f] = v
        rec["os1st"] = {"source_dataset": {**prov("countries", i), "original_key_order": list(c)},
                        "legal_analysis": f"countries/{c['code']}.json" if c["code"] in os1st else None,
                        "institutions": idx[c["code"]]["institutions"], "audit_cases": idx[c["code"]]["audit_cases"],
                        "sources": idx[c["code"]]["sources"], "lang": "it", "iso_code": ISO.get(c["code"], c["code"]),
                        "gap_findings": gap_f.get(c["code"], []), "new_case_candidates": cands.get(c["code"], []),
                        "pending_case_candidates": pend.get(c["code"], []), "regional_bodies": rbod.get(c["code"], []),
                        "resolutions": [x["id"] for x in res if x["target"].startswith(f"jurisdictions/{c['code']}.")]}
        (OUT / "jurisdictions" / f"{c['code']}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", "utf-8")

    (OUT / "methodology.json").write_text(json.dumps(ds["methodology"], ensure_ascii=False, indent=1) + "\n", "utf-8")
    jl(OUT / "rechecks.jsonl", [{**r, "os1st": {"source_key": by_url.get(r["url"]),
                                               "audit_cases": [a["id"] for a in ds["audit_cases"] if a["url"] == r["url"]],
                                               "source_dataset": {"dataset": DATASET_ID, "pointer": f"research_notes/verified_core_sources.json#/{i}"}}}
                               for i, r in enumerate(rechecks)])
    jl(OUT / "source_registry.jsonl", registry)
    jl(OUT / "source_checks.jsonl", [src_ck[k] for k in sorted(src_ck)])
    jl(OUT / "case_reviews.jsonl", [case_rv[k] for k in sorted(case_rv)])
    jl(OUT / "gap_findings.jsonl", [x for k in sorted(gap_f) for x in gap_f[k]])
    jl(OUT / "resolutions.jsonl", res)
    jl(OUT / "new_case_candidates.jsonl", [x for k in sorted(cands) for x in cands[k]])
    jl(OUT / "pending_case_candidates.jsonl", [x for k in sorted(pend) for x in pend[k]])
    jl(OUT / "regional_bodies.jsonl", [x for k in sorted(rbod) for x in rbod[k]])
    texts = translatable(ds, rechecks)
    (OUT / "i18n").mkdir()
    (OUT / "i18n" / "it.json").write_text(json.dumps(texts, ensure_ascii=False, indent=0) + "\n", "utf-8")
    for f in sorted(I18N.glob("*.json")) if I18N.exists() else []:
        tr = json.loads(f.read_text("utf-8"))
        (OUT / "i18n" / f.name).write_text(json.dumps({k: tr[k] for k in texts if k in tr}, ensure_ascii=False, indent=0) + "\n", "utf-8")
    jl(OUT / "source_links.jsonl", links)

    meta = {"dataset": DATASET_ID, "title": "European public audit and digital-spending control: knowledge base",
            "package": manifest["package"], "package_version": manifest["version"], "dataset_version": ds["version"],
            "as_of": ds["as_of"], "scope": ds["scope"], "language": "it", "imported": "2026-12-22",
            "import_path": "audit/import/2026-12-22/", "canonical_file": "site/data/dataset.json",
            "counts": {**{t: len(ds[t]) for t in ["countries", *TABLES]}, "registered_urls": len(registry), "source_links": len(links),
                       "rechecks": len(rechecks), "retrieval_plan": len(plan)},
            "package_counts": manifest["counts"], "package_validation": manifest["validation"],
            "status": "imported research notes, not reviewed by this project; references are leads until the primary text is read"}
    (OUT / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", "utf-8")

    backlog = build_backlog(ds, plan, case_rv, src_ck, gap_f)
    jl(OUT / "backlog.jsonl", backlog)
    (ROOT / "audit" / "BACKLOG.md").write_text(backlog_md(backlog, plan), "utf-8")
    (ROOT / "audit" / "CONFLICTS.md").write_text(conflicts_md(ds, os1st, registry, res), "utf-8")
    print(f"audit/data: {len(ds['countries'])} jurisdictions, " + ", ".join(f"{len(ds[t])} {t}" for t in TABLES)
          + f", {len(registry)} registered URLs, {len(links)} links, {len(backlog)} backlog items")
    return 0


def build_backlog(ds: dict, plan: list[dict], case_rv: dict, src_ck: dict, gap_f: dict) -> list[dict]:
    """Research backlog with status: country gaps, cases (leads first), and the source verification queue."""
    items = []
    for c in ds["countries"]:
        found = gap_f.get(c["code"], [])
        st = Counter(x["status"] for x in found)
        for field in ("gaps", "data_gaps"):
            if c.get(field):
                items.append({"id": f"AUD-{c['code']}-{field}", "kind": "jurisdiction_gap", "country_code": c["code"],
                              "title": f"{c['code']}: {'research priorities' if field == 'gaps' else 'data gaps'}", "text": c[field],
                              "origin": f"countries[{c['code']}].{field}",
                              "status": "researched" if found else "open", "findings": dict(st)})
    for a in ds["audit_cases"]:
        rv = case_rv.get(a["id"])
        items.append({"id": f"AUD-verify-{a['id']}", "kind": "verify_lead" if a["source_status"] == "lead_or_secondary" else "verify_case",
                      "country_code": a["country_code"], "title": f"{a['country_code']}: primary document for \"{a['title']}\"",
                      "origin": f"audit_cases[{a['id']}]", "url": a["url"],
                      "status": rv["verdict"] if rv else "open", "primary_url": rv.get("primary_url") if rv else None})
    for p in plan:
        ck = src_ck.get(p["source_key"])
        items.append({"id": f"AUD-src-{p['source_key']}", "kind": "verify_source", "country_code": ",".join(p.get("country_codes") or []) or "—",
                      "priority": p.get("priority"), "url": p["url"], "status": ck["access"] if ck else "open",
                      "relevance": ck.get("relevance") if ck else None})
    return items


def backlog_md(items: list[dict], plan: list[dict]) -> str:
    leads = [x for x in items if x["kind"] == "verify_lead"]
    cases = [x for x in items if x["kind"] == "verify_case"]
    srcs = [x for x in items if x["kind"] == "verify_source"]
    gaps = [x for x in items if x["kind"] == "jurisdiction_gap"]
    out = ["# Audit observatory: research backlog", "",
           "Generated by `audit/build.py` from the imported knowledge base and the review layer (`audit/review/`, #21). Do not edit by hand.",
           "", "Order of work suggested by the handoff: France, Germany, Spain, Netherlands, Lithuania, Latvia, Italy, technical capacity (ECA, EUROSAI ITWG).", "",
           "## Status", "",
           f"- Leads (press or secondary): {len(leads)}; reviewed on the primary source: {sum(x['status'] != 'open' for x in leads)} — " + ", ".join(f"{k} {v}" for k, v in Counter(x['status'] for x in leads).most_common()),
           f"- Other cases: {len(cases)}; reviewed: {sum(x['status'] != 'open' for x in cases)} — " + ", ".join(f"{k} {v}" for k, v in Counter(x['status'] for x in cases).most_common()),
           f"- Registered sources: {len(srcs)}; checked: {sum(x['status'] != 'open' for x in srcs)} — " + ", ".join(f"{k} {v}" for k, v in Counter(x['status'] for x in srcs).most_common()),
           f"- Jurisdictions with gap research: {len({x['country_code'] for x in gaps if x['status'] == 'researched'})} of {len({x['country_code'] for x in gaps})}", "",
           "## Leads", ""]
    out += [f"- [{x['status']}] `{x['id']}` {x['title']} — {x['url']}" + (f" → primary: {x['primary_url']}" if x.get("primary_url") else "") for x in leads]
    out += ["", "## Cases still without a primary-source review", ""]
    out += [f"- `{x['id']}` {x['title']} — {x['url']}" for x in cases if x["status"] in ("open", "not_accessible")] or ["- none"]
    out += ["", "## Sources not reachable or not yet checked", "", "| Source | Countries | Priority | Status |", "|---|---|---|---|"]
    out += [f"| {x['url']} | {x['country_code']} | {x['priority']} | {x['status']} |" for x in srcs if x["status"] not in ("ok", "redirect")]
    out += ["", "## Gaps per jurisdiction (as recorded by the original research, Italian)", ""]
    for x in gaps:
        out += [f"### {x['title']} — {x['status']}" + (f" ({', '.join(f'{k} {v}' for k, v in x['findings'].items())})" if x["findings"] else ""), "", x["text"], ""]
    return "\n".join(out) + "\n"


def conflicts_md(ds: dict, os1st: dict, registry: list[dict], res: list[dict]) -> str:
    """Differences and overlaps with the existing Open Source First data, and how each was resolved."""
    out = ["# Audit observatory vs existing Open Source First data", "",
           "Generated by `audit/build.py` (#21). Nothing has been changed in `countries/` or in the matrix. Resolutions are in `audit/review/resolutions.jsonl`, for maintainer review.", ""]
    codes = {c["code"] for c in ds["countries"]}
    out += ["## Resolutions", "", "| ID | Target | Resolution | Finding |", "|---|---|---|---|"]
    out += [f"| {r['id']} | `{r['target']}` | {r['resolution']} | {r['finding_en']} |" for r in res]
    out += ["", "## Jurisdiction keys", "",
            f"- In the knowledge base but without an Open Source First legal analysis: {', '.join(sorted(codes - set(os1st)))} (benchmarks outside the EU).",
            f"- With an Open Source First analysis but not in the knowledge base: {', '.join(sorted(set(os1st) - codes)) or 'none'}.",
            "- Greece is `GR` in both. The United Kingdom stays `UK` as the key; `os1st.iso_code` = `GB` (RES-UK-code).", ""]
    out += ["## Pre-market rule: knowledge-base type vs Open Source First categories", "",
            "A row is flagged ⚠ when the knowledge base reports no mapped rule while the legal analysis has a software-specific (A), ICT-governance (C) or",
            "open-source/standards (D) rule, when it reports a mandatory rule without category A, or when the legal analysis has only E and the knowledge base a typed rule.",
            "Category B (general procurement law) alone is not a conflict.", "",
            "| Code | KB premarket_type | OS1st categories | OS1st confidence | Check |", "|---|---|---|---|---|"]
    resolved = {r["target"].split("/")[1].split(".")[0] for r in res if ".procurement." in r["target"]}
    for c in sorted(ds["countries"], key=lambda x: x["code"]):
        o = os1st.get(c["code"])
        if not o:
            continue
        cats = set(o["categories"])
        flag = ((c["premarket_type"] in ("not_mapped", "open_question") and cats & {"A", "C", "D"})
                or (c["premarket_type"].startswith("mandatory") and "A" not in cats)
                or (cats == {"E"} and c["premarket_type"] not in ("not_mapped", "open_question")))
        mark = "⚠" if flag else ("resolved" if c["code"] in resolved else "")
        out.append(f"| {c['code']} | {c['premarket_type']} | {''.join(o['categories'])} | {o['confidence']} | {mark} |")
    os_urls: dict[str, list[str]] = defaultdict(list)
    for cc, o in os1st.items():
        for x in o.get("instruments", []) + o.get("new_sources", []):
            if x.get("url"):
                os_urls[x["url"]].append(cc)
    reg = {r["url"] for r in registry}
    shared = sorted(u for u in reg if u in os_urls)
    out += ["", "## Sources cited by both", "",
            f"{len(shared)} URLs registered in the knowledge base are also cited in `countries/*.json` (exact match):", ""]
    out += [f"- {u} ({', '.join(sorted(set(os_urls[u])))})" for u in shared]
    dup = Counter(s["url"] for s in ds["sources"])
    multi = [(u, n) for u, n in dup.items() if n > 1]
    out += ["", "## Duplicates inside the knowledge base", "",
            f"- `sources`: {len(ds['sources'])} records, {len(dup)} distinct URLs; {len(multi)} URLs appear in more than one record "
            "(same URL registered for several jurisdictions or kinds). Kept as separate records: they carry different country and kind.",
            "- `site/data/observatory-github.zip` is an earlier standalone export identical to `site/` (same dataset.json); kept in the import, not ingested.",
            f"- The registry has {len(registry)} URL records; it adds URLs found in the research notes and rechecks to the {len(dup)} of `sources`.", ""]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
