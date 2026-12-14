"""Build the legal research work queue (track L) from the current state of the data.
Writes research/queue/tasks.jsonl and research/queue/QUEUE.md. Re-run after every merge:
    python3 research/queue/build_queue.py
Offline: reads countries/*.json, data.json and (if present) the latest link report research/queue/linkreport.md
written by `python3 scripts/check_links.py --out research/queue/linkreport.md`.
A task is claimed by adding research/queue/claims/<task-id>.md (one file per claim, no merge conflicts)
and done when its output is merged and the claim file says `status: done`.
The catalogue, entity, association, taxonomy, software, access and LLM-review tracks moved to
https://github.com/hermescenter/eu-reuse-software-catalogue (2026-12-14) and have their own queue there."""
import collections, glob, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
Q = ROOT / "research" / "queue"
EU27 = "AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
SUBNATIONAL = ("region", "city", "regional", "local")
SPEC = "research/tracks/legal.md"

data = json.loads((ROOT / "data.json").read_text("utf-8"))
matrix = {c["code"]: c["cats"] for c in data["countries"]}
countries = {p.stem.upper(): json.loads(p.read_text("utf-8")) for p in (ROOT / "countries").glob("*.json")}

tasks = []
def T(tid, kind, cc, title, why, prio, outputs, prompt):
    tasks.append({"id": tid, "track": "L", "kind": kind, "country": cc, "title": title, "why": why, "priority": prio,
                  "spec": SPEC, "prompt": prompt, "outputs": outputs})

for cc in EU27 + ["EU"]:
    c = countries.get(cc)
    out = [f"countries/{cc}.json", "research/CHANGELOG.md"]
    if c is None:
        T(f"L-{cc}-national", "national", cc, f"{cc}: national legal analysis", "missing country file", 1, out, "research/prompts/country-agent.md")
        continue
    if c.get("confidence") == "low":
        T(f"L-{cc}-national", "national", cc, f"{cc}: deepen and verify the national analysis (confidence low)",
          f"{len(c.get('open_questions', []))} open questions; last verified {c.get('last_verified')}", 1, out, "research/prompts/country-agent.md")
    if cc != "EU":
        sub = [i for i in c.get("instruments", []) if i.get("level") in SUBNATIONAL]
        T(f"L-{cc}-subnational", "subnational", cc,
          f"{cc}: sub-national rules (regions/Länder/autonomous communities/cities) on open source and pre-market software evaluation",
          f"{len(sub)} sub-national instruments recorded", 2 if not sub else 3, out, "research/prompts/country-agent.md")
    if c.get("status") != "human-reviewed":
        ec = c.get("existing_entry_check", {})
        what = [f"matrix entry check: {ec.get('verdict', '?')}"]
        if ec.get("proposed_text"):
            what.append("proposed matrix text")
        if cc in matrix and sorted(matrix[cc]) != sorted(c.get("categories", [])):
            what.append(f"category {''.join(matrix[cc])} → {''.join(c['categories'])}")
        what.append(f"{len(c.get('open_questions', []))} open questions")
        T(f"L-{cc}-review", "review", cc, f"{cc}: human legal review of the agent-drafted analysis (see REVIEW-QUEUE.md)",
          "; ".join(what), 1 if ec.get("proposed_text") or len(what) > 2 else 2,
          [f"countries/{cc}.json", "i18n/en.json (only if the reviewer adopts a matrix change)", "research/CHANGELOG.md"], "research/REVIEW-QUEUE.md")

report = Q / "linkreport.md"
if report.exists():
    bad = collections.defaultdict(list)
    for ln in report.read_text("utf-8").splitlines():
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(\S+)\s*\|", ln)
        if m and m[2] not in ("Status", "---") and not m[2].startswith(("2", "---")):
            ref = m[1]
            bad[ref.split(":")[0] if ":" in ref else "refs"].append((ref, m[2], m[3]))
    for scope, rows in sorted(bad.items()):
        where = f"countries/{scope}.json" if scope in countries else "data.json refs / countries/*.json new_sources"
        T(f"L-links-{scope}", "links", None if scope == "refs" else scope,
          f"Repair {len(rows)} source link(s) in {where}: " + ", ".join(r[0] for r in rows[:6]) + ("…" if len(rows) > 6 else ""),
          "link report: " + ", ".join(sorted({r[1] for r in rows})) + " (403/JS portals may be fine: check by hand)", 2,
          [where, "research/CHANGELOG.md"], "research/prompts/link-repair.md")
else:
    T("L-links", "links", None, "Run the link check and repair broken source links",
      "no link report yet: python3 scripts/check_links.py --out research/queue/linkreport.md", 3,
      ["data.json", "countries/*.json", "research/CHANGELOG.md"], "research/prompts/link-repair.md")

claims = {}
for f in glob.glob(str(Q / "claims" / "*.md")):
    t = Path(f).read_text("utf-8")
    m = re.search(r"status:\s*(\w+)", t)
    claims[Path(f).stem] = m.group(1) if m else "claimed"
for t in tasks:
    t["status"] = claims.get(t["id"], "open")

tasks.sort(key=lambda t: (t["status"] != "open", t["priority"], t["kind"], str(t["country"])))
(Q / "tasks.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks), "utf-8")
by = collections.Counter((t["kind"], t["status"]) for t in tasks)
md = ["# Research queue (track L, legal)", "", "Generated by `research/queue/build_queue.py` from the current data. How to take a task: [README.md](README.md).",
      "Catalogue, entity, association, taxonomy, software, access and LLM-review tasks: "
      "[EU Reuse Software Catalogue queue](https://github.com/hermescenter/eu-reuse-software-catalogue/blob/main/research/queue/QUEUE.md).", "",
      f"Tasks: {len(tasks)} · open: {sum(t['status'] == 'open' for t in tasks)}", "", "| Kind | open | claimed | done |", "|---|---|---|---|"]
for k in ("national", "subnational", "review", "links"):
    md.append(f"| {k} | {by[(k, 'open')]} | {by[(k, 'claimed')]} | {by[(k, 'done')]} |")
md += ["", "## Open tasks (priority 1 first)", "", "| ID | P | Title | Why | Prompt |", "|---|---|---|---|---|"]
md += [f"| `{t['id']}` | {t['priority']} | {t['title']} | {t['why']} | [{Path(t['prompt']).name}](../../{t['prompt']}) |" for t in tasks if t["status"] == "open"]
(Q / "QUEUE.md").write_text("\n".join(md) + "\n", "utf-8")
print(len(tasks), dict(collections.Counter(t["kind"] for t in tasks)))
