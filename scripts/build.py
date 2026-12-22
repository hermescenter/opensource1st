#!/usr/bin/env python3
"""Build the Open Source First static site.

Reads ``data.json`` (language-neutral facts), ``i18n/<lang>.json`` (all translatable text) and
``countries/*.json`` (per-jurisdiction legal analyses) and writes into ``_site/``:

* ``<lang>/index.html`` (+ ``index.md``) for every language, and a root landing page / language picker;
* ``en/country/<cc>/`` analysis pages, ``en/changelog/``, ``changelog.atom``, ``en/roadmap/``, ``en/agents/``, ``en/audit/`` (+ ``api/audit/``);
* ``api/countries.json`` and ``api/countries/<cc>.json``, ``data.json``;
* ``sitemap.xml`` (hreflang + images + lastmod), ``robots.txt``, ``llms.txt``, ``llms-full.txt``, IndexNow key file.

Missing keys in a translation fall back to English, so a partial translation never breaks the build.
"""
from __future__ import annotations

import json
import shutil
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from common import BASE, CATALOGUE, CONFIG, DOMAIN, OUT, REPO, ROOT, e, html_to_text, last_modified, merge, rich, table  # noqa: E402
from audit_pages import audit_pages  # noqa: E402
from pages import DOC_PAGES, analysis_page, changelog_page, country_page, cta, doc_page, parse_changelog  # noqa: E402
from seo import atom, dataset_node, graph, head_meta, llms_txt, robots, sitemap  # noqa: E402
from redirects import write_redirects  # noqa: E402


def name_cell(code: str, name: str, m: dict, have: set[str]) -> str:
    """Country name cell; links to the English legal analysis when one exists."""
    if code not in have:
        return f"<span class=cn>{e(name)}</span>"
    return (f'<a class=cn href="../en/country/{code.lower()}/" hreflang="en" lang="en" '
            f'title="{e(m["analysis_link"])}">{e(name)}</a> <span class=an aria-hidden=true>⚖</span>')


