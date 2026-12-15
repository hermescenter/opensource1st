#!/usr/bin/env python3
"""Social preview images, one per site language and one per country page (issue #18).

Journal house style (outreach/editorial/figures/STYLE.md): warm paper, serif type, a hex map of the Member States
coloured and hatched by category (countries/*.json), the language's own country or countries outlined. Every text
comes from the reviewed i18n strings, so nothing here needs translating.

    python3 scripts/og/og_langs.py            # writes assets/og/<lang>.jpg and assets/og/country-<cc>.jpg
    python3 scripts/og/og_langs.py --only it,el --keep-html
Needs google-chrome and ImageMagick `convert`.
"""
from __future__ import annotations

import argparse, html, json, math, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "og"
GRID = {"SE": (4, 0), "FI": (5, 0), "IE": (0, 1), "DK": (3, 1), "EE": (5, 1), "NL": (2, 2), "DE": (3, 2), "PL": (4, 2),
        "LV": (5, 2), "BE": (1, 3), "LU": (2, 3), "CZ": (3, 3), "SK": (4, 3), "LT": (5, 3), "FR": (1, 4), "AT": (3, 4),
        "HU": (4, 4), "RO": (5, 4), "PT": (0, 5), "ES": (1, 5), "IT": (2, 5), "SI": (3, 5), "HR": (4, 5), "BG": (5, 5),
        "MT": (2, 6), "GR": (5, 6), "CY": (6, 6)}
HOME = {"bg": ["BG"], "cs": ["CZ"], "da": ["DK"], "de": ["DE", "AT", "LU"], "el": ["GR", "CY"], "en": [], "es": ["ES"],
        "et": ["EE"], "fi": ["FI"], "fr": ["FR", "BE", "LU"], "ga": ["IE"], "hr": ["HR"], "hu": ["HU"], "it": ["IT"],
        "lt": ["LT"], "lv": ["LV"], "mt": ["MT"], "nl": ["NL", "BE"], "pl": ["PL"], "pt": ["PT"], "ro": ["RO"], "sk": ["SK"],
        "sl": ["SI"], "sv": ["SE", "FI"]}
ORDER = ["A", "C", "B", "D", "E"]
PAPER, INK, MUTED, RULE = "#F6F2EA", "#22201C", "#5F5A52", "#B9B2A6"
FILL = {"A": "#1F3A5F", "C": "#B7792A", "B": "#5E7F5A", "D": "#8A4B66", "E": "#D9D3C7"}
FONT = '"C059","Bitstream Charter","Nimbus Roman","DejaVu Serif",serif'
e = html.escape


def categories() -> tuple[dict, dict]:
    cat, rec = {}, {}
    for f in sorted((ROOT / "countries").glob("*.json")):
        c = json.loads(f.read_text("utf-8"))
        rec[c["code"]] = c
        if c["code"] in GRID:
            cat[c["code"]] = next(k for k in ORDER if k in c["categories"] or k == "E")
    return cat, rec


