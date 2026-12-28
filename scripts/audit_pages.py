"""Audit observatory pages (/en/audit/, /en/audit/<cc>/) and API (/api/audit/*.json), from audit/data (issue #21)."""
from __future__ import annotations

import html
import json
import re
from collections import Counter
from pathlib import Path

from common import BASE, REPO, ROOT, e
from pages import shell
from seo import graph

DATA = ROOT / "audit" / "data"
URL_RE = re.compile(r"https?://[^\s<>\"']+")

LADDER = [  # step, label, explanation
    ("ict_audit", "ICT audit", "the record is an official report or summary, or a lead still to verify"),
    ("technical_or_economic_comparison", "Technical or economic comparison", "the original research classifies the case as dealing with alternatives"),
    ("explicit_oss_comparison", "Explicit open-source comparison", "explicit comparative reference to, or adoption of, open source; not proof of a net saving"),
    ("local_provider_comparison", "Local-provider comparison", "comparison with national or local suppliers"),
    ("economy_finding", "Economy finding", "cost, TCO or pricing signal in the research tags, to check in the report"),
    ("concrete_action", "Concrete action", "follow-up signal in the research tags"),
    ("verified_result", "Verified result", "the official page was re-read for the package"),
]
VALUE_LABEL = {
    "documented": "official report or summary", "lead_to_verify": "lead to verify", "reported_in_research_notes": "reported in the notes",
    "not_assessed": "not assessed", "direct": "direct", "oss_adoption_or_project_not_comparison": "OSS adoption or project, not a comparison",
    "not_demonstrated": "not demonstrated", "unknown": "unknown", "category_comparison_without_price": "by category, without price",
    "signal_in_research_tags": "signal in tags", "core_page_rechecked": "official page re-read", "not_verified": "not verified",
    "primary_confirmed": "confirmed on the primary source", "primary_partially_confirmed": "partly confirmed on the primary source",
    "primary_not_confirmed": "not confirmed", "primary_contradicts_notes": "primary source contradicts the notes",
    "primary_not_accessible": "primary source not accessible", "not_in_primary_text": "not in the primary text", "in_primary_text": "in the primary text",
    "explicit": "explicit", "recommendation": "recommendation", "follow_up_report": "follow-up report", "referral": "referral",
    "sanction": "sanction", "liability_proceedings": "liability proceedings", "none_in_primary_text": "none in the primary text",
}
FLAGS = [("jurisdictional_function", "General jurisdictional function"), ("ex_ante_audit", "Ex-ante (preventive) audit"),
         ("parliamentary_oversight_structure", "Parliamentary oversight structure"), ("national_sai_central", "National SAI audits central government"),
         ("national_sai_regional", "… regional level"), ("national_sai_local", "… local level"), ("national_sai_municipalities", "… municipalities")]


BENCH_NAMES = {"UK": "United Kingdom", "CH": "Switzerland", "NO": "Norway", "IS": "Iceland", "EU": "European Union"}


def en_names() -> dict[str, str]:
    """English display names: the legal analysis' names, then the benchmarks. The imported Italian name stays in the data."""
    names = {f.stem.upper(): json.loads(f.read_text("utf-8"))["name"] for f in (ROOT / "countries").glob("*.json")}
    return {**BENCH_NAMES, **names}


JURIS_TR = {  # translatable original country field -> (block, field) in the jurisdiction file
    "citizen_route": ("citizen_access", "citizen_route"), "territorial": ("territorial", "text"), "mandate": ("mandate", "text"),
    "intervention": ("powers_and_actions", "text"), "procurement": ("procurement", "text"), "gaps": ("gaps", "research_priorities"),
    "technical_capabilities": ("technical_capacity", "declared_and_structure"), "territorial_matrix_note": ("mandate", "territorial_matrix_note"),
    "model_label": ("identity", "model_label"), "itwg_note": ("technical_capacity", "itwg_note"), "premarket_legal": ("procurement", "premarket_legal"),
    "technical_observed": ("technical_capacity", "observed_activity"), "technical_capacity_status_note": ("technical_capacity", "status_note"),
    "data_gaps": ("gaps", "data_gaps"), "contact_details": ("citizen_access", "contact_details"),
}
TR_FIELDS = {"institutions": ["territory", "citizen_route", "source_status", "mandate_note", "level"],
             "audit_cases": ["summary", "oss_evidence", "premarket_evidence", "evidence_note"], "research": ["summary", "kind"], "sources": ["kind"]}


