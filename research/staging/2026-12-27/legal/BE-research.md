# Belgium (BE) — legal research pass, 27 December 2026

Task L-BE-national (issue #24). Agent: Claude Code (model claude-fable-5-2). File updated: `countries/BE.json`. Sub-national rules were not researched (other agents); the regional paragraph keeps the earlier secondary material plus what the OSOR 2026 report says.

## What changed and why

- **Confidence low → medium.** The previous version rested on a private English consolidation (procurelex.be) and search snippets. Every federal legal text now cited was read today in the official Justel consolidation (French text). It is not "high" because several policy instruments and all parliamentary, audit and Council of State sources could not be opened from this server.
- **BE-PPA-2016 corrected.** URL moved from the private site to Justel; `in_force_from` set to 2017-06-30 (title 2, via Royal Decree of 18 April 2017, art. 131; art. 193 of the Act leaves the date to the King); `official_language` en → fr; article numbers added (arts. 30-31, 42, 51-53, 58, 81-82, 164). The transposition of arts. 40-42 and 67-68 of Directive 2014/24/EU is now located: arts. 51, 52, 53, 81-82.
- **2026 check.** The Act was amended by the act of 10 February 2026 (in force 17-02-2026): arts. 2, 50 and 132 only, nothing on software. Justel consolidation is "mise à jour au 16-02-2026". The earlier note "in force from 17 February 2026 per Procurelex" referred to this amendment, not to the Act's commencement.
- **Seven instruments added** (eight in total with the Act):
  - `BE-PSI-2016` Act of 4 May 2016 on open data and re-use: since 23-01-2024 source code and algorithms held by federal bodies are administrative documents, re-usable free of charge (arts. 2, 3, 5, 6/1, 9). A re-use regime, not a pre-procurement duty.
  - `BE-CM-2004` Council of Ministers decision of 25 June 2004 "Standards et logiciels": open standards for new federal ICT systems, ownership and source code of custom-made software, sharing as free software, total cost of ownership, avoid dependence on a proprietary platform. Policy; only the press release was read; current application unverified.
  - `BE-RGE-2013` performance decree, arts. 19-22: by default the buyer does not acquire intellectual-property rights.
  - `BE-AR-PASS-2017` award decree (commencement only).
  - `BE-AR-CENTR-2023` federal purchasing decree of 21 July 2023: IT contracts coordinated through G-Cloud are excluded (art. 2, 4°); it repealed the decree of 22 December 2017.
  - `BE-AR-CTRL-2022` control decree, art. 19: prior opinion of the Inspector of Finance above thresholds; general, not ICT-specific.
  - `BE-REMEDIES-2013` remedies act, arts. 4, 14-15, 24: Council of State / courts can annul discriminatory technical specifications.
- **Analysis fields rewritten** on that evidence. Bottom line unchanged in substance: no binding federal comparative-assessment, reuse-first or open-source-priority rule was found.
- **Sources.** `BE1` (procurelex.be, private site) is no longer used by this file; `data.json` still lists it — suggest replacing its URL with the Justel one (human/pipeline decision, not done here). New sources BE2-BE7.

## Open questions from the previous version

| Previous item | Outcome |
|---|---|
| Read the official Act and the Royal Decrees of 18 April 2017 | Act: closed (read on Justel). Decree of 18 April 2017: opened, commencement confirmed, not read article by article. |
| Obtain the OSOR Belgium 2026 report | Closed: PDF downloaded and read (state of play April 2026). |
| BOSA / regional ICT governance and prior approval | Federal part narrowed (purchasing decree 2023, control decree 2022, G-Cloud and ICT ReUse pages read; BOSA site blocked). Regional part left to the sub-national agents. |
| Council of Ministers decisions on open source (Fedict era) | Closed for the 2004 decision (press release read); the directives themselves and their present status remain open. |

Four closed or narrowed; nine open questions are now recorded, each with what was tried.

## Sources opened today

| URL | What was confirmed |
|---|---|
| https://www.ejustice.just.fgov.be/eli/loi/2016/06/17/2016021053/justel | Act of 17 June 2016, consolidated to 16-02-2026; arts. 2, 30, 31, 42, 51, 52, 53, 58, 81, 82, 164, 193 read; commencement notes; 2026 amendment |
| https://www.ejustice.just.fgov.be/eli/loi/2016/05/04/2016009236/justel | Act of 4 May 2016, consolidated to 01-10-2026; arts. 2-12 read; source-code clause inserted by act of 25-12-2023, in force 23-01-2024 |
| https://www.ejustice.just.fgov.be/eli/arrete/2013/01/14/2013021005/justel | Performance decree, in force 01-07-2013; arts. 19-22 |
| https://www.ejustice.just.fgov.be/eli/arrete/2017/04/18/2017020322/justel | Award decree, in force 30-06-2017 (header only) |
| https://www.ejustice.just.fgov.be/eli/arrete/2017/12/22/2017014404/justel | Federal purchasing decree 2017: repealed with effect 22-09-2023 |
| https://www.ejustice.just.fgov.be/eli/arrete/2023/07/21/2023044347/justel | Federal purchasing decree 2023, in force 22-09-2023; arts. 1-10 and Report to the King (G-Cloud) |
| https://www.ejustice.just.fgov.be/eli/arrete/2022/05/20/2022041447/justel | Control decree, in force 20-06-2022; arts. 1, 3-6, 14-21 |
| https://www.ejustice.just.fgov.be/eli/loi/2013/06/17/2013203640/justel | Remedies act, in force 01-07-2013; arts. 4, 14, 15, 24 |
| https://web.archive.org/web/20230826032103/https://news.belgium.be/fr/node/1436/pdf | Official press release of the Council of Ministers of 25 June 2004 (archived copy of the official page; live page HTTP 403) |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/belgium-osor-country-report-2026.v5.docx.pdf | OSOR Belgium 2026 (secondary): no federal software mandate, no national open-source policy, source-code clause little known |
| https://www.ict-reuse.be/fr | ICT ReUse: initiative of the social-security institutions, voluntary, no legal basis stated |
| https://www.gcloud.belgium.be/fr/home | G-Cloud: voluntary shared cloud, Cloud Governance Board |

## Could not be read (needs a browser, another network or a later retry)

- `news.belgium.be` (federal press releases): HTTP 403 "Access Denied" to curl and WebFetch; no Internet Archive capture for nodes 35160, 37306 (cloud policy 2023-2024, "comply or explain"), 44619 (federal digital agency, 10 July 2026), 42185 (federal purchasing policy 2025-2029), 42167 (open-source licences and support contract). The Internet Archive was intermittently offline during the session. These are the most important gap: if the cloud policy is confirmed it is a comply-or-explain instrument binding federal ICT choices.
- `bosa.belgium.be`: bot-verification challenge (not solved).
- `www.ccrek.be` (Court of Audit): bot-verification challenge, also on direct PDF links. The reports already recorded by the audit observatory (`audit/data`, checked 2026-12-24 via another route) are referred to, not copied.
- `www.dekamer.be` / `www.lachambre.be`: connection timeout (curl) and ECONNREFUSED (WebFetch). Unread: DOC 52 0384/001, DOC 56 0854/038, DOC 56 1280/038, DOC 56 0548/001.
- Council of State case-law database: not queried; web searches found no software-specific judgment.
- `https://www.ict-reuse.be/fr/propos`: 404 (guessed URL).

## Searches for practice and case law (no result)

Web searches in French and Dutch on: federal open-source and reuse policy, digital sovereignty and cloud strategy 2025-2026, Court of Audit reports on software and vendor dependence, Council of State judgments on brand names or exclusivity in software tenders, parliamentary proposals on free software. No published comparative assessment or non-reuse justification by a federal body was found. Recorded as absence of evidence.

## Proposed matrix change (human decides; `i18n` not edited, `categories` unchanged)

`existing_entry_check.verdict = corrected`. Proposed `req` text (57 words):

> Act of 17 June 2016 (arts. 51-53): optional market consultation, neutral specifications; no binding comparison, reuse or open-source duty found in federal law. 2004 Council of Ministers policy for federal services: open standards, ownership and source code of custom software, TCO, avoid proprietary lock-in. Since 2024 source code is a reusable administrative document. Regions under separate review.

Category stays E. The reviewer may also want to reconsider the `force` label ("Open research question") once the cloud-policy press releases are read: the federal picture is "general procurement law plus federal policy", not an unknown.

## Caveats for the reviewer

- `BE-CM-2004` carries `status: in-force` because the schema has no "unknown" value; the provision text says its present application is unverified.
- Its URL is an Internet Archive capture of the official page, labelled as such, because the official host refuses this server.
- Only the French text was read; Dutch and German texts are equally authentic.
