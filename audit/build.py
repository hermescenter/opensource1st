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


def jl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=False) + "\n" for r in rows), "utf-8")


def read_jl(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text("utf-8").splitlines() if x.strip()]


def ladder(case: dict, rechecked_urls: set[str]) -> dict:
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
    }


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
            if t == "institutions":
                add["level_type"] = LEVEL_TYPE.get(r["level"])
            if t == "audit_cases":
                add["evidence_ladder"] = ladder(r, rechecked)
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
                        "sources": idx[c["code"]]["sources"], "lang": "it"}
        (OUT / "jurisdictions" / f"{c['code']}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", "utf-8")

    (OUT / "methodology.json").write_text(json.dumps(ds["methodology"], ensure_ascii=False, indent=1) + "\n", "utf-8")
    jl(OUT / "rechecks.jsonl", [{**r, "os1st": {"source_key": by_url.get(r["url"]),
                                               "audit_cases": [a["id"] for a in ds["audit_cases"] if a["url"] == r["url"]],
                                               "source_dataset": {"dataset": DATASET_ID, "pointer": f"research_notes/verified_core_sources.json#/{i}"}}}
                               for i, r in enumerate(rechecks)])
    jl(OUT / "source_registry.jsonl", registry)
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

    backlog = build_backlog(ds, plan)
    jl(OUT / "backlog.jsonl", backlog)
    (ROOT / "audit" / "BACKLOG.md").write_text(backlog_md(backlog, plan), "utf-8")
    (ROOT / "audit" / "CONFLICTS.md").write_text(conflicts_md(ds, os1st, registry), "utf-8")
    print(f"audit/data: {len(ds['countries'])} jurisdictions, " + ", ".join(f"{len(ds[t])} {t}" for t in TABLES)
          + f", {len(registry)} registered URLs, {len(links)} links, {len(backlog)} backlog items")
    return 0


