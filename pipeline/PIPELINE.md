# Technical methodology: the data pipeline

The project is a pipeline of small, independent stages. Each stage reads named inputs and writes named outputs (files in this repo), so anyone can (a) re-run everything from scratch, (b) re-run one stage, (c) replace or add a stage with their own script or AI agent. The machine-readable list is `pipeline/stages.json`; the runner is `pipeline/run.py`.

Open Source First is the legal research only (track L). The catalogue pipeline (catalogues, software harvest and matching, repository health, entities, associations, taxonomy, access probes, LLM sweeps, EU OSS coverage, catalogue audit) moved on 2026-12-14, with its history, to [hermescenter/eu-reuse-software-catalogue](https://github.com/hermescenter/eu-reuse-software-catalogue); its site reads our `/api/countries.json` and `/api/countries/<cc>.json`, which therefore stay stable.

```
countries/*.json ─► legal-validate ─┐
i18n/*.json ──────► i18n-validate ──┤
data.json + countries ─► links-check (network) ─► research/queue/linkreport.md ─┐
legal-weekly (headless agent, one jurisdiction per week) ─► countries/<CC>.json ─┼─► queue (track L) ─► site ─► seo-check ─► snapshot (weekly)
                                                                                  └─ research/REVIEW-QUEUE.md (scripts/review_queue.py)
```

## Run it

```bash
python3 pipeline/run.py --list        # stages, tracks, network needs
python3 pipeline/run.py               # offline: legal-validate, i18n-validate, queue, site, seo-check
python3 pipeline/run.py --all         # + links-check (network)
python3 pipeline/run.py --only queue site
python3 -m http.server -d _site 8000  # look at the result
```
Every run appends to `pipeline/runs.jsonl` (stage, time, duration, exit code, commit).

## Stage contract (rules for every stage, human or agent written)

1. **Declared I/O.** A stage writes only the outputs listed in `stages.json`. New data goes to new dated files (`*-<yyyy-mm-dd>.jsonl`) or fully regenerated outputs; never hand-edit generated files.
2. **Idempotent and resumable.** Re-running gives the same result for the same inputs; long harvests checkpoint and resume.
3. **Provenance on every claim.** Official source URL you opened, date consulted, `confidence`; LLM output only as a lead, never as a source.
4. **Failures are data.** A source you could not read goes into `open_questions`; broken links into the link report, which the queue turns into tasks.
5. **Polite network use.** ≥5 s per host, honour `Retry-After` and rate-limit headers, read-only, no CAPTCHA solving, no login.
6. **No personal data** in public outputs (organisation level only); private data lives outside the repo.
7. **Document as you go.** If you add or change a stage: update `stages.json`, this file, `research/tracks/legal.md`, and `AGENTS.md` if agents must work differently. A pull request that changes behaviour without updating the methodology is incomplete.

## Stages (2026-12-14)

| Stage | Kind | Re-runnable today | Note |
|---|---|---|---|
| legal-validate | check | yes, offline | `scripts/check_countries.py` (schema: `research/COUNTRY-SCHEMA.md`) |
| i18n-validate | check | yes, offline | `scripts/check_i18n.py`: 23 translations, same keys as English |
| links-check | check | yes, network (optional) | `scripts/check_links.py --out research/queue/linkreport.md`; also weekly on GitHub Actions (`.github/workflows/linkcheck.yml`). 403/JS portals are "manual check", not dead links |
| legal-weekly | llm | manual / cron | `tools/legal_weekly.sh`: one budget-capped headless agent run per week on the least recently verified jurisdiction; usage in `pipeline/legal-runs.jsonl`; cron Wednesday 03:20 (suspended during the server migration) |
| queue | transform | yes, offline | `research/queue/build_queue.py`: track L tasks (national, sub-national, review, links) |
| audit-build | index | yes, offline | `audit/build.py`: imported public-audit knowledge base → `audit/data/` (blocks per jurisdiction, institutions, cases with evidence ladder, sources, registry, links), `audit/BACKLOG.md`, `audit/CONFLICTS.md` (track A, #21) |
| audit-validate | check | yes, offline | `audit/check.py`: import against MANIFEST hashes, lossless round trip to the original `dataset.json`, relations (IDs, countries, sources, chunks), registry coverage |
| site | publish | yes, offline | `scripts/build.py` → `_site/` (language editions, country pages, `/en/audit/` observatory and `/api/audit/`, changelog, `/api/countries*.json`, SEO files, redirect pages for the moved catalogue URLs) |
| seo-check | check | yes, offline | `scripts/check_seo.py` on `_site/`: JSON-LD parses, canonical on the domain, description, og:image, sitemap coverage, noindex on redirect pages and 404, no links to the old github.io address (also runs in the Pages workflow) |
| snapshot | release | weekly (cron) | `tools/release/weekly_snapshot.sh` / `snapshot.py` with `pipeline/snapshot.json`; see `SNAPSHOTS.md`; test: `tests/test_snapshot.py` |

`scripts/review_queue.py` regenerates `research/REVIEW-QUEUE.md` (what a human legal reviewer must decide per jurisdiction); run it after changing a country file.

## Add your own agent or stage

1. Pick a task in `research/queue/QUEUE.md` (or propose a new stage in an issue).
2. Write your script/agent so it obeys the stage contract; add it to `stages.json`.
3. Run `python3 pipeline/run.py` and open a PR with the outputs, the stage entry and the documentation updates (rule 7).