def page(lang: str, t: dict, data: dict, langs: dict, avail: list[str], modified: str, have: set[str]) -> str:
    """Render one language edition."""
    refs = dict(data["refs"])
    R = lambda s: rich(s, refs)  # noqa: E731
    s, n, m = t["site"], t["nav"], t["matrix"]
    cat = m["cat"]
    total = len(data["countries"])

    opts = "".join(
        f'<option value="{c}"{" selected" if c == lang else ""}>{e(nm)}</option>' for c, nm in langs.items()
    )
    alt = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}/{c}/">' for c in avail)

    # --- matrix rows (sorted by localised country name)
    rows = []
    for c in sorted(data["countries"], key=lambda c: m["countries"][c["code"]]["name"]):
        ct = m["countries"][c["code"]]
        tags = "".join(f'<span class="tag t{x}" title="{e(cat[x])}">{x}</span>' for x in c["cats"])
        srcs = " ".join(f'<a class="ref" href="#ref-{r}">{r}</a>' for r in c["src"])
        rows.append(
            f'<tr data-cats="{" ".join(c["cats"])}"><th scope=row>{name_cell(c["code"], ct["name"], m, have)} '
            f'<span class=cc>{c["code"]}</span></th><td>{tags}</td><td>{e(ct["force"])}</td>'
            f'<td>{e(ct["req"])}</td><td>{e(ct["evidence"])}</td><td>{srcs}</td></tr>'
        )
    legend = "".join(f'<li><span class="tag t{k}">{k}</span> {e(v)}</li>' for k, v in cat.items())
    catopts = f'<option value="">{e(m["all"])}</option>' + "".join(
        f'<option value="{k}">{k} — {e(v)}</option>' for k, v in cat.items()
    )

    su, eu, mo, me, pl, rs, rf = (t[k] for k in ("summary", "eu", "models", "method", "platform", "research", "refs"))

    models = ""
    for it in mo["items"]:
        flow = ""
        if it.get("flow"):
            flow = '<ol class="flow">' + "".join(f"<li>{e(x)}</li>" for x in it["flow"]) + "</ol>"
        out = f'<p class="out"><strong>{e(mo["output"])}:</strong> {R(it["out"])}</p>' if it.get("out") else ""
        note = f'<p class="note">{R(it["note"])}</p>' if it.get("note") else ""
        models += f'<article class="card"><h3>{e(it["h"])}</h3><p>{R(it["p"])}</p>{flow}{out}{note}</article>'
    smalls = "".join(f'<article class="card sm"><h3>{e(x["h"])}</h3><p>{R(x["p"])}</p></article>' for x in mo["small"])

    weights = "".join(
        f'<div class="bar"><span>{e(a)}</span><span class="b"><i style="width:{w * 4}%"></i></span><b>{w}%</b></div>'
        for a, w in me["weights"]
    )
    checks = "".join(
        f'<label class="chk"><input type="checkbox" data-i="{i}"><span><b>{i + 1}. {e(a)}</b><small>{e(b)}</small></span></label>'
        for i, (a, b, _) in enumerate(me["modules"])
    )
    reflist = "".join(
        f'<li id="ref-{rid}"><span class="rid">{rid}</span><span class="rt">{e(rf["items"][rid][0])}</span>'
        f'<a href="{e(url)}" rel="noopener" target="_blank">{e(rf["items"][rid][1])} ↗</a></li>'
        for rid, url in data["refs"]
    )
    disclaimer = ""  # machine-translation banner removed 2026-12-05 (maintainers' decision after the two-LLM cross-check)
    navl = "".join(f'<a href="#{k}">{e(v)}</a>' for k, v in n.items())
    strings = json.dumps({"count": m["count"], "check": me["check_count"], "cat": cat, "th": [
        m["th_state"], m["th_type"], m["th_force"], m["th_req"], m["th_evidence"], m["th_sources"]]}, ensure_ascii=False)

    url = f"{BASE}/{lang}/"
    ld = graph(lang, s["doc_title"], s["description"], url, modified, "WebPage",
               [("Open Source First", f"{BASE}/"), (f"{s['title']} ({lang})", url)], avail,
               extra=[dataset_node(s["description"], modified, len(have), data["version"])],
               page_extra={"mainEntity": {"@id": f"{BASE}/#dataset"}})
    head = head_meta(lang, s["doc_title"], s["description"], url, avail, ld, md_href="index.md")

    return f"""<!doctype html>
<html lang="{lang}" dir="{t['_meta'].get('dir', 'ltr')}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(s['doc_title'])}</title>
<meta name="description" content="{e(s['description'])}">
<link rel="canonical" href="{BASE}/{lang}/">{alt}
<link rel="alternate" hreflang="x-default" href="{BASE}/">
{head}
<link rel="icon" href="../assets/favicon.svg"><link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<a class="skip" href="#main">{e(s['skip'])}</a>
<header class="top"><div class="wrap row">
<a class="brand" href="./"><span class="logo">OS<sup>1st</sup></span><span>{e(s['title'])}</span></a>
<label class="lang">{e(s['language'])} <select id="lang">{opts}</select></label>
</div><nav class="wrap nav">{navl}</nav></header>
{disclaimer}
<main id="main" class="wrap">
<section class="hero"><p class="kick">{e(t['hero']['kicker'])}</p><h1>{e(t['hero']['title'])}</h1>
<p class="lead">{e(t['hero']['lead'])}</p>
<div class="stats"><div><b>27</b>{e(t['hero']['stat_states'])}</div><div><b>5</b>{e(t['hero']['stat_categories'])}</div>
<div><b>{len(data['refs'])}</b>{e(t['hero']['stat_refs'])}</div><div><b>{len(langs)}</b>{e(t['hero']['stat_langs'])}</div></div>
<p class="meta">{e(s['snapshot'])}: <time>{data['snapshot']}</time> · {e(s['version'])} {data['version']} · {e(s['project'])} · <button class="lnk" onclick="print()">{e(s['print'])}</button></p></section>

<section id="summary"><h2>{e(su['h'])}</h2><p>{R(su['p1'])}</p><p>{R(su['p2'])}</p>
{table([su['th_req'], su['th_what']], [[f"<b>{e(a)}</b>", e(b)] for a, b in su['rows']])}
<p class="note"><strong>{e(su['scope_h'])}</strong> {e(su['scope'])}</p></section>

<section id="eu"><h2>{e(eu['h'])}</h2><h3>{e(eu['dir_h'])}</h3><p>{R(eu['dir_p'])}</p>
{table([eu['th_article'], eu['th_subject'], eu['th_nature']], [[e(a), e(b), e(c)] for a, b, c in eu['articles']])}
<h3>{e(eu['iea_h'])}</h3><p>{R(eu['iea_p'])}</p><h3>{e(eu['policy_h'])}</h3><p>{R(eu['policy_p'])}</p>
<h3>{e(eu['inst_h'])}</h3><p>{R(eu['inst_p'])}</p></section>

<section id="matrix"><h2>{e(m['h'])}</h2><p>{e(m['intro'])}</p><ul class="legend">{legend}</ul>
<div class="tools"><input id="q" type="search" placeholder="{e(m['search'])}" aria-label="{e(m['search'])}">
<select id="cat" aria-label="{e(m['all'])}">{catopts}</select><button id="reset">{e(m['reset'])}</button><button id="csv">{e(m['csv'])}</button>
<span id="cnt" aria-live="polite">{e(m['count'].format(n=total, total=total))}</span></div>
<div class="tw"><table id="mx"><thead><tr><th scope=col>{e(m['th_state'])}</th><th scope=col>{e(m['th_type'])}</th><th scope=col>{e(m['th_force'])}</th>
<th scope=col>{e(m['th_req'])}</th><th scope=col>{e(m['th_evidence'])}</th><th scope=col>{e(m['th_sources'])}</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<p class="note">{e(m['note'])}</p></section>

<section id="models"><h2>{e(mo['h'])}</h2>{models}<div class="grid">{smalls}</div></section>

<section id="method"><h2>{e(me['h'])}</h2><p>{e(me['intro'])}</p>
{table([me['th_module'], me['th_evidence'], me['th_juris']], [[f"<b>{i + 1}. {e(a)}</b>", e(b), e(c)] for i, (a, b, c) in enumerate(me['modules'])])}
<div class="grid2"><div class="card"><h3>{e(me['weights_h'])}</h3>{weights}<p class="note">{e(me['weights_note'])}</p></div>
<div class="card"><h3>{e(me['check_h'])}</h3><p class="small">{e(me['check_note'])}</p>{checks}
<p><span id="ccnt"></span> <button id="creset">{e(me['check_reset'])}</button></p></div></div></section>

<section id="platform"><h2>{e(pl['h'])}</h2><p>{e(pl['intro'])}</p>
{table([pl['th_trad'], pl['th_pre']], [[e(a), f"<b>{e(b)}</b>"] for a, b in pl['rows']])}
<ol class="flow">{''.join(f'<li>{e(x)}</li>' for x in pl['flow'])}</ol>
{table([pl['th_juris'], pl['th_output']], [[e(a), e(b)] for a, b in pl['outputs']])}
<h3>{e(pl['prio_h'])}</h3><p>{e(pl['prio'])}</p><p class="note">{R(pl['safeguards'])}</p></section>

<section id="research"><h2>{e(rs['h'])}</h2><p>{e(rs['intro'])}</p>
<div class="grid2"><div class="card"><h3>{e(rs['cycle_h'])}</h3><ol class="flow">{''.join(f'<li>{e(x)}</li>' for x in rs['cycle'])}</ol></div>
<div class="card"><h3>{e(rs['next_h'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in rs['next'])}</ul></div></div>
<h3>{e(rs['contribute_h'])}</h3><p>{e(rs['contribute'])} <a href="{REPO}">{e(s['contribute'])} ↗</a></p></section>

<section id="audit"><h2>{e(t['audit']['h'])}</h2><p>{e(t['audit']['p'])}</p><p><a class="btn" href="../en/audit/" hreflang="en">{e(t['audit']['link'])} →</a></p></section>

<section id="refs"><h2>{e(rf['h'])}</h2><p>{e(rf['intro'])} <b>{e(rf['count'].format(n=len(data['refs'])))}</b></p>
<ol class="refs">{reflist}</ol><p class="note">{e(rf['verification'])}</p></section>
{cta(t, "../")}
</main>
<footer class="foot"><div class="wrap">{e(s['footer'])} · <a href="{REPO}">GitHub</a> · <a href="../en/changelog/" hreflang="en">{e(t['cta']['changelog'])}</a> · <a href="../en/roadmap/" hreflang="en">Roadmap</a> · <a href="../en/agents/" hreflang="en">{e(t['cta']['agents'])}</a></div></footer>
<script>window.I18N={strings};</script><script src="../assets/app.js"></script>
</body></html>"""