def build_backlog(ds: dict, plan: list[dict]) -> list[dict]:
    """Research backlog: country gaps, cases resting on leads, and the source verification queue (counts by priority)."""
    items = []
    for c in ds["countries"]:
        for field in ("gaps", "data_gaps"):
            if c.get(field):
                items.append({"id": f"AUD-{c['code']}-{field}", "kind": "jurisdiction_gap", "country_code": c["code"],
                              "title": f"{c['code']}: {'research priorities' if field == 'gaps' else 'data gaps'}", "text": c[field],
                              "origin": f"countries[{c['code']}].{field}"})
    for a in ds["audit_cases"]:
        if a["source_status"] == "lead_or_secondary":
            items.append({"id": f"AUD-verify-{a['id']}", "kind": "verify_lead", "country_code": a["country_code"],
                          "title": f"{a['country_code']}: read the primary document for \"{a['title']}\"", "text": a.get("evidence_note") or "",
                          "origin": f"audit_cases[{a['id']}]", "url": a["url"]})
    pr = Counter((p.get("priority"), cc) for p in plan for cc in (p.get("country_codes") or ["—"]))
    for (prio, cc), n in sorted(pr.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        items.append({"id": f"AUD-sources-{prio}-{cc}", "kind": "verify_sources", "country_code": cc, "priority": prio,
                      "title": f"{cc}: verify {n} registered source(s), priority {prio}", "text": "See knowledge_base/retrieval_plan.jsonl: read the original, record title, date, page/section, evidence type, reuse terms.",
                      "origin": "knowledge_base/retrieval_plan.jsonl", "count": n})
    return items


def backlog_md(items: list[dict], plan: list[dict]) -> str:
    out = ["# Audit observatory: research backlog", "",
           "Generated by `audit/build.py` from the imported knowledge base (#21). Do not edit by hand: change the data or the generator.",
           "", "Order of work suggested by the handoff: France, Germany, Spain, Netherlands, Lithuania, Latvia, Italy, technical capacity (ECA, EUROSAI ITWG).",
           "", "## Primary documents still to read (cases resting on leads or secondary sources)", ""]
    out += [f"- `{x['id']}` {x['title']} — {x['url']}" for x in items if x["kind"] == "verify_lead"]
    out += ["", "## Source verification queue", "", "| Country | Priority | Sources |", "|---|---|---|"]
    out += [f"| {x['country_code']} | {x['priority']} | {x['count']} |" for x in items if x["kind"] == "verify_sources"]
    out += ["", "## Gaps per jurisdiction (as recorded by the original research, Italian)", ""]
    for x in items:
        if x["kind"] == "jurisdiction_gap":
            out += [f"### {x['title']}", "", x["text"], ""]
    return "\n".join(out) + "\n"


def conflicts_md(ds: dict, os1st: dict, registry: list[dict]) -> str:
    """Differences and overlaps with the existing Open Source First data, for a human reviewer."""
    out = ["# Audit observatory vs existing Open Source First data", "",
           "Generated by `audit/build.py` (#21). Nothing here has been changed in `countries/` or in the matrix: each line is for review.", ""]
    codes = {c["code"] for c in ds["countries"]}
    out += ["## Jurisdiction keys", "",
            f"- In the knowledge base but without an Open Source First legal analysis: {', '.join(sorted(codes - set(os1st)))} (benchmarks outside the EU).",
            f"- With an Open Source First analysis but not in the knowledge base: {', '.join(sorted(set(os1st) - codes)) or 'none'}.",
            "- Greece is `GR` in both. The United Kingdom is `UK` in the knowledge base (ISO 3166 would be `GB`); kept as received.", ""]
    out += ["## Pre-market rule: knowledge-base type vs Open Source First categories", "",
            "The knowledge base says its `premarket_legal` text is a summary of the Open Source First matrix. Rows marked ⚠ need a look:",
            "the knowledge base reports no mapped rule while Open Source First has one, or the reverse.", "",
            "| Code | KB premarket_type | OS1st categories | OS1st confidence | Check |", "|---|---|---|---|---|"]
    for c in sorted(ds["countries"], key=lambda x: x["code"]):
        o = os1st.get(c["code"])
        if not o:
            continue
        cats = "".join(o["categories"])
        flag = "⚠" if ((c["premarket_type"] in ("not_mapped", "open_question") and set(cats) - {"E"})
                       or (c["premarket_type"].startswith("mandatory") and "A" not in cats)
                       or ("E" in cats and c["premarket_type"] not in ("not_mapped", "open_question"))) else ""
        out.append(f"| {c['code']} | {c['premarket_type']} | {cats} | {o['confidence']} | {flag} |")
    os_urls: dict[str, list[str]] = defaultdict(list)
    for cc, o in os1st.items():
        for x in o.get("instruments", []) + o.get("new_sources", []):
            if x.get("url"):
                os_urls[x["url"]].append(cc)
    reg = {r["url"] for r in registry}
    shared = sorted(u for u in reg if u in os_urls)
    out += ["", "## Sources cited by both", "",
            f"{len(shared)} URLs registered in the knowledge base are also cited in `countries/*.json` (exact match). They are where the two datasets can be cross-checked first:", ""]
    out += [f"- {u} ({', '.join(sorted(set(os_urls[u])))})" for u in shared]
    dup = Counter(s["url"] for s in ds["sources"])
    multi = [(u, n) for u, n in dup.items() if n > 1]
    out += ["", "## Duplicates inside the knowledge base", "",
            f"- `sources`: {len(ds['sources'])} records, {len(dup)} distinct URLs; {len(multi)} URLs appear in more than one record "
            "(same URL registered for several jurisdictions or kinds). Kept as separate records: they carry different country and kind.",
            "- `site/data/observatory-github.zip` is an earlier standalone export identical to `site/` (same dataset.json); kept in the import, not ingested.",
            f"- The registry has {len(registry)} URL records; it adds URLs found in the research notes and rechecks to the {len(dup)} of `sources`.", ""]
    it = next((c for c in ds["countries"] if c["code"] == "IT"), None)
    if it:
        out += ["## Known open points to reconcile", "",
                "- Italy: the knowledge base describes CAD arts. 68–69 and the AgID guidelines; Open Source First issue #17 records corrections "
                "(non-binding AgID opinion under art. 14-bis(2)(f) CAD, guidelines of 9 May 2019). Reconcile when #17 is closed.",
                "- France: the up-to-€130m/year figure is a prospective ceiling of avoidable proprietary spend in the Cour des comptes scenario, "
                "not a realised or net saving (`rechecks.jsonl`). Keep that qualification wherever it is quoted.", ""]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
