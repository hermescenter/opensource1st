# Research backlog

Priority order. Each item becomes one or more research PRs. Country analyses are in `countries/XX.json`; open questions per country are listed in each file and summarised in `research/REVIEW-QUEUE.md`.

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

## Long-term goal: reuse finder for public officers
Once pre-market evaluation rules (`countries/`) and all public-sector software catalogues (`catalogues/`, `mapping/`) are mapped and kept up to date, build a search tool where a public officer states a need (in any EU language) and sees which software already available on EU public and market catalogues could be reused, with the applicable pre-market evaluation rule. Prerequisite step (after mapping is complete): cross-link all sources and make them searchable in the 24 EU languages.

## Open task (owner action needed): all-LLM review of the mapping
See `mapping/LLM-REVIEW-TODO.md`. Gemini and Mistral were unreachable from the shared Chrome; fix access, then re-run all groups through every LLM.

## EU OSS Catalogue study (GitHub epic #2, issues #3–#8)
Understand the EU OSS Catalogue's federation/sync, measure its coverage gaps against our 51 catalogues, design one EU-wide multilingual index (complementing it, not replicating it) and the pre-market evaluation capability fields (valutazione comparativa, CAD art. 68).
