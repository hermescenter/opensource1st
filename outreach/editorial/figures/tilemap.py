#!/usr/bin/env python3
"""Tile map of the EU Member States by character of the pre-purchase software evaluation rule (issue #14).

Built from countries/*.json (categories A–E). Categories overlap: each tile takes the first that applies in the order
A, C, B, D, E, and the caption must say so. Colour-blind-safe Okabe–Ito palette; SVG and PNG output.

    PY=/home/ubuntu/.local/share/osservatorio-bot/venv/bin/python   # has matplotlib
    $PY outreach/editorial/figures/tilemap.py --highlight IT --labels labels-it.json --out /path/fig-it
labels JSON (optional): {"title": "...", "A": "...", "B": "...", "C": "...", "D": "...", "E": "...", "source": "..."}
"""
from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
GRID = {"SE": (4, 0), "FI": (5, 0), "IE": (0, 1), "DK": (3, 1), "EE": (5, 1), "NL": (2, 2), "DE": (3, 2), "PL": (4, 2),
        "LV": (5, 2), "BE": (1, 3), "LU": (2, 3), "CZ": (3, 3), "SK": (4, 3), "LT": (5, 3), "FR": (1, 4), "AT": (3, 4),
        "HU": (4, 4), "RO": (5, 4), "PT": (0, 5), "ES": (1, 5), "IT": (2, 5), "SI": (3, 5), "HR": (4, 5), "BG": (5, 5),
        "MT": (2, 6), "GR": (5, 6), "CY": (6, 6)}
ORDER = ["A", "C", "B", "D", "E"]
COL = {"A": "#0072B2", "C": "#E69F00", "B": "#009E73", "D": "#CC79A7", "E": "#BBBBBB"}
EN = {"title": "Pre-purchase software evaluation rules in the EU Member States",
      "A": "Software-specific evaluation or reuse duty", "C": "ICT governance approval",
      "B": "General needs or market analysis", "D": "Open-source, standards or interoperability rule",
      "E": "No equivalent identified (research gap)",
      "source": "Source: Open Source First, opensource1st.eu (CC BY 4.0), data as of {date}. Categories overlap; each country shows the first applicable in the order listed."}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--highlight", default="")
    ap.add_argument("--labels")
    ap.add_argument("--out", required=True, help="output path without extension")
    a = ap.parse_args()
    lab = {**EN, **(json.loads(Path(a.labels).read_text("utf-8")) if a.labels else {})}
    cat, dates = {}, []
    for f in glob.glob(str(ROOT / "countries" / "*.json")):
        c = json.loads(Path(f).read_text("utf-8"))
        if c["code"] in GRID:
            cat[c["code"]] = next(k for k in ORDER if k in c["categories"] or k == "E")
            dates.append(str(c.get("last_verified", "")))
    fig, ax = plt.subplots(figsize=(8, 7.2), dpi=200)
    for cc, (x, y) in GRID.items():
        hl = cc == a.highlight.upper()
        ax.add_patch(FancyBboxPatch((x + .06, -y + .06), .88, .88, boxstyle="round,pad=0,rounding_size=.08",
                                    fc=COL[cat.get(cc, "E")], ec="#111111" if hl else "white", lw=3.2 if hl else 1))
        ax.text(x + .5, -y + .5, cc, ha="center", va="center", fontsize=12, fontweight="bold",
                color="white" if cat.get(cc) in ("A", "B") else "#111111")
    for i, k in enumerate(ORDER):
        ax.add_patch(FancyBboxPatch((7.3, -i * .62 - .1), .42, .42, boxstyle="round,pad=0,rounding_size=.05", fc=COL[k], ec="none"))
        ax.text(7.85, -i * .62 + .11, f"{k}  {lab[k]}", va="center", fontsize=8.5, wrap=True)
    ax.set_xlim(-.2, 12.6)
    ax.set_ylim(-6.15, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(lab["title"], fontsize=13, fontweight="bold", loc="left")
    fig.text(.02, .02, lab["source"].format(date=max(dates)), fontsize=7, color="#444444", wrap=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    for ext in ("svg", "png"):
        fig.savefig(f"{a.out}.{ext}", bbox_inches="tight", facecolor="white")
    print(f"{a.out}.svg/.png", {k: sorted(c for c, v in cat.items() if v == k) for k in ORDER})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
