#!/bin/bash
# Weekly legal deepening, budget-capped (~3% of the weekly Claude budget; Fabio 14/12/2026).
# One jurisdiction per run, the one whose countries/XX.json was reviewed longest ago; one headless Claude run
# with a turn cap; usage logged to pipeline/legal-runs.jsonl so the budget can be checked and tuned.
# Cron (Wednesday 03:20): 20 3 * * 3 /home/ubuntu/progetti/opensource-1st/tools/legal_weekly.sh >> /home/ubuntu/progetti/opensource-1st/pipeline/legal-weekly.log 2>&1
set -u
cd "$(dirname "$0")/.." || exit 1
export PATH="/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin"
exec 9>/tmp/opensource1st-legal.lock; flock -n 9 || exit 0
git pull -q --rebase --autostash || exit 1
CC=$(python3 - <<'P'
import json,glob,os
rows=[]
for f in glob.glob("countries/*.json"):
    d=json.load(open(f)); rows.append((str(d.get("last_verified") or ""), os.path.basename(f)[:-5]))
print(sorted(rows)[0][1])
P
)
MAXTURNS=${MAXTURNS:-60}
PROMPT="You are the weekly legal-research agent of Open Source First (repo in the current directory). Read AGENTS.md, research/tracks/legal.md, research/COUNTRY-SCHEMA.md and countries/${CC}.json. Deepen and verify the analysis for ${CC}: re-check every instrument against the official legal database (in force, amended, repealed), add missing national and sub-national rules (regions/Länder/cities) on pre-market software evaluation, reuse, open-source priority, comparative assessment, market consultation, ICT approval; add case law and official guidelines; update open_questions and confidence; set last_verified to today. Never invent law; cite only URLs you opened. Proposals that would change the comparison matrix go to research/REVIEW-QUEUE.md, not to i18n. Add a line to research/CHANGELOG.md under Unreleased. Run python3 scripts/check_countries.py && python3 scripts/build.py. Commit only countries/${CC}.json, research/REVIEW-QUEUE.md, research/CHANGELOG.md with a clear message and the trailer 'Co-Authored-By: Claude <noreply@anthropic.com>', then git pull --rebase --autostash and git push. Be economical: stop when the country is reasonably improved."
TMP=$(mktemp); timeout 3h claude -p "$PROMPT" --model sonnet --max-turns "$MAXTURNS" --permission-mode bypassPermissions --output-format json > "$TMP" 2>/dev/null
python3 - "$CC" "$TMP" >> pipeline/legal-runs.jsonl <<'P'
import json,sys,datetime
try: o=json.load(open(sys.argv[2]))
except Exception: o={}
print(json.dumps({"date":datetime.datetime.utcnow().isoformat(timespec="seconds")+"Z","country":sys.argv[1],"turns":o.get("num_turns"),"cost_usd_equiv":o.get("total_cost_usd"),"usage":o.get("usage"),"is_error":o.get("is_error")}))
P
rm -f "$TMP"
echo "$(date -u +%FT%TZ) legal weekly done: $CC"
