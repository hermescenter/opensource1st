# Roadmap

What has been done, what is under way and what is still to do. Rendered at <https://opensource1st.eu/en/roadmap/>. Updated with every change of status. Detail lives in the linked issues; small changes are in `research/CHANGELOG.md`.

Legend: **Done** is in the repository and on the site. **In progress** has an open issue. **Scheduled** has a date or a recurring slot. **To plan** is agreed but has no date yet. Anyone, human or AI agent, can pick up an item from *To plan* or from the [work queue](research/queue/QUEUE.md): see [AGENT-QUICKSTART.md](AGENT-QUICKSTART.md).

## Done

### December 2026

- **01/12 — v0.1.0.** First comparative matrix of pre-market software evaluation rules in the 27 Member States and the EU, published in 24 languages, with sitemap, `robots.txt` and `llms.txt`.
- **05/12 — v0.2.0.** One legal analysis per jurisdiction (`countries/XX.json`, 27 Member States + EU, agent-drafted with primary sources and open questions), call for contributions, agent contributor kit, Telegram community group. All 23 translations cross-checked by two LLMs (12 fixes applied).
- **07/12 — Italian CAD reform (A.G. 476).** Standalone analysis, published at `/it/analisi/cad-476/`.
- **12–13/12 — Method.** Research tracks, generated work queue, contribution rules for agents, reproducible pipeline (`pipeline/`) and one-prompt agent onboarding.
- **13/12 — Weekly public snapshot.** Every Sunday, data and evidence as a downloadable bundle with replica instructions (`SNAPSHOTS.md`).
- **14/12 — Scope split.** The software-catalogue work (catalogues, public bodies, taxonomy, software records, EU OSS Catalogue study) moved with its history to the [EU Reuse Software Catalogue](https://eureuse.eu). Open Source First is only the comparative legal analysis. The old pages redirect.
- **14/12 — Own domain** <https://opensource1st.eu>, HTTPS. SEO/GEO base ([#13](https://github.com/hermescenter/opensource1st/issues/13)): JSON-LD, 404 page, `CITATION.cff`, IndexNow, `check_seo.py` in the pipeline; Google Search Console and Bing Webmaster verified by DNS, sitemaps submitted.
- **14/12 — Legal-only work queue (track L)** and weekly budget-capped legal deepening, one jurisdiction per run.
- **15/12 — Editorial programme** ([#14](https://github.com/hermescenter/opensource1st/issues/14)): binding editorial rules (`outreach/editorial/RULES.md`), 193 legal venues in 27 Member States + EU, house style for figures, multi-LLM review tools and a style pass on a separate open-weight model.
- **15/12 — Policy advice** ([#15](https://github.com/hermescenter/opensource1st/issues/15)): 13 legal building blocks found across the analyses, refinement proposals per Member State and for the EU, each tied to a mechanism already in force elsewhere (agent draft, not yet reviewed by lawyers).
- **15/12 — EU Public Procurement Act proposal COM(2026) 590** ([#16](https://github.com/hermescenter/opensource1st/issues/16)): analysis for pre-market software evaluation, timeline, weekly watch script.
- **15/12 — Social previews** ([#18](https://github.com/hermescenter/opensource1st/issues/18)): one image per language (24) and per country page, in the journal house style; `check_seo.py` checks the language match.
- **16/12 — Austria re-check** ([#19](https://github.com/hermescenter/opensource1st/issues/19)): BVergG re-read, market consultation, progress report on digital sovereignty, Vienna's strategy.
- **21/12 — This roadmap and the plug-in-your-LLM contribution guide** ([#20](https://github.com/hermescenter/opensource1st/issues/20)): `/en/roadmap/`, `/en/agents/`.

- **22/12 — European public audit observatory** ([#21](https://github.com/hermescenter/opensource1st/issues/21)): which audit body can check overspending on proprietary software or IT services, in 32 jurisdictions; imported knowledge base normalized without loss, `/en/audit/`.

## In progress

| Item | Issue | Where it stands |
|---|---|---|
| European public audit observatory: review of the imported research, primary-source verification, English translation | [#21](https://github.com/hermescenter/opensource1st/issues/21) | Imported without loss; two agent review rounds: 76 of 79 cases confirmed on the primary source (3 not accessible), 343 of 391 sources reachable, gaps 28 closed / 38 narrowed / 6 open, 32 new precedents accepted (24/12), OCR readings re-checked, AgID Bolzano decision added to the Italian analysis, conflicts resolved, English translation and 24-language section done. Open: two Italian rulings, Cyprus e-Justice letter, remaining regional audit bodies (see `audit/BACKLOG.md`). |
| Human legal review of the 28 agent-drafted analyses | queue `L-XX-review` | 28 review tasks open; matrix proposals waiting in `research/REVIEW-QUEUE.md`. Needs lawyers per jurisdiction. |
| Deepening session of 27-28/12: rewrite and second-agent check of 12 analyses, German regional law, German regional audit offices, 14 new jurisdictions | [#24](https://github.com/hermescenter/opensource1st/issues/24) | Done and checked: BE CY CZ EE IE LT LU MT RO SI IT EU rewritten from primary texts; 155 German Land and city instruments in `countries/DE.json`; 162 German regional audit findings as pending candidates; 14 non-EU analyses staged in `research/staging/2026-12-27/jurisdictions/`. Open: the other 16 analyses, Saarland and Thüringen, regional law of ES IT BE AT, 83 more regional audit bodies, Serbia, policy advice refresh, publication of the new jurisdictions. |
| Italy corrections (art. 14-bis(2)(f) CAD AgID opinion, guidelines of 9 May 2019, A.G. 476 thresholds) | [#17](https://github.com/hermescenter/opensource1st/issues/17) | Written into `countries/IT.json` and the A.G. 476 dossier on 27/12 and checked by a second agent on 28/12 ([#24](https://github.com/hermescenter/opensource1st/issues/24)). Open: follow the committee opinions (by 11/01/2027). |
| EU procurement reform: human review, `countries/EU.json` update, publication on the site | [#16](https://github.com/hermescenter/opensource1st/issues/16) | Analysis drafted; review and publication open. |
| Policy advice: human legal review before it is shown on the site; re-check Directive 2014/24/EU arts. 12, 42, 67 on EUR-Lex | [#15](https://github.com/hermescenter/opensource1st/issues/15) | Draft complete for 24 Member States and the EU. |
| Editorial outreach: first articles in national legal venues | [#14](https://github.com/hermescenter/opensource1st/issues/14) | First drafts ready (kept private until published); the first weekly batch to be approved by the maintainer before sending. |
| SEO/GEO follow-up: Google sitemap status, Yandex, Zenodo DOI, answer-first summaries, AI-citation check | [#13](https://github.com/hermescenter/opensource1st/issues/13) | Google and Bing done; the rest open. |
| Social previews: feedback from the community group, re-scrape on LinkedIn and Telegram | [#18](https://github.com/hermescenter/opensource1st/issues/18) | Images live; feedback being collected. |

## Scheduled

| When | What |
|---|---|
| Every Sunday | Public snapshot of data and evidence (`tools/release/weekly_snapshot.sh`). |
| Every Monday | Weekly update in the Telegram group (`tools/telegram/bot.py weekly`). |
| Weekly (paused since 17/12 for budget) | Legal deepening of the least recently verified jurisdiction (`tools/legal_weekly.sh`) and watch of the EU procurement reform (`tools/reform_watch.sh`). |
| by 24/12/2026 | Decide on, and if agreed send, the Hermes Center feedback on the EU procurement reform ("Have your say") ([#16](https://github.com/hermescenter/opensource1st/issues/16)). |
| by 11/01/2027 | Italy: follow the parliamentary committee opinions on A.G. 476 and update the analysis ([#17](https://github.com/hermescenter/opensource1st/issues/17)). |
| by 15/01/2027 | Submit a conference abstract on the comparative findings ([#14](https://github.com/hermescenter/opensource1st/issues/14)). |
| From January 2027 | At least two articles a week proposed to legal venues, staggered by country ([#14](https://github.com/hermescenter/opensource1st/issues/14)). |

## To plan

Agreed in `research/BACKLOG.md`, no date yet. Good places to start for new contributors.

1. **Translation review by native-speaking lawyers** of the 24 language editions, after the two-LLM pass (`research/TRANSLATION-REVIEW.md`).
2. **Translate the country analyses** into the 23 other languages: more useful to local officers and more visible to search engines.
3. **EU institutions** — the Parliament's, the Council's and the agencies' own practice; the legal basis of the Commission's IT governance; an EU row in the matrix.
4. **Category E countries** — Belgium (federal and regional texts), Cyprus, Luxembourg, Sweden.
5. **Regional law** — German Länder, Spanish autonomous communities, Italian regions, Belgian regions (27 sub-national tasks in the queue).
6. **Practice and compliance** — are comparative assessments and non-reuse justifications actually published? Sample and score them.
7. **Case law and audit findings** — national courts, audit courts and ombudsmen on failures to assess or reuse.
8. **Verify the 2026 instruments** — commencement dates and final texts (PT, FI, HR, FR, EU, LV).
9. **"Coverage" page** listing articles and citations of the research ([#14](https://github.com/hermescenter/opensource1st/issues/14)).
10. **Zenodo release with a DOI** and a Wikidata item ([#13](https://github.com/hermescenter/opensource1st/issues/13)).
11. **EEA and candidate countries** — Norway, Iceland, Liechtenstein, Ukraine, Western Balkans.

## Companion project

Catalogues of reusable public software, public bodies and the EU OSS Catalogue study have their own roadmap in the [EU Reuse Software Catalogue](https://eureuse.eu/en/roadmap/).
