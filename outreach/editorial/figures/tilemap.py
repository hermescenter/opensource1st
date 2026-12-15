#!/usr/bin/env python3
"""Hexagon tile map of the EU Member States by character of the pre-purchase software evaluation rule (issue #14).

House style for Open Source First figures (outreach/editorial/figures/STYLE.md): print-journal look, warm paper
background, serif type, hexagon tiles, hatching as a second channel next to colour (readable in greyscale and by
colour-blind readers), direct annotation of the venue's country, no legend box, no gradients, no icons.

Data: countries/*.json (categories A–E). Categories overlap: each tile takes the first that applies in the order
A, C, B, D, E, and the caption says so.

    PY=/home/ubuntu/.local/share/osservatorio-bot/venv/bin/python   # has matplotlib
    $PY outreach/editorial/figures/tilemap.py --highlight IT --note "art. 68 CAD" --labels labels-it.json --out /path/fig
labels JSON (optional): {"title","subtitle","A","B","C","D","E","source","note_prefix"}
"""
from __future__ import annotations

import argparse
import glob
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import patheffects  # noqa: E402
from matplotlib.patches import RegularPolygon  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
GRID = {"SE": (4, 0), "FI": (5, 0), "IE": (0, 1), "DK": (3, 1), "EE": (5, 1), "NL": (2, 2), "DE": (3, 2), "PL": (4, 2),
        "LV": (5, 2), "BE": (1, 3), "LU": (2, 3), "CZ": (3, 3), "SK": (4, 3), "LT": (5, 3), "FR": (1, 4), "AT": (3, 4),
        "HU": (4, 4), "RO": (5, 4), "PT": (0, 5), "ES": (1, 5), "IT": (2, 5), "SI": (3, 5), "HR": (4, 5), "BG": (5, 5),
        "MT": (2, 6), "GR": (5, 6), "CY": (6, 6)}
ORDER = ["A", "C", "B", "D", "E"]
PAPER, INK, RULE = "#F6F2EA", "#22201C", "#B9B2A6"
FILL = {"A": "#1F3A5F", "C": "#B7792A", "B": "#5E7F5A", "D": "#8A4B66", "E": "#D9D3C7"}
HATCH = {"A": "", "C": "////", "B": "....", "D": "xxx", "E": ""}
TEXT_ON = {"A": PAPER, "C": PAPER, "B": PAPER, "D": PAPER, "E": INK}
EN = {"title": "Who must look before buying software?",
      "subtitle": "Character of the rules on evaluating existing, reusable and open-source software before a public purchase",
      "A": "software-specific evaluation or reuse duty", "C": "approval by an ICT governance body",
      "B": "general needs or market analysis", "D": "open-source, standards or interoperability rule",
      "E": "no equivalent identified (research gap, not proof of absence)",
      "source": "Open Source First, opensource1st.eu, CC BY 4.0. Data verified up to {date}. Categories overlap: each country "
                "shows the first that applies in the order of the key.", "note_prefix": ""}
SERIF = ["C059", "Bitstream Charter", "Nimbus Roman", "DejaVu Serif"]


def centre(col: int, row: int) -> tuple[float, float]:
    r = 1.0
    return col * math.sqrt(3) * r + (row % 2) * math.sqrt(3) / 2 * r, -row * 1.5 * r


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--highlight", default="")
    ap.add_argument("--note", default="", help="short annotation for the highlighted country (e.g. 'art. 68 CAD')")
    ap.add_argument("--labels")
    ap.add_argument("--out", required=True, help="output path without extension")
    a = ap.parse_args()
    lab = {**EN, **(json.loads(Path(a.labels).read_text("utf-8")) if a.labels else {})}
    plt.rcParams.update({"font.family": "serif", "font.serif": SERIF, "hatch.color": PAPER, "hatch.linewidth": .6})
    cat, dates = {}, []
    for f in glob.glob(str(ROOT / "countries" / "*.json")):
        c = json.loads(Path(f).read_text("utf-8"))
        if c["code"] in GRID:
            cat[c["code"]] = next(k for k in ORDER if k in c["categories"] or k == "E")
            dates.append(str(c.get("last_verified", "")))
    fig = plt.figure(figsize=(8.4, 7.6), dpi=220, facecolor=PAPER)
    ax = fig.add_axes([0.03, 0.11, 0.62, 0.74], facecolor=PAPER)
    hl = a.highlight.upper()
    for cc, (col, row) in GRID.items():
        x, y = centre(col, row)
        k = cat.get(cc, "E")
        ax.add_patch(RegularPolygon((x, y), 6, radius=.97, orientation=0, fc=FILL[k], ec=PAPER, lw=1.6, hatch=HATCH[k]))
        if cc == hl:
            ax.add_patch(RegularPolygon((x, y), 6, radius=1.07, orientation=0, fc="none", ec=INK, lw=2.4))
        ax.text(x, y - .05, cc, ha="center", va="center", fontsize=11.5, color=TEXT_ON[k],
                fontweight="bold" if cc == hl else "normal",
                path_effects=[patheffects.withStroke(linewidth=3.2, foreground=FILL[k])])
    if hl in GRID and a.note:
        x, y = centre(*GRID[hl])
        ax.annotate(f"{lab['note_prefix']}{a.note}", xy=(x + .55, y - .9), xytext=(x + 1.05, y - 3.0), fontsize=10,
                    fontstyle="italic", color=INK, ha="left", va="top",
                    arrowprops=dict(arrowstyle="-", color=INK, lw=.7, shrinkA=2, shrinkB=0,
                                    connectionstyle="arc3,rad=0"))
    ax.set_xlim(-1.4, 12.6)
    ax.set_ylim(-11.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    # title block, hairline rule, key as a list with swatches (no boxed legend)
    fig.text(.03, .955, lab["title"], fontsize=17, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(.03, .905, lab["subtitle"], fontsize=10, fontstyle="italic", color="#4A4640", ha="left", va="top", wrap=True)
    fig.add_artist(plt.Line2D([.03, .97], [.865, .865], color=RULE, lw=.8))
    kx, ky = .66, .78
    for i, k in enumerate(ORDER):
        y = ky - i * .085
        sw = fig.add_axes([kx, y - .018, .036, .036], facecolor=PAPER)
        sw.add_patch(RegularPolygon((.5, .5), 6, radius=.5, fc=FILL[k], ec=PAPER, hatch=HATCH[k]))
        sw.set_xlim(0, 1), sw.set_ylim(0, 1), sw.set_aspect("equal"), sw.axis("off")
        fig.text(kx + .05, y, f"{k}", fontsize=10, fontweight="bold", color=INK, va="center")
        fig.text(kx + .075, y, lab[k], fontsize=9.2, color=INK, va="center", wrap=True)
    fig.add_artist(plt.Line2D([.03, .97], [.085, .085], color=RULE, lw=.8))
    fig.text(.03, .07, lab["source"].format(date=max(dates)), fontsize=7.6, color="#5B564E", ha="left", va="top", wrap=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    for ext in ("svg", "png"):
        fig.savefig(f"{a.out}.{ext}", facecolor=PAPER)
    print(f"{a.out}.svg/.png", {k: sorted(c for c, v in cat.items() if v == k) for k in ORDER})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