def root_index(langs: dict, avail: list[str], en: dict, data: dict, modified: str, countries: list[dict]) -> str:
    """Landing page and language picker (x-default). Redirects only browsers whose preferred language is a non-English edition."""
    links = "".join(f'<li><a href="{c}/" hreflang="{c}" lang="{c}">{e(langs[c])}</a></li>' for c in avail)
    cl = " · ".join(f'<a href="en/country/{c["code"].lower()}/" hreflang="en">{e(c["name"])}</a>' for c in countries)
    s, h = en["site"], en["hero"]
    af = ROOT / "analyses" / "analyses.json"
    an_list = json.loads(af.read_text("utf-8")) if af.exists() else []
    an_html = ("" if not an_list else "<h2>Analyses</h2><ul>" + "".join(
        f'<li><a href="{x["path"]}" hreflang="{x["lang"]}" lang="{x["lang"]}">{e(x["title"])}</a> <span class="small">({x["lang"]}, {x["date"]})</span></li>' for x in an_list) + "</ul>")
    ld = graph("en", s["doc_title"], s["description"], f"{BASE}/", modified, "WebPage", [("Open Source First", f"{BASE}/")], avail,
               extra=[dataset_node(s["description"], modified, len(countries), data["version"])],
               page_extra={"mainEntity": {"@id": f"{BASE}/#dataset"}})
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}/{c}/">' for c in avail)
    head = head_meta("en", s["doc_title"], s["description"], f"{BASE}/", avail, ld, md_href="index.md")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(s['doc_title'])}</title><meta name="description" content="{e(s['description'])}">
