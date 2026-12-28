# European Union institutions (EU) — legal research pass, 27 December 2026

Tasks L-EU-national and L-EU-subnational, roadmap items 3 and 6-8, issue #16 (issue #24 session). Agent: Claude Code (model claude-fable-5-2). Files written: `countries/EU.json`, `analyses/eu-procurement-reform-2026/TIMELINE.md` (log lines only), this report. Nothing else was touched; no git, no pipeline run. `countries/EU.json` parses as JSON; `scripts/check_countries.py` was not run (checks run after the session).

## Bottom line

- The substance of the 5 December entry holds: no binding rule makes an EU institution compare software options or prefer open source before buying. The only binding open-source priority is Art. 4(6) of the Interoperable Europe Act.
- What is new is the evidence around it: the legal basis of the Commission's IT governance, Parliament's own comply-or-explain request, one court judgment, two audit reports, one Ombudsman decision, and published direct-award justifications that document lock-in.
- `categories` unchanged (B, C, D). No matrix row exists for EU, so there is no matrix change to propose; `proposed_text` for a possible new row was rewritten (verdict stays `uncertain`).
- `confidence` stays `medium`. Every regulation, directive, decision and proposal is now read in English on EUR-Lex. It is not `high` because the Ombudsman decision was read only through an automated fetch, and some practice claims rest on the Commission's own statements.

## What changed and why

1. **EUR-Lex was reachable today.** The first open question (texts read in Spanish copies on boe.es and on a national parliament site) is closed. All `official_language` values are now `en`, and the URL of Decision C(2021) 8759 moved from boe.es to EUR-Lex.
2. **Corrections to existing instruments.**
   - Financial Regulation: added Art. 168 (inter-institutional procurement), Annex I points 11.1(b), 11.3, 11.1(f)(i) (direct award for technical reasons, the lock-in gateway) and point 14; entry into force 29 September 2024, application 30 September 2024 (Art. 280). Text search: "open source", "software", "lock-in" all 0 hits.
   - Interoperable Europe Act: Art. 3 wording is "new or substantially modified binding requirements" (was "new or amended"); Art. 2(5) definition of "Union entities" now checked; entry into force 11 April 2024, application 12 July 2024, Art. 3(1)-(4) from 12 January 2025.
   - Open Source Strategy 2020-2023: the full Communication was read (before: web page only). Its key sentence was missing from the file: "Open-source solutions will be preferred when equivalent in functionalities, total cost and cybersecurity" (principle 5.1). URL now points to the PDF.
   - Digital Strategy C(2022) 4388: read in English (before: German); URL changed to the English PDF; the phrase is "first reuse, then buy, then build" ("dual pillar approach").
   - IT governance page: the old URL redirects; new address recorded.
   - Decision C(2021) 8759: all 13 articles read; Art. 6 (repository open to other institutions), Art. 10 (proprietary licensing still possible) and Art. 12 (review due December 2024, none found) added.
