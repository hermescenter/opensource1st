# Weekly watch: Public Procurement Act, 2026/0265(COD)

Check once a week (Monday). Read-only, at least 5 s between requests to the same host, no logins, no CAPTCHA solving. Record any failure; never drop it.

## Pages to check

| # | What | URL | How |
|---|---|---|---|
| 1 | OEIL procedure file (EP) | https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0265(COD) | Stage, key events, documentation gateway (draft report PE number, amendments, committee vote, plenary), opinion committees |
| 2 | EUR-Lex procedure page | https://eur-lex.europa.eu/procedure/EN/2026_265 | Often blocked (HTTP 202 empty). If so, log "blocked" and rely on #1 |
| 3 | EUR-Lex proposal | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52026PC0590 | Confirm CELEX once reachable |
| 4 | IMCO committee | https://www.europarl.europa.eu/committees/en/imco/home/highlights and https://www.europarl.europa.eu/committees/en/imco/documents/latest-documents | Draft report, amendments, vote timetable, hearings |
| 5 | EP Legislative Train | https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-public-procurement-act | "Last updated" date and text |
| 6 | Council register search | https://www.consilium.europa.eu/en/documents-publications/public-register/ (search "2026/0265" or "Public Procurement Act"); direct PDFs: https://data.consilium.europa.eu/doc/document/ST-<n>-2026-INIT/en/pdf | Progress reports, compromise texts, general approach, mandate |
| 7 | Council meetings and press | https://www.consilium.europa.eu/en/meetings/compet/ and https://www.consilium.europa.eu/en/press/press-releases/ | COMPET outcomes, general approach, provisional agreement (pages may return 403; log it) |
| 8 | Commission Have your say | https://ec.europa.eu/info/law/better-regulation/have-your-say/initiatives/15492-Revision-of-EU-rules-on-public-procurement_en; API: https://ec.europa.eu/info/law/better-regulation/brpapi/groupInitiatives/15492 and https://ec.europa.eu/info/law/better-regulation/api/allFeedback?publicationId=25981&size=100&page=0 | New feedback count; new submissions from OSS or public-sector IT organisations |
| 9 | DG GROW page | https://single-market-economy.ec.europa.eu/single-market/public-procurement_en | New documents (annexes, staff working documents, guidance) |
| 10 | EESC / CoR | https://www.eesc.europa.eu/en/our-work/opinions-information-reports/opinions and https://cor.europa.eu/en/our-work/opinions | Opinion on COM(2026) 590 |
| 11 | Linked file: CADA | https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0138(COD) | Alignment with the PPA; Arts. 41–44 |
| 12 | Civil society | https://openforumeurope.org/ , https://apell.info/category/eu-policy/ , https://fsfe.org/news/ | New positions (organisation level, secondary) |

## What counts as a change

- **Major** (update the analysis, flag for human review):
  - new official document (Commission annex or SWD, corrigendum);
  - IMCO draft report;
  - committee vote;
  - plenary mandate or first-reading position;
  - Council progress report, compromise text, general approach or mandate;
  - start of trilogues, or provisional agreement;
  - switch from regulation to directive;
  - any change to Arts. 30, 47, 59, 61–64, 66, 73–74, 80–82, 88–89, 98–99, 106, 131–132.
- **Minor** (append to TIMELINE only):
  - rapporteur or shadow appointments;
  - opinion-committee drafts;
  - national parliament contributions;
  - EESC or CoR opinion;
  - Have your say count;
  - civil-society positions;
  - meeting dates.
- **No change:** identical content, or only a "last updated" timestamp changed.

## Prompt for the weekly headless agent

> You are the Open Source First watch agent for the EU Public Procurement Act, COM(2026) 590, procedure 2026/0265(COD). Read AGENTS.md first and follow it strictly: never invent law; every claim needs an official URL you opened and the date; organisation level only (no personal names, e-mails or phones); at least 5 s between requests to the same host; read-only; no logins or CAPTCHA solving; record every failure.
> 1. Read `analyses/eu-procurement-reform-2026/TIMELINE.md` and `WATCH.md`.
> 2. Fetch each URL in the WATCH.md table. For each, extract dated events and document references (COM/SWD/A10/PE/ST numbers).
> 3. Compare with TIMELINE.md. For each new event, append one line under "## Log" in the form `YYYY-MM-DD | event | URL | major/minor`. For each page you could not read, append `YYYY-MM-DD | FETCH FAILED: <url> (<HTTP status or reason>) | | failure`.
> 4. If any **major** change occurred: open the new document, identify the affected articles, and write a proposal file `analyses/eu-procurement-reform-2026/proposals/YYYY-MM-DD.md`. It must contain (a) what changed, with article numbers and quotes of at most 2 lines, (b) the exact edits proposed to `analysis.md` and, if relevant, to `eu-json-proposal.md`, and (c) the open questions. Do not edit `analysis.md` or `countries/*.json` directly.
> 5. Add any new official documents to `sources.json` (title, number, date, URL, consulted, read=true/false).
> 6. Add a line to `research/CHANGELOG.md` under "Unreleased" only if a major change occurred.
> 7. Work on a branch and open a pull request (never push to main or merge). The PR body states the model used, the pages read, the failures and the uncertainties. If nothing changed, open no PR, and output "no change" plus the list of failures.
