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
}
FLAGS = [("jurisdictional_function", "General jurisdictional function"), ("ex_ante_audit", "Ex-ante (preventive) audit"),
         ("parliamentary_oversight_structure", "Parliamentary oversight structure"), ("national_sai_central", "National SAI audits central government"),
         ("national_sai_regional", "… regional level"), ("national_sai_local", "… local level"), ("national_sai_municipalities", "… municipalities")]


BENCH_NAMES = {"UK": "United Kingdom", "CH": "Switzerland", "NO": "Norway", "IS": "Iceland", "EU": "European Union"}


def en_names() -> dict[str, str]:
    """English display names: the legal analysis' names, then the benchmarks. The imported Italian name stays in the data."""
    names = {f.stem.upper(): json.loads(f.read_text("utf-8"))["name"] for f in (ROOT / "countries").glob("*.json")}
    return {**BENCH_NAMES, **names}


def rj(name: str) -> list[dict]:
    return [json.loads(x) for x in (DATA / name).read_text("utf-8").splitlines() if x.strip()]


def it(text: object) -> str:
    """Escape Italian research text and make its URLs clickable."""
    if text is None:
        return '<span class="na">not verified / not specified</span>'
    s = html.escape(str(text), quote=False)
    s = URL_RE.sub(lambda m: f'<a href="{m.group(0).rstrip(".,;)")}" rel="noopener">{m.group(0)}</a>', s)
    return "".join(f"<p>{p}</p>" for p in s.split("\n\n") if p.strip())


def flag(v: object) -> str:
    return {True: "yes", False: "no", None: '<span class="na">not verified</span>'}.get(v, e(str(v)))


def link(url: str | None, label: str | None = None) -> str:
    return f'<a href="{e(url)}" rel="noopener">{e(label or url)}</a>' if url else '<span class="na">—</span>'


def notice() -> str:
    return ('<aside class="note" role="note"><strong>Imported research, under review.</strong> A desk-research knowledge base (snapshot 2026-12-22), '
            'integrated in <a href="' + REPO + '/issues/21" rel="noopener">#21</a>. The research notes are in Italian; source titles are in their original '
            'languages. Not legal advice, not a formal audit, not a finding of loss. References are leads until the primary text is read, and the absence '
            'of a case is not evidence of absence. Nothing here implies that the use of proprietary or foreign software was inefficient or unlawful.</aside>')


def case_html(a: dict, show_country: bool = True) -> str:
    lad = a["os1st"]["evidence_ladder"]
    chips = "".join(f'<li title="{e(lad[k]["basis"])}"><span>{e(lbl)}</span> {e(VALUE_LABEL.get(lad[k]["value"], lad[k]["value"]))}</li>' for k, lbl, _ in LADDER)
    attrs = " ".join(f'data-{k.replace("_", "-")}="{e(lad[k]["value"])}"' for k, _, _ in LADDER)
    cc = f'<a href="../audit/{a["country_code"].lower()}/">{e(a["country_code"])}</a> · ' if show_country else ""
    return (f'<article class="case" id="{e(a["id"])}" data-country="{e(a["country_code"])}" data-status="{e(a["source_status"])}" {attrs}>'
            f'<h3><a href="{e(a["url"])}" rel="noopener" lang="und">{e(a["title"])}</a></h3>'
            f'<p class="meta">{cc}{e(a["body"])} · {e(a["year"] or "year not given")} · {e(a["source_status"].replace("_", " "))}</p>'
            f'<div lang="it">{it(a["summary"])}'
            + (f'<p><strong>Open source:</strong> {e(a["oss_evidence"])}</p>' if a.get("oss_evidence") else "")
            + (f'<p><strong>Pre-market:</strong> {e(a["premarket_evidence"])}</p>' if a.get("premarket_evidence") else "")
            + f'<p class="meta">{e(a["evidence_note"])}</p></div><ul class="ladder">{chips}</ul></article>')


