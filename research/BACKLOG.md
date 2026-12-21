# Research backlog

Priority order. The public overview of what is done, in progress, scheduled and to plan is [`ROADMAP.md`](../ROADMAP.md) (`/en/roadmap/`); keep it in step with this list. Each item becomes one or more research PRs. Country analyses are in `countries/XX.json`; open questions per country are listed in each file and summarised in `research/REVIEW-QUEUE.md`.

0. **Human review of the 28 agent-drafted country analyses** — check each claim against the cited primary text; adopt or reject the proposed matrix texts (`research/REVIEW-QUEUE.md`); then propagate adopted texts to the 23 translations. Several official portals could not be read by automated clients (Riigi Teataja EE, e-TAR LT, Uradni list SI, Légifrance FR, cylaw CY, gov.ie, mita.gov.mt): read them in a browser.
1. **Independent cross-check of all 24 language editions** by ≥ 2 LLMs, then native-speaker legal review (`research/TRANSLATION-REVIEW.md`).
2. **EU institutions** — Parliament, Council and agencies' own practice; Commission IT governance legal basis (IT board, approval thresholds); status of the “CADA proposal” and follow-up to COM(2026) 503; add an EU row to the matrix.
3. **Open research questions (category E)** — Belgium (federal Justel text; Flanders, Wallonia, Brussels), Cyprus (Law 73(I)/2016; Deputy Ministry policy), Luxembourg (CTIE, implementing regulation), Sweden (Digg guideline 2026, Upphandlingsmyndigheten).
4. **Translate the country analyses** into the 23 languages (multiplies indexable surface and usefulness for local officers).
5. **Regional law** — German Länder (Schleswig-Holstein), Spanish autonomous communities, Italian regions, Belgian regions.
6. **Practice and compliance** — are Italian comparative assessments / Spanish non-reuse justifications actually published? Sample and quality-score them.
7. **Case law and audit findings** — national courts, audit courts, ombudsmen on failures to assess or reuse.
8. **Verification of 2026 items** — DL 33/2026 and DL 177/2026 (PT), Act 519/2026 (FI), NN 48/2026 (HR), Décret 2026-193 (FR), COM(2026) 503 (EU), Cabinet Regulation 581/2026 (LV): confirm commencement dates and final texts. *(PT DL 177/2026 Art. 35-C and LV 581/2026 read in the official journal on 2026-12-05.)*
9. **EEA / candidate countries** (later) — Norway, Iceland, Liechtenstein, Ukraine, Western Balkans.
10. **SEO and GEO** ([#13](https://github.com/hermescenter/opensource1st/issues/13), plan in `docs/SEARCH-VISIBILITY.md`) — search-engine registration (Google, Bing; maintainer), Zenodo DOI, answer-first summaries on country pages, monthly check of how AI assistants cite the site. Translating the country analyses (item 4) is the biggest SEO gain.

## Moved: catalogue work
The reuse finder, the all-LLM review of the mapping (`mapping/LLM-REVIEW-TODO.md`) and the EU OSS Catalogue study (epic #2, issues #3–#12) moved on 2026-12-14 with the catalogue to the [EU Reuse Software Catalogue](https://github.com/hermescenter/eu-reuse-software-catalogue) (backlog and issues there). What stays here is the legal input it uses: the pre-market evaluation rules per jurisdiction (`countries/`, `/api/countries.json`).
