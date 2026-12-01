#!/usr/bin/env python3
"""Build the Open Source First static site.

Reads ``data.json`` (language-neutral facts) and ``i18n/<lang>.json`` (all
translatable text), and writes ``_site/<lang>/index.html`` for every
language plus a root language picker, assets, CNAME and sitemap.
Missing keys in a translation fall back to English, so a partial
translation never breaks the build.
"""
from __future__ import annotations

import html
import json
import re
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
# Custom domain (e.g. opensource1st.hermescenter.org): set OS1ST_DOMAIN once DNS is in place.
DOMAIN = os.environ.get("OS1ST_DOMAIN", "").strip()
BASE = f"https://{DOMAIN}" if DOMAIN else "https://hermescenter.github.io/opensource1st"
REPO = "https://github.com/hermescenter/opensource1st"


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


def page(lang: str, t: dict, data: dict, langs: dict) -> str:
    """Render one language edition."""
    refs = dict(data["refs"])
    R = lambda s: rich(s, refs)  # noqa: E731
    s, n, m = t["site"], t["nav"], t["matrix"]
    cat = m["cat"]
    total = len(data["countries"])

    opts = "".join(
        f'<option value="{c}"{" selected" if c == lang else ""}>{e(nm)}</option>' for c, nm in langs.items()
    )
    alt = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}/{c}/">' for c in langs)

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
<link rel="alternate" hreflang="x-default" href="{BASE}/en/">
<meta property="og:title" content="{e(s['doc_title'])}"><meta property="og:description" content="{e(s['description'])}">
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


def root_index(langs: dict, avail: list[str]) -> str:
    """Language picker that auto-redirects to the browser's preferred language."""
    links = "".join(f'<li><a href="{c}/" hreflang="{c}" lang="{c}">{e(langs[c])}</a></li>' for c in avail)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Open Source First</title><link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/style.css">
<script>(function(){{var a={json.dumps(avail)};if(location.hash==='#pick')return;var l=(navigator.languages||[navigator.language||'en']);
for(var i=0;i<l.length;i++){{var c=(l[i]||'').slice(0,2).toLowerCase();if(a.indexOf(c)>=0){{location.replace(c+'/');return}}}}location.replace('en/');}})();</script>
</head><body><main class="wrap picker"><h1><span class="logo">OS<sup>1st</sup></span> Open Source First</h1>
<p>Pre-market software evaluation in European public procurement — choose your language:</p><ul class="langs">{links}</ul></main></body></html>"""


def main() -> int:
    """Build every available language into ``_site``."""
    data = json.loads((ROOT / "data.json").read_text("utf-8"))
    en = json.loads((ROOT / "i18n/en.json").read_text("utf-8"))
    langs = data["languages"]
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    avail = []
    for code in langs:
        f = ROOT / f"i18n/{code}.json"
        if not f.exists():
            print(f"skip {code}: no translation yet", file=sys.stderr)
            continue
        t = merge(en, json.loads(f.read_text("utf-8")))
        (OUT / code).mkdir(parents=True)
        (OUT / code / "index.html").write_text(page(code, t, data, {c: langs[c] for c in langs}), "utf-8")
        avail.append(code)
    (OUT / "index.html").write_text(root_index(langs, avail), "utf-8")
    if DOMAIN:
        (OUT / "CNAME").write_text(DOMAIN + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")
    sm = "".join(f"<url><loc>{BASE}/{c}/</loc></url>" for c in avail)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    print(f"built {len(avail)} languages: {' '.join(avail)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
