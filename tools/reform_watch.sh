#!/bin/bash
# Weekly watch of the EU Public Procurement Act, COM(2026) 590, 2026/0265(COD) (Fabio 15/12/2026: "un agente che tiene
# sempre un aggiornamento"). One headless Claude run with a turn cap reads analyses/eu-procurement-reform-2026/WATCH.md,
# appends new events to TIMELINE.md, writes a proposal file for major changes (analysis.md and countries/EU.json are
# changed only after human review) and commits only inside that folder. Usage logged to pipeline/reform-runs.jsonl.
# Cron (Monday 03:40): 40 3 * * 1 /home/ubuntu/progetti/opensource-1st/tools/reform_watch.sh >> /home/ubuntu/progetti/opensource-1st/pipeline/reform-watch.log 2>&1
set -u
cd "$(dirname "$0")/.." || exit 1
export PATH="/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin"
exec 9>/tmp/opensource1st-reform.lock; flock -n 9 || exit 0
git pull -q --rebase --autostash || exit 1
D=analyses/eu-procurement-reform-2026
MAXTURNS=${MAXTURNS:-40}
PROMPT="You are the weekly watch agent of Open Source First for the EU Public Procurement Act, COM(2026) 590, procedure 2026/0265(COD) (repo in the current directory). Read AGENTS.md and follow it strictly (never invent law; official URLs you opened, with the date; organisation level only; >=5 s between requests to the same host; read-only; no logins or CAPTCHAs; record every failure). Then follow ${D}/WATCH.md: check every page in its table, compare with ${D}/TIMELINE.md, append new events under '## Log' as 'YYYY-MM-DD | event | URL | major/minor' and failures as 'YYYY-MM-DD | FETCH FAILED: url (reason) | | failure'. For a major change write ${D}/proposals/YYYY-MM-DD.md (what changed with article numbers, exact edits proposed to ${D}/analysis.md and ${D}/eu-json-proposal.md, open questions) and add a line to research/CHANGELOG.md under Unreleased; do not edit analysis.md or countries/*.json yourself. Add new official documents to ${D}/sources.json. Commit only files in ${D}/ and research/CHANGELOG.md with a clear message ('reform watch: ...') and the trailer 'Co-Authored-By: Claude <noreply@anthropic.com>', then git pull --rebase --autostash and git push. If nothing changed, append one line 'YYYY-MM-DD | no change | | none' to the Log, commit and push that. Be economical."
TMP=$(mktemp); timeout 2h claude -p "$PROMPT" --model sonnet --max-turns "$MAXTURNS" --permission-mode bypassPermissions --output-format json > "$TMP" 2>/dev/null
python3 - "$TMP" >> pipeline/reform-runs.jsonl <<'P'
import json,sys,datetime
try: o=json.load(open(sys.argv[1]))
except Exception: o={}
print(json.dumps({"date":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),"turns":o.get("num_turns"),"cost_usd_equiv":o.get("total_cost_usd"),"usage":o.get("usage"),"is_error":o.get("is_error"),"result":(o.get("result") or "")[:300]}))
P
rm -f "$TMP"
echo "$(date -u +%FT%TZ) reform watch done"
