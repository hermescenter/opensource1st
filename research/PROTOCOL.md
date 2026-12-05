# Agentic research protocol

Open Source First is maintained as a **living research programme**: AI research agents do the monitoring, verification and drafting, and human researchers review every change before it is merged. Git history is the audit trail.

## Iteration cycle (target: monthly, plus event-driven)

1. **Monitor.** For each jurisdiction, check official journals and legal databases (EUR-Lex, BOE, Gazzetta Ufficiale/Normattiva, Légifrance, Diário da República, gesetze-im-internet, Finlex, Dziennik Ustaw, Narodne novine, Slov-Lex, likumi.lv, e-TAR, RT, etc.) and OSOR/Interoperable Europe news for amendments to the provisions in `data.json`.
2. **Verify.** Run `scripts/check_links.py`; for every changed or broken source, re-read the primary text and confirm (or correct) the statement in `i18n/en.json`.
3. **Deepen.** Work the backlog in `research/BACKLOG.md`, highest priority first. Every new claim needs a source ID in `data.json` (`XX#` = ISO country code + number, `EU#` for EU level).
4. **Review.** Open a pull request. A human reviewer checks each claim against the cited primary text. Agents never merge.
5. **Translate.** After the English is merged, update all 23 translations (`i18n/<lang>.json`) for the changed keys only; run `scripts/check_i18n.py`. Native-speaker public officers are invited to review their language.
6. **Publish.** Bump `version` and `snapshot` in `data.json`, add an entry to `research/CHANGELOG.md`. Merging to `main` deploys the site.

## Country analyses

Each jurisdiction has a file `countries/XX.json` (schema: `research/COUNTRY-SCHEMA.md`, validator: `scripts/check_countries.py`). Agents draft and update them with `research/prompts/country-agent.md`; they stay `agent-draft` until a human reviewer has checked every claim against the cited primary text and sets `human-reviewed`. **Automated agents can be wrong** (a first pass wrongly denied a provision in Portugal's DL 177/2026): reviewers must open the official text. Disagreements with the matrix go to `research/REVIEW-QUEUE.md` (`python3 scripts/review_queue.py`); the matrix text only changes after human review.

## Editorial rules

- Categories A–E describe the *character* of a requirement, never a ranking of countries.
- Separate binding law, government policy and secondary sources; say which one a claim rests on.
- “No equivalent identified” = open research question, never a negative legal finding.
- Keep original-language legal terms (e.g. *valutazione comparativa*, *parecer prévio*) untranslated, with a gloss where useful.
- Do not name or favour vendors. Disclose any conflict of interest in the PR.

## Prompt for a research agent (one jurisdiction)

> You are updating Open Source First for jurisdiction **XX**. Read `research/PROTOCOL.md`, the `XX` entry in `i18n/en.json` and its sources in `data.json`. Check the primary sources for amendments since the current snapshot date; search for any additional binding rule on pre-procurement software evaluation, reuse, OSS priority, market consultation or prior ICT approval (including regional level). Propose an edited English entry and any new sources, each claim tied to an official URL and the date consulted. List uncertainties explicitly. Do not edit translations.