<link rel="canonical" href="{BASE}/">{alts}<link rel="alternate" hreflang="x-default" href="{BASE}/">
{head}
<link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/style.css">
<script>(function(){{var a={json.dumps([c for c in avail if c != "en"])};if(location.hash==='#pick')return;var l=(navigator.languages||[navigator.language||'en']);
var c=(l[0]||'en').slice(0,2).toLowerCase();if(a.indexOf(c)>=0)location.replace(c+'/');}})();</script>
</head><body><main id="main" class="wrap picker"><h1><span class="logo">OS<sup>1st</sup></span> Open Source First</h1>
<p class="lead">{e(s['tagline'])}</p><p>{e(h['lead'])}</p>
<p><a class="btn pri" href="en/">Read in English</a> <a class="btn" href="en/roadmap/">Roadmap</a> <a class="btn" href="en/changelog/">Changelog</a> <a class="btn" href="en/agents/">Contribute with your AI</a> <a class="btn" href="{REPO}" rel="noopener">GitHub</a> <a class="btn" href="{CATALOGUE}" rel="noopener">Software catalogue ↗</a></p>
<h2>Choose your language</h2><ul class="langs">{links}</ul>
<h2>Country analyses (English)</h2><p class="small">{cl}</p>{an_html}
{cta(en, "")}
</main></body></html>"""


def not_found_page(avail: list[str], langs: dict, countries: list[dict]) -> str:
    """404 page (GitHub Pages serves /404.html for any missing path): noindex, absolute links, language and country index."""
    links = " · ".join(f'<a href="{BASE}/{c}/" hreflang="{c}" lang="{c}">{e(langs[c])}</a>' for c in avail)
    cl = " · ".join(f'<a href="{BASE}/en/country/{c["code"].lower()}/">{e(c["name"])}</a>' for c in countries)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found · Open Source First</title><meta name="robots" content="noindex,follow">
<link rel="icon" href="{BASE}/assets/favicon.svg"><link rel="stylesheet" href="{BASE}/assets/style.css">
</head><body><main id="main" class="wrap picker"><h1><span class="logo">OS<sup>1st</sup></span> Page not found</h1>
<p class="lead">This address does not exist (any more). The software catalogue pages moved to the
<a href="{CATALOGUE}">EU Reuse Software Catalogue</a>.</p>
<p><a class="btn pri" href="{BASE}/en/">Open Source First in English</a> <a class="btn" href="{BASE}/">Home</a></p>
<h2>Languages</h2><p class="small">{links}</p><h2>Country analyses (English)</h2><p class="small">{cl}</p>
</main></body></html>"""