3. **Issue #16 applied.** `eu-json-proposal.md` is applied with three adjustments: the instrument URLs are the EUR-Lex records (CELEX 52026PC0590 and 52026PC0502, both read today) instead of the Commission download links; the provision texts are limited to articles re-read today; the summary sentence is merged into the rewritten summary. Sources EU11-EU13 added as proposed. Procedure stage re-checked: both files "awaiting committee decision" at first reading; nothing adopted.
4. **Roadmap item 3 (institutions' own practice, legal basis of IT governance).**
   - Legal basis found: Commission Decision C(2018) 7706 on the Corporate Management Board, Arts. 2, 5, 9, sets up the Information Technology and Cybersecurity Board; confirmed by C(2020) 4240. No threshold or open-source criterion; minutes are internal (Art. 7).
   - Parliament: Resolutions (EU) 2021/1545 (paras 88-90, 96, 98, 101) and 2022/1687 (paras 121-123) state a preference for free and open-source software for new internal applications and ask that cases where it is not chosen be reported to the ICT governing bodies. The 2024 discharge text (29 April 2026) has no such paragraph.
   - Council General Secretariat: nothing on open source or reuse in the 2024 discharge text; no own policy found.
   - Agencies: they buy through Commission-led framework contracts (Financial Regulation Art. 168); Court of Auditors Box 2.1 (agencies report 2020).
   - New binding instrument for all Union entities: Regulation (EU, Euratom) 2023/2841 (source-code transparency policies "where possible", supply chain, procurement clauses).
5. **Directive 2014/24/EU re-read** (consolidated versions of 1 January 2024 and 1 January 2026; Arts. 12, 32, 40-42, 67-68 identical in both). Added as an instrument, with the statement that it does not bind the institutions. `data.json` EU1 still points to the 2024 consolidation: a newer one (1 January 2026) exists (not my file; flagged here).
6. **Roadmap item 7 (case law, audit, ombudsman).** Added: General Court T-345/03 (award annulled, incumbent's access to source code not neutralised); Court of Auditors Special Report 3/2014 (recommendation (g) on lock-in) and agencies report 2020 Box 2.1; Ombudsman 438/2007/(TN)RT (critical remark); EDPS decision of 8 March 2024 and closure of 11 July 2025 on the inter-institutional licensing agreement.
7. **Roadmap item 6 (practice).** No published comparative assessment found. Published direct-award justifications found on TED (notices 241597-2025, 512995-2025, 793043-2025 of the Commission; 795872-2026 of Parliament): they invoke exclusive rights and business continuity, one speaks of "a legacy captivity situation"; none mentions alternatives or the reuse-first policy.
8. **Roadmap item 8 (2026 instruments).** COM(2026) 503 read on EUR-Lex and confirmed (section 4.3). COM(2026) 590 and COM(2026) 502 are proposals, not in force. The guidelines and "structured assessment criteria" announced in COM(2026) 503 were not found as adopted texts.
9. **Sub-national (L-EU-subnational).** Not applicable; stated in `regional_and_local_level`.
10. **Neutrality.** Vendor and product names were removed from the analysis text (they remain only inside official URLs).

## Sources opened today (2026-12-27)

| Source | URL | Confirmed |
|---|---|---|
| Reg. 2024/2509 (EN) | https://eur-lex.europa.eu/eli/reg/2024/2509/oj (read as CELEX 32024R2509 HTML) | Arts. 163, 168, 169, 177, 178, 280; Annex I points 11, 14, 15, 17 |
| Reg. 2024/903 (EN) | https://eur-lex.europa.eu/eli/reg/2024/903/oj | Arts. 1-4, 8, 9, 13, 23 |
| Reg. 2023/2841 (EN) | https://eur-lex.europa.eu/eli/reg/2023/2841/oj | Arts. 8, 14, 26, open-source recital |
| Directive 2014/24/EU, consolidated 2024 and 2026 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02014L0024-20260101 | Arts. 12, 32, 40-42, 67-68, 90, 93; Annex VII point 4 |
| COM(2026) 503 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52026DC0503 | Section 4.3, footnotes, monitoring annex |
| COM(2026) 590 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52026PC0590 | Arts. 1, 30, 47, 59, 61, 63-64, 88, 99, 132, 146, 149 |
| COM(2026) 502 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52026PC0502 | Arts. 29, 30, 32, 41-44, final provisions |
| EUR-Lex procedure 2026/0265 | https://eur-lex.europa.eu/procedure/EN/2026_265 | "Ongoing"; CELEX numbers |
| OEIL 2026/0265(COD), 2026/0138(COD) | https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0265(COD) | stage, committees, forecast 06/04/2027 |
| EP Legislative Train | (URL in TIMELINE) | update of 13/12/2026, Council debate of 3 December |
| Have your say API | brpapi/groupInitiatives/15492; api/allFeedback?publicationId=25981 | closed, 698 contributions |
| Council note ST 15648/1/26 REV 1 | https://data.consilium.europa.eu/doc/document/ST-15648-2026-REV-1/en/pdf | header only (already listed in sources.json) |
| Decision C(2021) 8759 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021D1209(01) | Arts. 1-13, recitals |
| C(2020) 7149 | commission.europa.eu document 97e59978… (EN PDF) | principles, action plan |
| C(2022) 4388 (EN) | https://commission.europa.eu/system/files/2022-06/c_2022_4388_1_en_act.pdf | footnotes 9, 43, 44; governance section |
| Decision C(2018) 7706 | https://commission.europa.eu/system/files/2018-11/commission-decision-corporate-management-board_en.pdf | Arts. 1, 2, 5, 7-10 |
| C(2020) 4240 | https://commission.europa.eu/document/download/5faa3c57-4ec3-4b50-8e3e-3688ee394aed_en | sections 1.4, 3 |
| IT governance and strategy pages | commission.europa.eu/about/departments-and-executive-agencies/digital-services/… | redirects, content |
| Cloud Sovereignty Framework guidance; news 17.4.2026 | commission.europa.eu (document 2ad80a48…) | objectives, SEAL levels, award |
| Resolutions (EU) 2021/1545, 2022/1687 | EUR-Lex CELEX 52021BP1545, 52022BP1687 | open-source paragraphs |
| P10_TA(2026)0126, 0127, 0125, 0022 | https://data.europarl.europa.eu/distribution/doc/TA-10-2026-0126_en.pdf (and 0127, 0125, 0022) | IT paragraphs; no open-source text in 0125-0127 |
| T-345/03 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62003TJ0345 | summary point 3, operative part |
| T-262/24 notice | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62024TN0262 | action brought 17 May 2024 |
| ECA agencies report 2020; SR 3/2014 | eca.europa.eu PDFs | Box 2.1; paras 45-47, recommendations (d), (g) |
| EDPS decision page, decision PDF, closure letter | edps.europa.eu | dates, ILA of 7 May 2021, closure |
| TED API | https://api.ted.europa.eu/v3/notices/search | four notices and their justification texts |

Audit-side file `audit/data/jurisdictions/EU.json` was read and referred to (Box 2.1, Resolution 2023/1830), not copied.

## Could not be read

- **European Ombudsman site** (`/en/decision/en/5418`, `/en/recommendation/en/11220`, `/en/decision/en/204282`): curl returns a 2.9 kB JavaScript shell. Decision 5418 was read only through the WebFetch summariser; the quotations in `EU-OMB-438-2007` need a browser check. The other two were not read.
- **europarl.europa.eu/doceo** PDFs: HTTP 202, empty body (same texts read on data.europarl.europa.eu).
- **Council meeting page** of 3 December 2026: HTTP 403.
- **Interoperable Europe portal**, assessment reports list: redirect to EU Login.
- **Curia** (outcome of T-262/24, T-265/24; appeal against T-345/03): needs a browser; EUR-Lex has no order under CELEX 62024TO0262 (HTTP 404).
- Not opened: annexes and SWD(2026) 590-592 of the Public Procurement Act; Decision (EU, Euratom) 2017/46; the October 2025 Cloud Sovereignty Framework tender document; EDPS decision body beyond the introduction.

## Proposed matrix change

None to an existing row (there is no EU row). If the maintainers add one, the suggested text is in `existing_entry_check.proposed_text` (47 words). Categories were not changed; a human reviewer may want to check whether "B" fits, since no instrument was found that makes a pre-purchase market analysis mandatory for the institutions (the Court of Auditors only recommends it).

## Leads for a later pass

- Access-to-documents request for the IT and Cybersecurity Board's rules and investment-approval criteria.
- Systematic TED sample of software direct awards by all Union entities since 2024.
- Parliament discharge resolutions 2021-2023 (Section I) and any Bureau decision on ICT strategy.
- Ombudsman and Curia searches in a browser.