def hexmap(cat: dict, home: list[str], r: float = 37.0) -> str:
    """Pointy-top hex tiles; hatching patterns as the second channel next to colour."""
    w3 = math.sqrt(3) * r
    pts = lambda x, y, rr: " ".join(f"{x + rr * math.sin(k * math.pi / 3):.1f},{y - rr * math.cos(k * math.pi / 3):.1f}" for k in range(6))
    defs = ('<defs>'
            f'<pattern id="hC" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{FILL["C"]}"/><line x1="0" y1="0" x2="0" y2="7" stroke="{PAPER}" stroke-width="1.3" opacity=".55"/></pattern>'
            f'<pattern id="hB" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="{FILL["B"]}"/><circle cx="3" cy="3" r="1" fill="{PAPER}" opacity=".55"/></pattern>'
            f'<pattern id="hD" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{FILL["D"]}"/><path d="M0 3.5H7M3.5 0V7" stroke="{PAPER}" stroke-width="1" opacity=".5"/></pattern>'
            '</defs>')
    paint = {"A": FILL["A"], "B": "url(#hB)", "C": "url(#hC)", "D": "url(#hD)", "E": FILL["E"]}
    tiles, rings = [], []
    for cc, (col, row) in GRID.items():
        x = col * w3 + (row % 2) * w3 / 2 + w3 / 2 + 8
        y = row * 1.5 * r + r + 8
        k = cat.get(cc, "E")
        tiles.append(f'<polygon points="{pts(x, y, r * .96)}" fill="{paint[k]}" stroke="{PAPER}" stroke-width="2"/>')
        col_txt = INK if k == "E" else PAPER
        bold = ' font-weight="700"' if cc in home else ""
        tiles.append(f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-size="17" fill="{col_txt}"{bold}>{cc}</text>')
        if cc in home:
            rings.append(f'<polygon points="{pts(x, y, r * 1.06)}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
    W, H = 7 * w3 + 16, 6 * 1.5 * r + 2 * r + 16
    return f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" font-family=\'{FONT}\'>{defs}{"".join(tiles)}{"".join(rings)}</svg>'


def legend(lab: dict) -> str:
    sw = {"A": FILL["A"], "C": f"repeating-linear-gradient(45deg,{FILL['C']} 0 4px,#cfa067 4px 5.5px)",
          "B": f"radial-gradient(circle,#a9bba6 1px,{FILL['B']} 1.3px) 0 0/6px 6px", "D": f"repeating-linear-gradient(45deg,{FILL['D']} 0 4px,#b98aa0 4px 5px)",
          "E": FILL["E"]}
    return "".join(f'<li><i style="background:{sw[k]}"></i>{e(lab[k])}</li>' for k in ["A", "C", "B", "D"])


CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1200px;height:630px;overflow:hidden}}
body{{background:{PAPER};color:{INK};font-family:{FONT};position:relative}}
.frame{{position:absolute;inset:22px;border:1.5px solid {INK}}}.frame:after{{content:"";position:absolute;inset:5px;border:.8px solid {RULE}}}
.l{{position:absolute;left:66px;top:58px;width:610px;bottom:84px;display:flex;flex-direction:column;overflow:hidden}}
.mast{{font-size:21px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;display:flex;gap:14px;align-items:baseline}}
.mast span{{font-weight:400;letter-spacing:.08em;color:{MUTED};font-size:17px;text-transform:none;font-style:italic}}
.rule{{height:0;border-top:2.2px solid {INK};border-bottom:.8px solid {INK};padding-top:3px;margin:16px 0 26px}}
h1{{font-weight:700;line-height:1.08;letter-spacing:-.005em;text-wrap:balance}}
.k{{margin-top:22px;font-style:italic;font-size:23px;color:{MUTED};line-height:1.3;text-wrap:balance}}
ul{{list-style:none;margin-top:auto;padding-top:16px;font-size:18px;line-height:1.42;color:{INK}}}li{{display:flex;align-items:center;gap:11px}}
li i{{display:inline-block;width:20px;height:14px;flex:none}}
.ins{{margin-top:20px;border-top:.8px solid {RULE};padding-top:12px;font-size:19px;line-height:1.35}}.ins p{{margin-bottom:6px}}
.foot{{position:absolute;left:66px;right:66px;bottom:38px;font-size:16.5px;color:{MUTED};display:flex;justify-content:space-between;letter-spacing:.03em}}
.foot b{{color:{INK};font-weight:700}}
.map{{position:absolute;right:58px;top:70px}}"""


def page(lang: str, title: str, kicker: str, lab: dict, cat: dict, home: list[str], foot_l: str, foot_r: str, size: int,
         extra: str = "") -> str:
    kicker = "<br>".join(e(p) for p in kicker.split(" · "))  # never start a line with the separator
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{CSS}h1{{font-size:{size}px}}</style></head><body>'
            f'<div class="frame"></div><div class="l"><div class="mast">Open Source First<span>opensource1st.eu</span></div><div class="rule"></div>'
            f'<h1>{e(title)}</h1><p class="k">{kicker}</p>{extra}<ul>{legend(lab)}</ul></div>'
            f'<div class="map">{hexmap(cat, home)}</div><div class="foot"><span>{foot_l}</span><span>{foot_r}</span></div>'
            '<script>(()=>{const l=document.querySelector(".l"),h=document.querySelector("h1");let z=parseFloat(getComputedStyle(h).fontSize);'
            'while(l.scrollHeight>l.clientHeight&&z>30){z-=2;h.style.fontSize=z+"px"}})()</script></body></html>')


def fit(title: str) -> int:
    n = len(title)
    return 58 if n <= 56 else 50 if n <= 64 else 46 if n <= 90 else 42


def render(chrome: str, src: Path, dst: Path) -> None:
    png = src.with_suffix(".png")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1200,630", f"--screenshot={png}", f"file://{src}"], check=True, capture_output=True)
    subprocess.run(["convert", str(png), "-strip", "-quality", "86", "-sampling-factor", "4:2:0", str(dst)], check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--keep-html", action="store_true")
    a = ap.parse_args()
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or sys.exit("needs google-chrome")
    cat, rec = categories()
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    only = set(filter(None, a.only.split(",")))
    jobs = []
    en = json.loads((ROOT / "i18n" / "en.json").read_text("utf-8"))
    for f in sorted((ROOT / "i18n").glob("*.json")):
        lang = f.stem
        if only and lang not in only:
            continue
        d = json.loads(f.read_text("utf-8"))
        s, h, m = d["site"], d["hero"], d["matrix"]
        foot_r = f'<b>27</b> {e(h["stat_states"])} · <b>{len(HOME)}</b> {e(h["stat_langs"])}'
        jobs.append((page(lang, s["tagline"], h["kicker"], m["cat"], cat, HOME.get(lang, []), "Hermes Center for Transparency and Digital Human Rights",
                          foot_r, fit(s["tagline"])), OUT / f"{lang}.jpg"))
    if not only or "country" in only:
        for cc, c in rec.items():
            labs = [en["matrix"]["cat"][k] for k in ORDER if k in c["categories"]] or [en["matrix"]["cat"]["E"]]
            kick = " · ".join(labs)
            short = lambda t: t if len(t) <= 66 else t[:63].rsplit(" ", 1)[0] + "…"
            extra = '<div class="ins">' + "".join(f"<p>{e(short(i['title']))}</p>" for i in c.get("instruments", [])[:2]) + "</div>"
            jobs.append((page("en", c["name"].split(" (")[0], kick, en["matrix"]["cat"], cat, [cc] if cc in GRID else [],
                              "Country analysis · Hermes Center", f'verified {e(str(c.get("last_verified", "")))}', 76, extra),
                         OUT / f"country-{cc.lower()}.jpg"))
    for i, (doc, dst) in enumerate(jobs):
        src = tmp / f"{dst.stem}.html"
        src.write_text(doc, "utf-8")
        render(chrome, src, dst)
    print(f"wrote {len(jobs)} images to {OUT.relative_to(ROOT)}" + (f" (html in {tmp})" if a.keep_html else ""))
    if not a.keep_html:
        shutil.rmtree(tmp)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
