# Session 27/12/2026 (#24): state and how to resume

Branch `ultra-2026-12-27` (local only, nothing pushed, nothing committed yet). Every agent writes its result to its own file as it works; nothing depends on a final synthesis. After an interruption, what is on disk is what is done.

**Do not restart at full speed.** The maintainer resumes after the weekly reset (23:00 Rome) with a token cap he sets.

## Streams (Workflow run IDs, resumable with `Workflow({scriptPath, resumeFromRunId})`: finished agents come from cache)

| Stream | Run ID | Script | Output on disk | Done when |
|---|---|---|---|---|
| 28 jurisdictions: research → verify → policy advice | wf_7fa90512-4ee | /home/ubuntu/.claude/projects/-home-ubuntu-progetti-opensource-1st/38c7df7d-1d16-48ca-a840-2bfa342adeff/workflows/scripts/legal-deepen-28-wf_7fa90512-4ee.js | `countries/XX.json`, `research/policy-advice/XX.md`, `research/staging/2026-12-27/legal/XX-{research,verify,policy}.md` | all three reports exist for XX |
| Regional law DE ES IT BE AT (67 units) → verify → merge | wf_0fddc30a-d4b | /home/ubuntu/.claude/projects/-home-ubuntu-progetti-opensource-1st/38c7df7d-1d16-48ca-a840-2bfa342adeff/workflows/scripts/subnational-law-wf_0fddc30a-d4b.js | `research/staging/2026-12-27/subnational/CC/<unit>.json` (verified = instruments carry `verified`), `research/staging/2026-12-27/subnational/CC.merged.json` | merged file exists |
| Regional audit bodies and #23 items (106 bodies) → verify | wf_bb225585-234 | /home/ubuntu/.claude/projects/-home-ubuntu-progetti-opensource-1st/38c7df7d-1d16-48ca-a840-2bfa342adeff/workflows/scripts/audit-regional-and-23-wf_bb225585-234.js | `research/staging/2026-12-27/audit/<CC-body>/` (verified = records carry `verification`) | findings.md has a Verification section |
| 15 new jurisdictions → verify | wf_736a2bf9-05b | /home/ubuntu/.claude/projects/-home-ubuntu-progetti-opensource-1st/38c7df7d-1d16-48ca-a840-2bfa342adeff/workflows/scripts/new-jurisdictions-wf_736a2bf9-05b.js | `research/staging/2026-12-27/jurisdictions/XX.{json,md}` | XX.md has a Verification section |

## Not started (queue, in order)

1. Review of the 24 languages (`i18n/`, `audit/i18n/`).
2. Integrate `research/staging/2026-12-27/subnational/CC.merged.json` into `countries/CC.json` (DE ES IT BE AT).
3. Integrate `research/staging/2026-12-27/audit/*/new_case_candidates.jsonl` (verdict confirmed/corrected only) into `audit/review/`.
4. Translate the country analyses into 23 languages (roadmap "to plan" 2).
5. Private article drafts per legal venue (#14), in `~/outreach-private/editorial/`.
6. Checks (`python3 pipeline/run.py`, `audit/build.py`, `audit/check.py`), grouped commits citing #24, one push, one pull request.

## Caveats for whoever resumes

- A country file whose `XX-verify.md` is missing was edited by a research agent but not yet adversarially verified: verify before merging.
- Progress snapshot: run `bash research/staging/2026-12-27/progress.sh`.
- Agents cut mid-turn lose what they had not yet written. On resume do not replay the old run blindly: list what is complete with `progress.sh`, then relaunch each script with only the missing items (pass them as `args`) and add to the prompts "write a skeleton of your output file first and update it after every source you read".
- An agent that was cut may leave a half-edited `countries/XX.json`: check `git diff --stat countries/` against the reports, and validate every JSON file before anything else (`python3 scripts/check_countries.py`).

## 28/12: capped continuation (maintainer: Opus or Sonnet only, at most 10% of the weekly tokens)

The 27/12 run stopped at the weekly limit after about 50 minutes: 52 agents finished, the rest never started (no half-edited files; all JSON valid).

Run `wf_1e43b63f-44f` (script `verify-what-exists-wf_1e43b63f-44f.js`): 56 agents, verification only, no new research. Opus: 12 rewritten country files, 14 new-jurisdiction drafts, DE merge. Sonnet: 14 German Länder (regional law), 15 German audit offices (162 candidates).

Still not started after this run: research for 16 jurisdictions (DE ES FR NL PL PT SE FI DK AT GR HR HU LV BG SK), policy advice for all 28, 53 regional units (Saarland, Thüringen, ES, IT, BE, AT), 83 audit bodies, Serbia, language review, translations, article drafts.

### Result of run wf_1e43b63f-44f (28/12)

56 agents, none failed, about 8.2M subagent tokens. 959 items checked: 726 confirmed, 227 corrected in place, 6 not verifiable (moved to open questions), none rejected. Reports: `legal/XX-verify.md`, "## Verification" in `jurisdictions/XX.md`, `verified` on every German regional instrument, `verification` on every audit candidate.

Integrated on the branch after the run: `subnational/DE.merged.json` into `countries/DE.json` (155 instruments); the 162 audit candidates and 15 bodies into `audit/review/pending_case_candidates.jsonl` and `regional_bodies.jsonl` (pending, not accepted). The 14 new jurisdictions stay here, staged: publishing them needs a decision on how non-EU jurisdictions appear on the site.