def original_block(pairs: list[tuple[str, object]]) -> str:
    """The imported Italian text, kept next to the English translation."""
    body = "".join(f"<p><strong>{e(k)}:</strong> {e(v)}</p>" for k, v in pairs if isinstance(v, str) and v.strip())
    return f'<details class="orig"><summary>Original research notes (Italian)</summary><div lang="it">{body}</div></details>' if body else ""


def localize(en: dict, juris: list[dict], tables: dict[str, list[dict]], method: dict, rechecks: list[dict]) -> None:
    """Swap Italian display texts for the English translation (audit/i18n/en.json); keep the original under '_it'."""
    for j in juris:
        j["_it"] = []
        for f, (b, k) in JURIS_TR.items():
            key = f"countries/{j['code']}/{f}"
            if key in en and j[b].get(k) is not None:
                j["_it"].append((k.replace("_", " "), j[b][k]))
                j[b][k] = en[key]
    for t, fields in TR_FIELDS.items():
        for r in tables[t]:
            r["_it"] = []
            for f in fields:
                key = f"{t}/{r['id']}/{f}"
                if key in en and r.get(f) is not None:
                    r["_it"].append((f.replace("_", " "), r[f]))
                    r[f] = en[key]
    for i, sct in enumerate(method.get("sections", [])):
        sct["title"] = en.get(f"methodology/sections/{i}/title", sct["title"])
        sct["text"] = en.get(f"methodology/sections/{i}/text", sct.get("text"))
        sct["items"] = [en.get(f"methodology/sections/{i}/items/{n}", x) for n, x in enumerate(sct.get("items", []))]
    for i, x in enumerate(method.get("technical_checklist", [])):
        x["title"] = en.get(f"methodology/technical_checklist/{i}/title", x["title"])
        x["text"] = en.get(f"methodology/technical_checklist/{i}/text", x["text"])
    for i, r in enumerate(rechecks):
        for f in ("issuer", "locator", "evidence", "qualification"):
            r[f] = en.get(f"rechecks/{i}/{f}", r[f])


def rj(name: str) -> list[dict]:
    return [json.loads(x) for x in (DATA / name).read_text("utf-8").splitlines() if x.strip()]


def it(text: object) -> str:
    """Escape Italian research text and make its URLs clickable."""
    if text is None:
        return '<span class="na">not verified / not specified</span>'
    s = html.escape(str(text), quote=False)
    s = URL_RE.sub(lambda m: f'<a href="{m.group(0).rstrip(".,;)")}" rel="noopener">{m.group(0)}</a>', s)
    s = re.sub(r"(?<![\w*])\*([^*\n<>]+?)\*(?![\w*])", r"<em>\1</em>", s)  # *term of art* in the translation
    return "".join(f"<p>{p}</p>" for p in s.split("\n\n") if p.strip())


def em(text: object) -> str:
    """Escape a short text and render *term* as italics (terms of art in the translation)."""
    return re.sub(r"(?<![\w*])\*([^*\n<>]+?)\*(?![\w*])", r"<em>\1</em>", e(text))


def flag(v: object) -> str:
    return {True: "yes", False: "no", None: '<span class="na">not verified</span>'}.get(v, e(str(v)))


def link(url: str | None, label: str | None = None) -> str:
    return f'<a href="{e(url)}" rel="noopener">{e(label or url)}</a>' if url else '<span class="na">—</span>'


def notice() -> str:
    return ('<aside class="note" role="note"><strong>Imported research, under review.</strong> A desk-research knowledge base (snapshot 2026-12-22), '
            'integrated in <a href="' + REPO + '/issues/21" rel="noopener">#21</a>. The research notes were written in Italian; this page shows an English '
            'translation (machine-assisted, checked for completeness), with the original under each text. Source titles are in their original languages. Not legal advice, not a formal audit, not a finding of loss. References are leads until the primary text is read, and the absence '
            'of a case is not evidence of absence. Nothing here implies that the use of proprietary or foreign software was inefficient or unlawful.</aside>')