def main() -> int:
    """Build every available language, the country pages and all machine-readable files into ``_site``."""
    data = json.loads((ROOT / "data.json").read_text("utf-8"))
    en = json.loads((ROOT / "i18n/en.json").read_text("utf-8"))
    langs = data["languages"]
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    modified = last_modified(data["snapshot"])
    avail = [c for c in langs if (ROOT / f"i18n/{c}.json").exists()]
    for code in langs:
        if code not in avail:
            print(f"skip {code}: no translation yet", file=sys.stderr)

    cdata = {f.stem.upper(): json.loads(f.read_text("utf-8")) for f in sorted((ROOT / "countries").glob("*.json"))}
    have = {c for c in cdata if c != "EU"}
    order = sorted(cdata.values(), key=lambda c: (c["code"] == "EU", c["name"]))
    pages: list[dict] = [{"loc": f"{BASE}/", "lastmod": modified, "priority": "1.0", "alternates": {
        **{c: f"{BASE}/{c}/" for c in avail}, "x-default": f"{BASE}/"}}]
    md_pages: dict[str, str] = {}

    for code in avail:
        t = merge(en, json.loads((ROOT / f"i18n/{code}.json").read_text("utf-8")))
        html = page(code, t, data, {c: langs[c] for c in avail}, avail, modified, have)
        (OUT / code).mkdir(parents=True)
        (OUT / code / "index.html").write_text(html, "utf-8")
        md = f"# {t['site']['doc_title']}\n\nURL: {BASE}/{code}/ · Language: {code} · Updated: {modified}\n\n{html_to_text(html)}\n"
        (OUT / code / "index.md").write_text(md, "utf-8")
        if code == "en":
            md_pages["en"] = md
        pages.append({"loc": f"{BASE}/{code}/", "lastmod": modified, "priority": "1.0" if code == "en" else "0.9", "alternates": {
            **{c: f"{BASE}/{c}/" for c in avail}, "x-default": f"{BASE}/"}})

    api = []
    for c in order:
        lc = c["code"].lower()
        html, title, desc, rec = country_page(c, data, en, avail, modified, order)
        d = OUT / "en" / "country" / lc
        d.mkdir(parents=True)
        (d / "index.html").write_text(html, "utf-8")
        md = f"# {title}\n\nURL: {BASE}/en/country/{lc}/ · Language: en · Last verified: {c['last_verified']} · Status: {c['status']}\n\n{html_to_text(html)}\n"
        (d / "index.md").write_text(md, "utf-8")
        md_pages[c["code"]] = md
        (OUT / "api" / "countries").mkdir(parents=True, exist_ok=True)
        (OUT / "api" / "countries" / f"{lc}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), "utf-8")
        api.append({"code": c["code"], "name": c["name"], "url": f"{BASE}/en/country/{lc}/", "json": f"{BASE}/api/countries/{lc}.json",
                    "categories": c["categories"], "status": c["status"], "confidence": c["confidence"],
                    "last_verified": c["last_verified"], "summary": c["summary"]})
        pages.append({"loc": f"{BASE}/en/country/{lc}/", "lastmod": c["last_verified"], "priority": "0.8"})
    (OUT / "api").mkdir(exist_ok=True)
    (OUT / "api" / "countries.json").write_text(json.dumps(
        {"version": data["version"], "snapshot": data["snapshot"], "license": "CC BY 4.0", "countries": api}, ensure_ascii=False, indent=1), "utf-8")

    extra_analyses = json.loads((ROOT / "analyses" / "analyses.json").read_text("utf-8")) if (ROOT / "analyses" / "analyses.json").exists() else []
    for an in extra_analyses:
        html, aurl = analysis_page(an, avail, modified)
        d = OUT / an["path"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(html, "utf-8")
        shutil.copy(ROOT / "analyses" / an["slug"] / "cover.jpg", d / "cover.jpg")
        (d / "index.md").write_text(f"# {an['title']}\n\nURL: {aurl} · Language: {an['lang']} · Date: {an['date']} · Status: {an['status']}\n\n{html_to_text(html)}\n", "utf-8")
        pages.append({"loc": aurl, "lastmod": an["date"], "priority": "0.7"})

    entries = parse_changelog((ROOT / "research/CHANGELOG.md").read_text("utf-8"), modified)
    (OUT / "en" / "changelog").mkdir(parents=True)
    chtml, _, _ = changelog_page(entries, en, data, avail, modified)
    (OUT / "en" / "changelog" / "index.html").write_text(chtml, "utf-8")
    (OUT / "en" / "changelog" / "index.md").write_text(
        "# Changelog — Open Source First\n\n" + "\n\n".join(f"## {x['title']}\n\n" + html_to_text(x["html"]) for x in entries) + "\n", "utf-8")
    (OUT / "changelog.atom").write_text(atom(entries, modified), "utf-8")
    pages.append({"loc": f"{BASE}/en/changelog/", "lastmod": entries[0]["date"] if entries else modified, "priority": "0.5", "freq": "weekly"})
    for src, (path, *_rest) in DOC_PAGES.items():  # roadmap and agent guide (#20)
        dhtml, durl, dmd = doc_page(src, en, avail, modified)
        (OUT / path).mkdir(parents=True, exist_ok=True)
        (OUT / path / "index.html").write_text(dhtml, "utf-8")
        (OUT / path / "index.md").write_text(dmd, "utf-8")
        pages.append({"loc": durl, "lastmod": modified, "priority": "0.6", "freq": "weekly"})
    pages += audit_pages(OUT, en, avail, modified)  # European public audit observatory (#21)
    write_redirects(OUT)  # catalogue pages moved to the EU Reuse Software Catalogue (2026-12-14)

    (OUT / "index.html").write_text(root_index(langs, avail, en, data, modified, order), "utf-8")
    (OUT / "index.md").write_text(md_pages["en"], "utf-8")
    (OUT / "404.html").write_text(not_found_page(avail, langs, order), "utf-8")
    if CONFIG.get("indexnow_key"):
        (OUT / f"{CONFIG['indexnow_key']}.txt").write_text(CONFIG["indexnow_key"] + "\n")
    if DOMAIN:
        (OUT / "CNAME").write_text(DOMAIN + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")
    (OUT / "sitemap.xml").write_text(sitemap(pages), "utf-8")
    (OUT / "robots.txt").write_text(robots(), "utf-8")
    (OUT / "llms.txt").write_text(llms_txt(en, data, langs, avail, modified, order, bool(CONFIG.get("telegram_url")), extra_analyses), "utf-8")
    full = [f"# {en['site']['doc_title']}\n\nSource: {BASE}/en/ · Snapshot {data['snapshot']} · v{data['version']} · License CC BY 4.0 · Publisher: Hermes Center\n\n"
            + html_to_text((OUT / "en" / "index.html").read_text("utf-8"))]
    full += [f"\n\n---\n\n{md_pages[c['code']]}" for c in order]
    (OUT / "llms-full.txt").write_text("".join(full) + "\n", "utf-8")
    print(f"built {len(avail)} languages + {len(order)} country analyses: {' '.join(avail)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
