#!/usr/bin/env python3
"""Build the Open Source First static site.

Reads ``data.json`` (language-neutral facts) and ``i18n/<lang>.json`` (all
translatable text), and writes ``_site/<lang>/index.html`` for every
language plus a root language picker, assets, optional CNAME, a multilingual
sitemap, robots.txt and llms.txt / llms-full.txt for LLM crawlers.
Missing keys in a translation fall back to English, so a partial
translation never breaks the build.
"""
from __future__ import annotations

import html
import json
import re
import os
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
# Custom domain (e.g. opensource1st.hermescenter.org): set OS1ST_DOMAIN once DNS is in place.
DOMAIN = os.environ.get("OS1ST_DOMAIN", "").strip()
BASE = f"https://{DOMAIN}" if DOMAIN else "https://hermescenter.github.io/opensource1st"
REPO = "https://github.com/hermescenter/opensource1st"
OG_IMAGE = "assets/og-image.jpg"  # 1200x630, rendered by scripts/og/render.sh
PUBLISHER = {"@type": "Organization", "name": "Hermes Center for Transparency and Digital Human Rights",
             "url": "https://www.hermescenter.org/"}
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
LOCALES = {"bg": "bg_BG", "cs": "cs_CZ", "da": "da_DK", "de": "de_DE", "el": "el_GR", "en": "en_GB", "es": "es_ES",
           "et": "et_EE", "fi": "fi_FI", "fr": "fr_FR", "ga": "ga_IE", "hr": "hr_HR", "hu": "hu_HU", "it": "it_IT",
           "lt": "lt_LT", "lv": "lv_LV", "mt": "mt_MT", "nl": "nl_NL", "pl": "pl_PL", "pt": "pt_PT", "ro": "ro_RO",
           "sk": "sk_SK", "sl": "sl_SI", "sv": "sv_SE"}


def last_modified(fallback: str) -> str:
    """Date of the last git commit (YYYY-MM-DD), else ``fallback``."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=ROOT, capture_output=True, text=True, check=True)
        return out.stdout.strip() or fallback
    except (OSError, subprocess.CalledProcessError):
        return fallback


def social(lang: str, title: str, desc: str, url: str, avail: list[str], modified: str, kind: str = "WebPage") -> str:
    """Open Graph / Twitter card / JSON-LD tags for link previews and search engines."""
    img = f"{BASE}/{OG_IMAGE}"
    alt_loc = "".join(f'<meta property="og:locale:alternate" content="{LOCALES[c]}">' for c in avail if c != lang and c in LOCALES)
    ld = {"@context": "https://schema.org", "@type": kind, "name": title, "headline": title, "description": desc,
          "url": url, "inLanguage": lang, "image": img, "dateModified": modified, "license": LICENSE,
          "publisher": PUBLISHER, "author": PUBLISHER, "isAccessibleForFree": True,
          "about": ["Public procurement", "Open-source software", "Software reuse", "European Union law"],
          "isPartOf": {"@type": "WebSite", "name": "Open Source First", "url": f"{BASE}/"}}
    if kind == "WebPage":
        ld["mainEntity"] = {"@type": "Dataset", "name": "Open Source First — EU software pre-procurement legal matrix",
                            "description": desc, "url": url, "license": LICENSE, "creator": PUBLISHER,
                            "spatialCoverage": "European Union",
                            "distribution": {"@type": "DataDownload", "encodingFormat": "application/json",
                                             "contentUrl": f"{BASE}/data.json"}}
    return (f'<meta name="theme-color" content="#1f3a8a">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Open Source First">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:locale" content="{LOCALES.get(lang, lang)}">{alt_loc}'
            f'<meta property="og:image" content="{img}"><meta property="og:image:secure_url" content="{img}">'
            f'<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">'
            f'<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">'
            f'<meta name="twitter:image:alt" content="{e(title)}">'
            f'<link rel="alternate" type="application/json" href="{BASE}/data.json" title="Data (JSON)">'
            f'<link rel="alternate" type="text/plain" href="{BASE}/llms-full.txt" title="Full English text for LLMs">'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>')


def merge(base: dict, over: dict) -> dict:
    """Deep-merge ``over`` onto ``base`` (English fallback for missing keys)."""
    out = dict(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            out[k] = merge(base[k], v)
        else:
            out[k] = v
    return out


def e(s: object) -> str:
    """Escape plain text."""
    return html.escape(str(s), quote=True)


def rich(s: str, refs: dict) -> str:
    """Render trusted inline markup (<strong>/<em>) and turn [XX1] into links."""
    s = re.sub(r"<(?!/?(strong|em)>)", "&lt;", s)
    return re.sub(
        r"\[([A-Z]{2}\d)\]",
        lambda m: f'<a class="ref" href="#ref-{m[1]}">{m[1]}</a>' if m[1] in refs else m[0],
        s,
    )


def table(head: list[str], rows: list[list], cls: str = "") -> str:
    """Render a simple accessible table."""
    th = "".join(f"<th scope=col>{e(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def page(lang: str, t: dict, data: dict, langs: dict, avail: list[str], modified: str) -> str:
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
            f'<tr data-cats="{" ".join(c["cats"])}"><th scope=row><span class=cn>{e(ct["name"])}</span> '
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
    disclaimer = "" if lang == "en" else f'<div class="banner">{e(s["translation_disclaimer"])} <a href="../en/">English</a></div>'
    navl = "".join(f'<a href="#{k}">{e(v)}</a>' for k, v in n.items())
    strings = json.dumps({"count": m["count"], "check": me["check_count"], "cat": cat, "th": [
        m["th_state"], m["th_type"], m["th_force"], m["th_req"], m["th_evidence"], m["th_sources"]]}, ensure_ascii=False)

    return f"""<!doctype html>