def case_html(a: dict, show_country: bool = True) -> str:
    lad = a["os1st"]["evidence_ladder"]
    chips = "".join(f'<li title="{e(lad[k]["basis"])}"><span>{e(lbl)}</span> {e(VALUE_LABEL.get(lad[k]["value"], lad[k]["value"]))}</li>' for k, lbl, _ in LADDER)
    attrs = " ".join(f'data-{k.replace("_", "-")}="{e(lad[k]["value"])}"' for k, _, _ in LADDER)
    cc = f'<a href="../audit/{a["country_code"].lower()}/">{e(a["country_code"])}</a> · ' if show_country else ""
    return (f'<article class="case" id="{e(a["id"])}" data-country="{e(a["country_code"])}" data-status="{e(a["source_status"])}" {attrs}>'
            f'<h3><a href="{e(a["url"])}" rel="noopener" lang="und">{e(a["title"])}</a></h3>'
            f'<p class="meta">{cc}{e(a["body"])} · {e(a["year"] or "year not given")} · {e(a["source_status"].replace("_", " "))}</p>'
            f'<div>{it(a["summary"])}'
            + (f'<p><strong>Open source:</strong> {em(a["oss_evidence"])}</p>' if a.get("oss_evidence") else "")
            + (f'<p><strong>Pre-market:</strong> {em(a["premarket_evidence"])}</p>' if a.get("premarket_evidence") else "")
            + f'<p class="meta">{em(a["evidence_note"])}</p></div><ul class="ladder">{chips}</ul>{recheck_html(a)}{review_html(a)}{original_block(a.get("_it", []))}</article>')


RECHECKS: list[dict] = []  # localized rechecks, set by audit_pages()


def recheck_html(a: dict) -> str:
    """Qualification of an official page re-read for the package (e.g. a prospective ceiling is not a saving)."""
    out = ""
    for k in a["os1st"].get("rechecks") or []:
        if k < len(RECHECKS):
            r = RECHECKS[k]
            out += (f'<aside class="note" role="note"><strong>Official page re-read {e(r["retrieval_date"])}</strong> ({e(r["locator"])}): {em(r["evidence"])} '
                    f'<strong>Qualification:</strong> {em(r["qualification"])}</aside>')
    return out


def review_html(a: dict) -> str:
    """Primary-source review of a case (audit/review/case_reviews.jsonl), if any."""
    rv = a["os1st"].get("review")
    if not rv:
        return ""
    amounts = "".join(f"<li>{e(x.get('value'))} {e(x.get('currency') or '')} — {e((x.get('kind') or '').replace('_', ' '))}: {e(x.get('what') or '')}"
                      f"{' (' + e(x['locator']) + ')' if x.get('locator') else ''}</li>" for x in rv.get("amounts") or [])
    rows = [("Verdict", rv["verdict"].replace("_", " ")), ("Primary document", None), ("Where", rv.get("locator")), ("Period", rv.get("period")),
            ("Sample", rv.get("sample")), ("Compared", rv.get("comparison_criterion")), ("Action", (rv.get("action_type") or "").replace("_", " ")),
            ("Administration's response", rv.get("administration_response")), ("Follow-up", rv.get("follow_up_status")),
            ("Correction to the imported notes", rv.get("corrections_to_notes"))]
    body = "".join(f"<tr><th scope=row>{e(k)}</th><td>{link(rv.get('primary_url'), rv.get('primary_type') or 'document') if k == 'Primary document' else e(v)}</td></tr>"
                   for k, v in rows if k == "Primary document" or v)
    return (f'<details class="review" open><summary>Primary-source review, {e(rv["checked"])}</summary><div class="tw"><table><tbody>{body}</tbody></table></div>'
            + (f"<p><strong>Amounts (as typed in the source):</strong></p><ul>{amounts}</ul>" if amounts else "")
            + (f'<p>{e(rv["notes_en"])}</p>' if rv.get("notes_en") else "") + "</details>")


def resolutions_html(j: dict, res: dict) -> str:
    rs = [res[x] for x in j["os1st"].get("resolutions") or [] if x in res]
    if not rs:
        return ""
    li = "".join(f'<li><strong>{e(r["resolution"].replace("_", " "))}</strong> ({e(r["decided"])}): {e(r["finding_en"])} '
                 + " ".join(link(ev.get("url") or ev.get("issue"), ev.get("locator") or "source") for ev in r.get("evidence") or [] if ev.get("url") or ev.get("issue"))
                 + "</li>" for r in rs)
    return f'<aside class="note" role="note"><strong>Reconciled with the legal analysis</strong><ul>{li}</ul></aside>'