def write_api(out: Path) -> None:
    d = out / "api" / "audit"
    d.mkdir(parents=True, exist_ok=True)
    (d / "meta.json").write_text((DATA / "meta.json").read_text("utf-8"), "utf-8")
    juris = [json.loads(f.read_text("utf-8")) for f in sorted((DATA / "jurisdictions").glob("*.json"))]
    (d / "jurisdictions.json").write_text(json.dumps(juris, ensure_ascii=False), "utf-8")
    for name in ("institutions", "audit_cases", "sources", "research", "rechecks", "source_registry", "source_links", "backlog"):
        (d / f"{name}.json").write_text(json.dumps(rj(f"{name}.jsonl"), ensure_ascii=False), "utf-8")
    (d / "methodology.json").write_text((DATA / "methodology.json").read_text("utf-8"), "utf-8")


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
    reg = {r["source_key"]: r for r in rj("source_registry.jsonl")}
    method = json.loads((DATA / "methodology.json").read_text("utf-8"))
    write_api(out)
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
    counts = {k: Counter(a["os1st"]["evidence_ladder"][k]["value"] for a in cases) for k, _, _ in LADDER}
    legend = "".join(f'<tr><th scope="row">{e(lbl)}</th><td>{e(why)}</td><td>' + ", ".join(f"{e(VALUE_LABEL.get(v, v))}: {n}" for v, n in counts[k].most_common())
                     + "</td></tr>" for k, lbl, why in LADDER)
    opts_c = "".join(f'<option value="{e(j["code"])}">{e(j["name"])}</option>' for j in juris)
    opts_s = "".join(f'<option value="{k}">{e(lbl)}</option>' for k, lbl, _ in LADDER)
    featured = sorted(cases, key=lambda a: (not a["featured"], a["featured_rank"], a["country_code"], -(a["year"] or 0)))
    res = "".join(f'<li><a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a> <span class="meta">{e(r["kind"])} · {e(r["year"] or "")}</span>'
                  f'<div lang="it">{it(r["summary"])}</div></li>' for r in research)
    meth = "".join(f'<h3>{e(s["title"])}</h3><div lang="it">{it(s.get("text"))}<ul>' + "".join(f"<li>{it(x)}</li>" for x in s.get("items", [])) + "</ul></div>"
                   for s in method.get("sections", []))
    checklist = method.get("technical_checklist")
    if checklist:
        meth += '<h3>Technical checklist for comparing alternatives</h3><div lang="it"><ul>' + "".join(
            f"<li><strong>{e(x.get('title', ''))}</strong> {e(x.get('text', ''))}</li>" if isinstance(x, dict) else f"<li>{it(x)}</li>" for x in checklist) + "</ul></div>"
    rc = "".join(f'<li><a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a> <span class="meta">{e(r["issuer"])} · re-read {e(r["retrieval_date"])} · {e(r["locator"])}</span>'
                 f'<div lang="it">{it(r["evidence"])}<p><strong>Qualification:</strong> {e(r["qualification"])}</p></div></li>' for r in rechecks)
    body = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Open Source First</a> › Public audit</nav>'
            f'<article class="doc audit"><h1>Public audit of digital spending in Europe</h1>'
            f'<p class="lead">Which independent body can check whether a public administration spent more than necessary on proprietary products or IT services, '
            f'and recommend or order a correction? {len(juris)} jurisdictions (EU-27, the EU institutions and four benchmarks: UK, Switzerland, Norway, Iceland), '
            f'{len(insts)} audit institutions and territorial bodies, {len(cases)} ICT audit precedents and leads, {len(reg)} registered sources. Snapshot {e(asof)}.</p>'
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
                      f'<div lang="it">{it(i["mandate_note"])}<p><strong>Citizen route:</strong> {e(i["citizen_route"])}</p></div></li>' for i in by_cc(insts, cc))
        srcs = "".join(f'<li>{link(s["url"], s["title"])} <span class="meta">{e(s["kind"])} · registered {e(s["accessed_date"])}'
                       f' · {e((reg.get(s["os1st"]["source_key"]) or {}).get("verification_status", "").replace("_", " "))}</span></li>' for s in by_cc(sources, cc))
        jc = by_cc(cases, cc)
        tc = j["technical_capacity"]
        legal = f'<p>Pre-purchase evaluation rules: <a href="../../country/{cc.lower()}/">legal analysis of {e(j["name"])}</a>.</p>' if j["os1st"]["legal_analysis"] else ""
        jb = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../../../">Open Source First</a> › <a href="../">Public audit</a> › {e(j["name"])}</nav>'
              f'<article class="doc audit"><h1>{e(j["name"])}: public audit of digital spending</h1>{notice()}'
              f'<p class="lead">{link(j["identity"]["website"], j["identity"]["institution"])} · {e(j["identity"]["model_label"])}</p>{legal}'
              f'<h2>Mandate</h2><div lang="it">{it(j["mandate"]["text"])}</div>'
              f'<div class="tw"><table><caption>ECA 2024 comparison flags ({link(j["mandate"]["matrix_source"], "source")})</caption><tbody>{flags}</tbody></table></div>'
              f'<p class="meta" lang="it">{e(j["mandate"]["territorial_matrix_note"])}</p>'
              f'<h2>Powers and actions</h2><div lang="it">{it(j["powers_and_actions"]["text"])}</div>'
              f'<h2>How a citizen can ask for an audit</h2><div lang="it">{it(j["citizen_access"]["citizen_route"])}'
              + (f'<p><strong>Contact details:</strong> {e(j["citizen_access"]["contact_details"])}</p>' if j["citizen_access"].get("contact_details") else "")
              + f'</div><p>Channel: {link(j["citizen_access"]["contact_url"])}' + (f' · directory: {link(j["citizen_access"]["directory_url"])}' if j["citizen_access"].get("directory_url") else "") + '</p>'
              f'<h2>Territorial level</h2><div lang="it">{it(j["territorial"]["text"])}</div>'
              + (f'<p>Territorial directory: {link(j["territorial"]["directory"])}</p>' if j["territorial"].get("directory") else "")
              + (f'<ul class="refs">{ins}</ul>' if ins else "")
              + f'<h2>Procurement and pre-market evaluation</h2><div lang="it">{it(j["procurement"]["text"])}<p><strong>Pre-market rule ({e(j["procurement"]["premarket_type"].replace("_", " "))}):</strong> {e(j["procurement"]["premarket_legal"])}</p></div>'
              f'<h2>Technical capacity</h2><p><strong>Status:</strong> {e(tc["status"].replace("_", " "))} — <span lang="it">{e(tc["status_note"])}</span></p>'
              f'<div lang="it"><h3>Declared capacity and structure</h3>{it(tc["declared_and_structure"])}<h3>Activity observed</h3>{it(tc["observed_activity"])}'
              f'<p><strong>EUROSAI ITWG:</strong> {flag(tc["itwg_member"])} — {e(tc["itwg_note"])}</p></div>'
              f'<h2>ICT audit precedents and leads ({len(jc)})</h2>' + ("".join(case_html(a, False) for a in jc) or "<p>None recorded. This is a research gap, not evidence that none exist.</p>")
              + f'<h2>Gaps and next research</h2><div lang="it">{it(j["gaps"]["research_priorities"])}{it(j["gaps"]["data_gaps"])}</div>'
              f'<h2>Sources ({len(by_cc(sources, cc))})</h2><p class="meta">Registered by the original research; not all were read in full.</p><ul class="refs">{srcs}</ul>'
              f'<p class="meta">Data: <a href="{BASE}/api/audit/jurisdictions.json">jurisdictions.json</a> · record <code>audit/data/jurisdictions/{e(cc)}.json</code> · as of {e(j["identity"]["as_of"])}</p></article>')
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