<html lang="{lang}" dir="{t['_meta'].get('dir', 'ltr')}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(s['doc_title'])}</title>
<meta name="description" content="{e(s['description'])}">
<link rel="canonical" href="{BASE}/{lang}/">{alt}
<link rel="alternate" hreflang="x-default" href="{BASE}/">
{social(lang, s['doc_title'], s['description'], f"{BASE}/{lang}/", avail, modified)}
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

<section id="refs"><h2>{e(rf['h'])}</h2><p>{e(rf['intro'])} <b>{e(rf['count'].format(n=len(data['refs'])))}</b></p>
<ol class="refs">{reflist}</ol><p class="note">{e(rf['verification'])}</p></section>
</main>
<footer class="foot"><div class="wrap">{e(s['footer'])} · <a href="{REPO}">GitHub</a></div></footer>
<script>window.I18N={strings};</script><script src="../assets/app.js"></script>
</body></html>"""


def root_index(langs: dict, avail: list[str], en: dict, modified: str) -> str:
    """Language picker that auto-redirects to the browser's preferred language."""
    links = "".join(f'<li><a href="{c}/" hreflang="{c}" lang="{c}">{e(langs[c])}</a></li>' for c in avail)
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}/{c}/">' for c in avail)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(en['site']['doc_title'])}</title><meta name="description" content="{e(en['site']['description'])}">
<link rel="canonical" href="{BASE}/">{alts}<link rel="alternate" hreflang="x-default" href="{BASE}/">
{social("en", en['site']['doc_title'], en['site']['description'], f"{BASE}/", avail, modified, "WebSite")}
<link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/style.css">
<script>(function(){{var a={json.dumps(avail)};if(location.hash==='#pick')return;var l=(navigator.languages||[navigator.language||'en']);
for(var i=0;i<l.length;i++){{var c=(l[i]||'').slice(0,2).toLowerCase();if(a.indexOf(c)>=0){{location.replace(c+'/');return}}}}location.replace('en/');}})();</script>
</head><body><main class="wrap picker"><h1><span class="logo">OS<sup>1st</sup></span> Open Source First</h1>
<p>Pre-market software evaluation in European public procurement — choose your language:</p><ul class="langs">{links}</ul></main></body></html>"""


def sitemap(avail: list[str], modified: str) -> str:
    """XML sitemap with hreflang alternates (Google multilingual format)."""
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{BASE}/{c}/"/>' for c in avail)
    alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>'
    urls = [f"{BASE}/"] + [f"{BASE}/{c}/" for c in avail]
    body = "\n".join(f"<url><loc>{u}</loc><lastmod>{modified}</lastmod><changefreq>monthly</changefreq>"
                      f"<priority>{'1.0' if u.endswith('/en/') else '0.8'}</priority>{alts}</url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{body}\n</urlset>\n')


def llms_txt(en: dict, data: dict, langs: dict, avail: list[str], modified: str) -> str:
    """llms.txt (https://llmstxt.org): concise, link-rich Markdown entry point for language models."""
    s, h = en["site"], en["hero"]
    tr = "\n".join(f"- [{langs[c]}]({BASE}/{c}/)" for c in avail if c != "en")
    return f"""# Open Source First

> {s['description']}

{h['lead']}

Publisher: Hermes Center for Transparency and Digital Human Rights. Research snapshot {data['snapshot']}, version {data['version']}, last updated {modified}. Content CC BY 4.0, code EUPL-1.2. Preliminary legal mapping, not legal advice; primary legal texts in their official languages prevail; "no equivalent identified" is a research gap, not proof of absence.

## Main content

- [Full English text (plain text, best for LLMs)]({BASE}/llms-full.txt): executive summary, EU framework, 27-country legal matrix, national models, methodology, platform proposal, research protocol and all {len(data['refs'])} primary sources
- [English reference edition (HTML)]({BASE}/en/)
- [Structured data (JSON)]({BASE}/data.json): countries, legal category codes A–E, source IDs and official URLs

## Translations

All official EU languages; the English edition is the reference text.

{tr}

## Optional

- [Source repository]({REPO}): research protocol, backlog, changelog; corrections welcome via issues or pull requests
- [Sitemap]({BASE}/sitemap.xml)
"""


class _Text(HTMLParser):
    """Minimal HTML → Markdown-ish text for llms-full.txt (headings, paragraphs, lists, tables, links)."""

    SKIP = {"script", "style", "select", "button", "header", "footer", "nav", "label"}  # void <input> handled separately
    BLOCK = {"p", "div", "section", "li", "h1", "h2", "h3", "h4", "ol", "ul", "table", "br"}

    def __init__(self) -> None:
        super().__init__()
        self.out: list[str] = []
        self.skip = 0
        self.href: str | None = None
        self.cells: list[str] | None = None
        self.header_row = False

    def handle_starttag(self, tag, attrs):  # noqa: D401
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in self.BLOCK:
            self.out.append("\n")
        if tag in ("h1", "h2", "h3", "h4"):
            self.out.append("\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.out.append("- ")
        elif tag == "tr":
            self.cells = []
        elif tag in ("td", "th"):
            if self.cells is not None:
                self.cells.append("")
            self.header_row = tag == "th"
        elif tag == "span" and a.get("class") in ("rid", "rt"):
            self._emit("[" if a["class"] == "rid" else " (")
        elif tag == "a" and a.get("href", "").startswith("http"):
            self.href = a["href"]
            self._emit(" " if self.out and not self.out[-1].endswith((" ", "\n")) else "")
        elif tag in ("strong", "b"):
            self._emit("**")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag == "tr" and self.cells is not None:
            row = "| " + " | ".join(c.strip().replace("\n", " ") for c in self.cells) + " |"
            self.out.append(row + "\n")
            if self.header_row:
                self.out.append("|" + "---|" * len(self.cells) + "\n")
            self.cells = None
        elif tag == "span" and self.out and self.out[-1] and not self.cells:
            last = "".join(self.out[-3:])
            if "[" in last and "]" not in last.rsplit("[", 1)[-1]:
                self._emit("]")
            elif last.rstrip().count("(") > last.rstrip().count(")"):
                self._emit(")")
        elif tag == "a" and self.href:
            self._emit(f" <{self.href}>")
            self.href = None
        elif tag in ("strong", "b"):
            self._emit("** ")
        elif tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self._emit(re.sub(r"\s+", " ", data))

    def _emit(self, txt: str) -> None:
        if self.cells:
            self.cells[-1] += txt
        else:
            self.out.append(txt)


def html_to_text(page_html: str) -> str:
    """Extract the readable main content of a built page as Markdown-ish text."""
    m = re.search(r"<main[^>]*>(.*)</main>", page_html, re.S)
    parser = _Text()
    parser.feed(m[1] if m else page_html)
    txt = "".join(parser.out)
    txt = re.sub(r"[ \t]+\n", "\n", txt)
    txt = re.sub(r"\n[ \t]+", "\n", txt)
    txt = txt.replace("**** ", "").replace("** **", "").replace(" ↗ <", " <")
    txt = re.sub(r"\*\* ([,.;:)])", r"**\1", txt)
    txt = re.sub(r"(?<=\S)  +", " ", txt)
    txt = re.sub(r"\n\n(?=\|)", "\n", txt)
    return re.sub(r"\n{3,}", "\n\n", txt).strip()


def main() -> int:
    """Build every available language into ``_site``."""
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
    for code in avail:
        t = merge(en, json.loads((ROOT / f"i18n/{code}.json").read_text("utf-8")))
        (OUT / code).mkdir(parents=True)
        (OUT / code / "index.html").write_text(page(code, t, data, {c: langs[c] for c in avail}, avail, modified), "utf-8")
    (OUT / "index.html").write_text(root_index(langs, avail, en, modified), "utf-8")
    if DOMAIN:
        (OUT / "CNAME").write_text(DOMAIN + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")
    (OUT / "sitemap.xml").write_text(sitemap(avail, modified), "utf-8")
    (OUT / "robots.txt").write_text(f"# Search engines and AI crawlers are welcome.\nUser-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    full = html_to_text((OUT / "en" / "index.html").read_text("utf-8"))
    (OUT / "llms.txt").write_text(llms_txt(en, data, langs, avail, modified), "utf-8")
    (OUT / "llms-full.txt").write_text(
        f"# {en['site']['doc_title']}\n\nSource: {BASE}/en/ · Snapshot {data['snapshot']} · v{data['version']} · "
        f"License CC BY 4.0 · Publisher: Hermes Center\n\n{full}\n", "utf-8")
    print(f"built {len(avail)} languages: {' '.join(avail)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