def src_check(s: dict) -> str:
    ck = s["os1st"].get("check")
    if not ck:
        return ""
    moved = f' → {link(ck["final_url"], "current address")}' if ck.get("final_url") and ck["final_url"] != s["url"] else ""
    return f' · checked {e(ck["checked"])}: {e(ck["access"])}' + (f', {e(ck["relevance"])}' if ck.get("relevance") else "") + moved


def candidates_html(j: dict) -> str:
    cs = j["os1st"].get("new_case_candidates") or []
    out = f'<h3>Precedents added by this project\'s review ({len(cs)})</h3>{added_list(cs)}' if cs else ""
    return out + pending_html(j)


def pending_html(j: dict) -> str:
    """Regional audit findings found and verified by agents, not yet accepted by the maintainer (audit/review/pending_case_candidates.jsonl)."""
    ps = j["os1st"].get("pending_case_candidates") or []
    if not ps:
        return ""
    bodies = j["os1st"].get("regional_bodies") or []
    bl = "".join(f'<li>{link(b.get("website"), b.get("body"))} <span class="meta">{link(b.get("publications_url"), "reports")} · {e(b.get("candidates") or 0)} candidates</span>'
                 f'<p>{e(b.get("mandate_note") or "")}</p></li>' for b in bodies)
    li = "".join(f'<li>{link(c.get("url"), c.get("title"))} <span class="meta">{e(c.get("body") or "")} · {e(c.get("year") or "")} · '
                 f'open-source comparison in the text: {e(c.get("oss_comparison_in_text") or "not assessed")} · second check {e((c.get("verification") or {}).get("date") or "")}: '
                 f'{e((c.get("verification") or {}).get("verdict") or "")}</span><p>{em(c.get("summary_en") or "")}</p></li>'
                 for c in sorted(ps, key=lambda c: (c.get("body") or "", -(c.get("year") or 0))))
    return (f'<h3 id="pending">Regional audit findings awaiting the maintainer\'s decision ({len(ps)})</h3>'
            f'<p class="note">Found by research agents on 2026-12-27 in the published reports of {len(bodies)} regional audit offices and checked against the primary text by a second agent on 2026-12-28. '
            f'Not reviewed by a person, not accepted as precedents, and not counted in the figures of this observatory. A finding about an IT project is not a finding about a product: '
            f'most of these texts do not mention open source at all.</p>'
            + (f'<details><summary>Regional audit offices covered ({len(bodies)})</summary><ul class="refs">{bl}</ul></details>' if bodies else "")
            + f'<details><summary>Candidate findings ({len(ps)})</summary><ul class="refs">{li}</ul></details>')


def added_list(cs: list[dict]) -> str:
    """Precedents found after the import and accepted into the observatory (audit/review/new_case_candidates.jsonl)."""
    li = "".join(f'<li>{link(c.get("url"), c.get("title"))} <span class="meta">{e(c.get("country_code") or "")} · {e(c.get("body") or "")} · {e(c.get("year") or "")} · '
                 f'open-source comparison in the text: {e(c.get("oss_comparison_in_text") or "not assessed")} · added {e((c.get("accepted") or {}).get("date") or "")}, not in the imported dataset</span>'
                 f'<p>{em(c.get("summary_en") or "")}</p></li>' for c in cs)
    return f'<ul class="refs">{li}</ul>'


def gap_findings_html(j: dict) -> str:
    fs = j["os1st"].get("gap_findings") or []
    if not fs:
        return ""
    li = "".join(f'<li><strong>{e(x["status"].replace("_", " "))}</strong> — <em>{e(x["gap"])}</em>: {e(x["finding_en"])} '
                 + " ".join(link(ev.get("url"), ev.get("title") or "source") for ev in x.get("evidence") or []) + "</li>" for x in fs)
    return f"<h3>Research after the import (2026-12-22)</h3><ul class=\"refs\">{li}</ul><h3>Gaps recorded by the original research</h3>"


def write_api(out: Path) -> None:
    d = out / "api" / "audit"
    d.mkdir(parents=True, exist_ok=True)
    (d / "meta.json").write_text((DATA / "meta.json").read_text("utf-8"), "utf-8")
    juris = [json.loads(f.read_text("utf-8")) for f in sorted((DATA / "jurisdictions").glob("*.json"))]
    (d / "jurisdictions.json").write_text(json.dumps(juris, ensure_ascii=False), "utf-8")
    for name in ("institutions", "audit_cases", "sources", "research", "rechecks", "source_registry", "source_links", "backlog",
                 "source_checks", "case_reviews", "gap_findings", "resolutions", "new_case_candidates", "pending_case_candidates", "regional_bodies"):
        (d / f"{name}.json").write_text(json.dumps(rj(f"{name}.jsonl"), ensure_ascii=False), "utf-8")
    (d / "methodology.json").write_text((DATA / "methodology.json").read_text("utf-8"), "utf-8")
    for f in sorted((DATA / "i18n").glob("*.json")) if (DATA / "i18n").exists() else []:
        (d / f"i18n-{f.name}").write_text(f.read_text("utf-8"), "utf-8")


def audit_pages(out: Path, en: dict, avail: list[str], modified: str) -> list[dict]:
    """Write /en/audit/ and /en/audit/<cc>/ plus the API; return sitemap entries."""
    meta = json.loads((DATA / "meta.json").read_text("utf-8"))
    names = en_names()
    juris = [json.loads(f.read_text("utf-8")) for f in (DATA / "jurisdictions").glob("*.json")]
    for j in juris:  # display name only; j["identity"]["name"] keeps the imported one
        j["name"] = names.get(j["code"], j["name"])
    juris.sort(key=lambda j: (j["identity"]["scope"] != "EU27", j["code"] == "EU", j["name"]))
    insts, cases, sources = rj("institutions.jsonl"), rj("audit_cases.jsonl"), rj("sources.jsonl")
    research, rechecks = rj("research.jsonl"), rj("rechecks.jsonl")
    resolutions = {r["id"]: r for r in rj("resolutions.jsonl")} if (DATA / "resolutions.jsonl").exists() else {}
    reg = {r["source_key"]: r for r in rj("source_registry.jsonl")}
    method = json.loads((DATA / "methodology.json").read_text("utf-8"))
    write_api(out)
    enf = DATA / "i18n" / "en.json"
    localize(json.loads(enf.read_text("utf-8")) if enf.exists() else {}, juris,
             {"institutions": insts, "audit_cases": cases, "research": research, "sources": sources}, method, rechecks)
    RECHECKS[:] = rechecks
    pages = []
    asof = meta["as_of"]

    # Index
    url = f"{BASE}/en/audit/"
    title = "Public audit of digital spending in Europe — Open Source First"
    desc = ("Which audit institution can check whether a European public administration overspent on proprietary software or IT services: "
            "mandates, powers, citizen channels, technical capacity and ICT audit precedents in 32 jurisdictions.")
    rows = "".join(
        f'<tr><td><a href="{j["code"].lower()}/">{e(j["name"])}</a> <span class="meta">{e(j["code"])}</span></td>'
        f'<td>{link(j["identity"]["website"], j["identity"]["institution"])}</td><td>{e(j["identity"]["model_label"])}</td>'
        f'<td>{flag(j["mandate"]["ex_ante_audit"])}</td><td>{link(j["citizen_access"]["contact_url"], "channel")}</td>'
        f'<td>{len(j["os1st"]["audit_cases"])}</td><td>{e(j["technical_capacity"]["status"].replace("_", " "))}</td>'
        f'<td>{"<a href=\"../country/" + j["code"].lower() + "/\">legal analysis</a>" if j["os1st"]["legal_analysis"] else "—"}</td></tr>'
        for j in juris)
    added = sorted((c for j in juris for c in j["os1st"].get("new_case_candidates") or []), key=lambda c: (c["country_code"], -(c.get("year") or 0)))
    counts = {k: Counter(a["os1st"]["evidence_ladder"][k]["value"] for a in cases) for k, _, _ in LADDER}
    legend = "".join(f'<tr><th scope="row">{e(lbl)}</th><td>{e(why)}</td><td>' + ", ".join(f"{e(VALUE_LABEL.get(v, v))}: {n}" for v, n in counts[k].most_common())
                     + "</td></tr>" for k, lbl, why in LADDER)
    opts_c = "".join(f'<option value="{e(j["code"])}">{e(j["name"])}</option>' for j in juris)
    opts_s = "".join(f'<option value="{k}">{e(lbl)}</option>' for k, lbl, _ in LADDER)
    featured = sorted(cases, key=lambda a: (not a["featured"], a["featured_rank"], a["country_code"], -(a["year"] or 0)))
    res = "".join(f'<li><a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a> <span class="meta">{e(r["kind"])} · {e(r["year"] or "")}</span>'
                  f'<div>{it(r["summary"])}</div></li>' for r in research)
    meth = "".join(f'<h3>{e(s["title"])}</h3><div>{it(s.get("text"))}<ul>' + "".join(f"<li>{it(x)}</li>" for x in s.get("items", [])) + "</ul></div>"
                   for s in method.get("sections", []))
    checklist = method.get("technical_checklist")
    if checklist:
        meth += '<h3>Technical checklist for comparing alternatives</h3><div><ul>' + "".join(
            f"<li><strong>{e(x.get('title', ''))}</strong> {e(x.get('text', ''))}</li>" if isinstance(x, dict) else f"<li>{it(x)}</li>" for x in checklist) + "</ul></div>"
    rc = "".join(f'<li><a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a> <span class="meta">{e(r["issuer"])} · re-read {e(r["retrieval_date"])} · {e(r["locator"])}</span>'
                 f'<div>{it(r["evidence"])}<p><strong>Qualification:</strong> {em(r["qualification"])}</p></div></li>' for r in rechecks)
    body = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Open Source First</a> › Public audit</nav>'
            f'<article class="doc audit"><h1>Public audit of digital spending in Europe</h1>'
            f'<p class="lead">Which independent body can check whether a public administration spent more than necessary on proprietary products or IT services, '
            f'and recommend or order a correction? {len(juris)} jurisdictions (EU-27, the EU institutions and four benchmarks: UK, Switzerland, Norway, Iceland), '
            f'{len(insts)} audit institutions and territorial bodies, {len(cases)} ICT audit precedents and leads from the imported research plus {len(added)} added by this project\'s review, {len(reg)} registered sources. Snapshot {e(asof)}.</p>'
            f'{notice()}'
            f'<h2 id="jurisdictions">Audit institutions by jurisdiction</h2><p>Ex-ante audit and the jurisdictional model follow the ECA 2024 comparison of state audit; '
            f'“not verified” means unknown, not “no”. The legal analysis link opens the pre-purchase evaluation rules of the same country.</p>'
            f'<div class="tw"><table><thead><tr><th scope=col>Jurisdiction</th><th scope=col>Audit institution</th><th scope=col>Model</th><th scope=col>Ex-ante audit</th>'
            f'<th scope=col>Citizen channel</th><th scope=col>Cases</th><th scope=col>Technical capacity</th><th scope=col>Rules</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2 id="evidence">How strong is each precedent?</h2><p>Seven separate questions, never merged into one score. Each answer restates a qualification of the original research; without one it is “not assessed”.</p>'
            f'<div class="tw"><table><thead><tr><th scope=col>Step</th><th scope=col>Meaning</th><th scope=col>Cases</th></tr></thead><tbody>{legend}</tbody></table></div>'
            f'<h2 id="cases">Audit precedents and leads</h2>'
            f'<form class="filters" aria-label="Filter precedents"><label>Jurisdiction <select id="f-country"><option value="">all</option>{opts_c}</select></label>'
            f'<label>Source <select id="f-status"><option value="">all</option><option value="official_report_or_summary">official report or summary</option>'
            f'<option value="lead_or_secondary">lead or secondary</option></select></label>'
            f'<label>Evidence step <select id="f-step"><option value="">any</option>{opts_s}</select></label>'
            f'<label>Value <select id="f-value"><option value="">any</option></select></label> <output id="f-n" aria-live="polite"></output></form>'
            f'<div id="cases-list">{"".join(case_html(a) for a in featured)}</div>'
            f'<h2 id="added">Precedents added by this project\'s review ({len(added)})</h2><p>Found by the review of December 2026 on the primary text and accepted into the observatory; '
            f'they are not part of the imported dataset and have no evidence ladder yet.</p>{added_list(added)}'
            f'<h2 id="rechecks">Official pages re-read</h2><ul class="refs">{rc}</ul>'
            f'<h2 id="research">Studies, standards and networks</h2><ul class="refs">{res}</ul>'
            f'<h2 id="method">Method</h2>{meth}'
            f'<h2 id="data">Data and backlog</h2><p>Everything is open data (CC BY 4.0 for this project\'s additions; third-party documents keep their own terms and are linked, not copied): '
            + ", ".join(f'<a href="{BASE}/api/audit/{n}.json">{n}</a>' for n in ("meta", "jurisdictions", "institutions", "audit_cases", "sources", "research", "rechecks", "source_registry", "source_links", "backlog", "methodology"))
            + f'. Model and rules: <a href="{REPO}/blob/main/audit/SCHEMA.md" rel="noopener">SCHEMA.md</a>, <a href="{REPO}/blob/main/audit/README.md" rel="noopener">README.md</a>. '
            f'What remains to verify: <a href="{REPO}/blob/main/audit/BACKLOG.md" rel="noopener">BACKLOG.md</a>. Contribute with your own AI: <a href="../agents/">guide</a>.</p></article>'
            + FILTER_JS)
    ld = graph("en", title, desc, url, modified, "CollectionPage", [("Open Source First", f"{BASE}/en/"), ("Public audit", url)], avail)
    (out / "en" / "audit").mkdir(parents=True, exist_ok=True)
    (out / "en" / "audit" / "index.html").write_text(shell(title, desc, url, 2, body, en, avail, ld), "utf-8")
    pages.append({"loc": url, "lastmod": asof, "priority": "0.7", "freq": "monthly"})

    # One page per jurisdiction
    by_cc = lambda rows, cc: [r for r in rows if r["country_code"] == cc]  # noqa: E731
    for j in juris:
        cc = j["code"]
        jurl = f"{BASE}/en/audit/{cc.lower()}/"
        jt = f"{j['name']}: public audit of digital spending — Open Source First"
        jd = f"{j['identity']['institution']}: mandate, powers, citizen channel, technical capacity and ICT audit precedents ({cc}), from the European public audit observatory."
        flags = "".join(f'<tr><th scope="row">{e(lbl)}</th><td>{flag(j["mandate"].get(k))}</td></tr>' for k, lbl in FLAGS)
        ins = "".join(f'<li>{link(i["website"], i["name"])} <span class="meta">{e(i["level"])} · {e(i["territory"])} · {e(i["source_status"])}</span>'
                      f'<div>{it(i["mandate_note"])}<p><strong>Citizen route:</strong> {em(i["citizen_route"])}</p></div></li>' for i in by_cc(insts, cc))
        srcs = "".join(f'<li>{link(s["url"], s["title"])} <span class="meta">{e(s["kind"])} · registered {e(s["accessed_date"])}'
                       f' · {e((reg.get(s["os1st"]["source_key"]) or {}).get("verification_status", "").replace("_", " "))}{src_check(s)}</span></li>' for s in by_cc(sources, cc))
        jc = by_cc(cases, cc)
        tc = j["technical_capacity"]
        legal = f'<p>Pre-purchase evaluation rules: <a href="../../country/{cc.lower()}/">legal analysis of {e(j["name"])}</a>.</p>' if j["os1st"]["legal_analysis"] else ""
        jb = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../../../">Open Source First</a> › <a href="../">Public audit</a> › {e(j["name"])}</nav>'
              f'<article class="doc audit"><h1>{e(j["name"])}: public audit of digital spending</h1>{notice()}'
              f'<p class="lead">{link(j["identity"]["website"], j["identity"]["institution"])} · {e(j["identity"]["model_label"])}</p>{legal}'
              f'<h2>Mandate</h2><div>{it(j["mandate"]["text"])}</div>'
              f'<div class="tw"><table><caption>ECA 2024 comparison flags ({link(j["mandate"]["matrix_source"], "source")})</caption><tbody>{flags}</tbody></table></div>'
              f'<p class="meta">{em(j["mandate"]["territorial_matrix_note"])}</p>'
              f'<h2>Powers and actions</h2><div>{it(j["powers_and_actions"]["text"])}</div>'
              f'<h2>How a citizen can ask for an audit</h2><div>{it(j["citizen_access"]["citizen_route"])}'
              + (f'<p><strong>Contact details:</strong> {e(j["citizen_access"]["contact_details"])}</p>' if j["citizen_access"].get("contact_details") else "")
              + f'</div><p>Channel: {link(j["citizen_access"]["contact_url"])}' + (f' · directory: {link(j["citizen_access"]["directory_url"])}' if j["citizen_access"].get("directory_url") else "") + '</p>'
              f'<h2>Territorial level</h2><div>{it(j["territorial"]["text"])}</div>'
              + (f'<p>Territorial directory: {link(j["territorial"]["directory"])}</p>' if j["territorial"].get("directory") else "")
              + (f'<ul class="refs">{ins}</ul>' if ins else "")
              + f'<h2>Procurement and pre-market evaluation</h2><div>{it(j["procurement"]["text"])}<p><strong>Pre-market rule ({e(j["procurement"]["premarket_type"].replace("_", " "))}):</strong> {em(j["procurement"]["premarket_legal"])}</p></div>{resolutions_html(j, resolutions)}'
              f'<h2>Technical capacity</h2><p><strong>Status:</strong> {e(tc["status"].replace("_", " "))} — <span>{em(tc["status_note"])}</span></p>'
              f'<div><h3>Declared capacity and structure</h3>{it(tc["declared_and_structure"])}<h3>Activity observed</h3>{it(tc["observed_activity"])}'
              f'<p><strong>EUROSAI ITWG:</strong> {flag(tc["itwg_member"])} — {em(tc["itwg_note"])}</p></div>'
              f'<h2>ICT audit precedents and leads ({len(jc)})</h2>' + ("".join(case_html(a, False) for a in jc) or "<p>None recorded. This is a research gap, not evidence that none exist.</p>")
              + candidates_html(j) + f'<h2>Gaps and next research</h2>{gap_findings_html(j)}<div>{it(j["gaps"]["research_priorities"])}{it(j["gaps"]["data_gaps"])}</div>'
              f'<h2>Sources ({len(by_cc(sources, cc))})</h2><p class="meta">Registered by the original research; not all were read in full.</p><ul class="refs">{srcs}</ul>'
              f'{original_block(j.get("_it", []))}<p class="meta">Data: <a href="{BASE}/api/audit/jurisdictions.json">jurisdictions.json</a> · record <code>audit/data/jurisdictions/{e(cc)}.json</code> · as of {e(j["identity"]["as_of"])}</p></article>')
        ld = graph("en", jt, jd, jurl, modified, "WebPage", [("Open Source First", f"{BASE}/en/"), ("Public audit", url), (j["name"], jurl)], avail)
        (out / "en" / "audit" / cc.lower()).mkdir(parents=True, exist_ok=True)
        (out / "en" / "audit" / cc.lower() / "index.html").write_text(shell(jt, jd, jurl, 3, jb, en, avail, ld), "utf-8")
        pages.append({"loc": jurl, "lastmod": asof, "priority": "0.6", "freq": "monthly"})
    return pages


FILTER_JS = """<script>(()=>{const q=s=>document.querySelector(s),cs=[...document.querySelectorAll('#cases-list .case')];
const vals={};cs.forEach(c=>{for(const k in c.dataset){(vals[k]=vals[k]||new Set()).add(c.dataset[k])}});
const camel=s=>s.replace(/_([a-z])/g,(_,x)=>x.toUpperCase());
q('#f-step').onchange=()=>{const k=camel(q('#f-step').value),v=q('#f-value');v.innerHTML='<option value="">any</option>';
 if(k)[...(vals[k]||[])].sort().forEach(x=>v.add(new Option(x.replace(/_/g,' '),x)));run()};
const run=()=>{const c=q('#f-country').value,s=q('#f-status').value,k=camel(q('#f-step').value),v=q('#f-value').value;let n=0;
 cs.forEach(el=>{const ok=(!c||el.dataset.country===c)&&(!s||el.dataset.status===s)&&(!k||!v||el.dataset[k]===v);el.hidden=!ok;n+=ok});
 q('#f-n').textContent=n+' of '+cs.length};
['#f-country','#f-status','#f-value'].forEach(s=>q(s).onchange=run);run()})()</script>"""
