# Estonia (EE) — legal research pass, 2026-12-27

Task `legal-EE` (L-EE-national + L-EE-subnational, issue #24). Model: Claude (Claude Code agent). File changed: `countries/EE.json`. No other file touched; `categories` and `i18n` untouched.

## Bottom line

- Confidence raised from **low** to **medium**. Every binding claim now rests on a primary text read today; the remaining weak points are listed under "Could not read".
- The previous pass could not read Riigi Teataja (JavaScript shell). Today the consolidated texts were read through the portal's own public API (`https://www.riigiteataja.ee/public-api/api/v1/akt/<id>/txt`, ids from `/akt/lyhendid`). This is the official database, not a secondary copy. **Method note for other agents:** the same route works for any Estonian act; `/akt/<id>/rakendus-aktid` lists implementing acts; court decisions are at `/kohtuteave/kohtulahendid/<id>/file`. The full-text search endpoint returned HTTP 500 and could not be used.
- Three binding rules were missing from the file and from the matrix row:
  1. **RIHA Regulation § 7(11)**: database documentation is coordinated *before the tender is published* and the tender must follow it.
  2. **Riigihangete seadus § 85(6)** (in force 2022-06-01): for software solutions, life-cycle costs are counted or the omission is explained in the procurement documents (comply-or-explain, software-specific, beyond the Directive).
  3. **Riigivaraseadus §§ 28^1-28^4** (in force 2021-06-01), now read: publication of state software is a decision of the managing body ("may", not "must"), with a harm-to-the-state exception; unpublished software **must** be given to another state body on request.
- New binding instrument: **Government Regulation No. 1 of 03.01.2024** on cloud services (documented pre-use assessment, written exit/deletion terms, notification to RIA; amended 2026-09-07).
- Open-source preference and "check what exists before building" exist only as soft law: the 2023 **koostoimeraamistik** (pts 2.2.2-2.2.3). The 2012 software framework ("other conditions equal, open source is preferred") is archived as outdated.
- No central ex-ante approval of ICT spending or software purchases exists in binding law. A draft ministerial regulation on ICT development projects (early 2026) could not be verified on an official source and is not in Riigi Teataja.

## What changed in `countries/EE.json` and why

| Field | Change | Reason |
|---|---|---|
| `summary` | Rewritten | Primary texts now read; three binding rules and the cloud regulation added |
| `existing_entry_check` | `confirmed` → **`corrected`**, with `proposed_text` (58 words) | See "Proposed matrix change" |
| `instruments` | 6 → 13 | 7 added: cloud regulation 2024, koostoimeraamistik 2023, Tarkvara raamistik 2012 (historical), Digiühiskond 2030, ICT reform decisions 2026, Riigikontroll 2025 overview, court case 3-11-2614 |
| `EE-AVTS-43` | Provision rewritten from the text; `in_force_from` null → 2008-01-01 (Chapter 5^1) | Was "not read directly" |
| `EE-RIHA-58` | URL changed from the RIA web page to the Riigi Teataja text (`/akt/129122024015`); `in_force_from` null → 2008-03-08; §§ 5-13 described from the text | Was cited through RIA's page only |
| `EE-RHS` | Provision written (§§ 2, 3, 10, 85-88); `in_force_from` null → 2017-09-01 | Was "text NOT read" |
| `EE-RVS-2021` | Provision rewritten from the consolidated Act; "may vs must" resolved | Was known only through OSOR |
| `EE-RIA-RIHA` | Citation corrected: approved by RIA Director General order No. 1.1-2/18-081 of **05.07.2018** (was "undated"); `in_force_from` set | Header of the PDF re-read |
| `EE-RK-2019` | Re-read; wording tightened | URL still resolves |
| `analysis.*` | All eight fields rewritten | Evidence changed in every field |
| `open_questions` | 5 old items resolved; 9 new, each with what was tried | |
| `sources` / `new_sources` | `sources` unchanged (EE1); new_sources EE3-EE5 kept, EE6-EE24 added | |
| `last_verified`, `consulted` | 2026-12-27 | |

Corrections of earlier statements worth flagging to the reviewer:
- "Reuse" in the binding RIHA texts is reuse of **data** (no duplicate databases, base data from the authentic source), not reuse of software. "Architecture" is not a term of the regulation.
- Coordination is with five bodies (RIA, data protection authority, Statistikaamet, Maa- ja Ruumiamet, Rahvusarhiiv), not RIA alone.
- The State Assets Act rule is a power to publish plus a duty to share inside the state, not a "public money, public code" obligation.

## Old open questions

1. Read the Riigihangete seadus — **done** (§§ 1-3, 10, 85-88).
2. Read AvTS §§ 43^3, 43^7 and Regulation No. 58 — **done**; both in force; RIHA Regulation last amended with effect 01.01.2025.
3. Read the Riigivaraseadus provision of 2021 — **done** (§§ 28^1-28^4; "may publish", exception § 28^3(1)).
4. Identify current interoperability framework documents — **done** for the framework (koostoimeraamistik 2023 found and read; the 2011-2012 family is archived). "ELSA" was not located; legal status of the 2023 document remains open (new question 3).
5. 2025-2026 amendments to AvTS / RIHA Regulation — **done**: AvTS amended in 2025 and 2026 (list in the consolidated text; Chapter 5^1 provisions relied on unchanged since 2023-2025); RIHA Regulation unchanged since 01.01.2025.

## Sources opened on 2026-12-27

Primary law (Riigi Teataja public API, official):
- Avaliku teabe seadus, RT I, 30.06.2026, 10 (`/akt/130062026010`): Chapter 5^1 and §§ 44-46 read. Confirmed §§ 43^1-43^9, 43^2(2), 44.
- VV määrus nr 58 "Riigi infosüsteemi haldussüsteem", RT I, 29.12.2024, 15 (`/akt/129122024015`): §§ 1-13 read. Confirmed §§ 5, 6, 7 (incl. 7(11)), 8, 9, 10, 13.
- Riigihangete seadus, RT I, 03.07.2026, 7 (`/akt/103072026007`, version 01.11.2026-31.12.2026): §§ 1-3, 10, 85-88 read; supervision by the Ministry of Finance and review committee confirmed by text search.
- Riigivaraseadus, RT I, 11.07.2026, 28 (`/akt/111072026028`): §§ 3(3), 14(4), 28^1-28^4 read. Amending act `/akt/122052021002`: metadata confirmed (adopted 12.05.2021, published 22.05.2021, in force 01.06.2021).
- VV 03.01.2024 määrus nr 1 (cloud), RT I, 04.09.2026, 23 (`/akt/104092026023`): read in full.
- VV 25.05.2017 määrus nr 88 "Teenuste korraldamise ja teabehalduse alused" (`/akt/129122024019`): §§ 5-7 read; nothing on software choice; not added as an instrument.
- List of AvTS implementing acts (`/akt/130062026010/rakendus-aktid`): 11 acts; no regulation under § 43^2(2).

Guidance, policy, audit, case law (official sites):
- RIA, RIHAs kooskõlastamise ja registreerimise kord (PDF, ria.ee): resolves; order date 05.07.2018 confirmed.
- RIA RIHA page (EE1): resolves, last updated 28.04.2026.
- digiriik.eesti.ee: koostoimeraamistik pages, archive page, and the full document (docx dated 02.04.2023): pts 1, 1.2, 2.1, 2.2.2, 2.2.3, 5.1, 5.3.5 read.
- Tarkvara raamistik v2 (2012), archived PDF: pts 2.1, 4.1-4.10, 5.1-5.3 read.
- Eesti digiühiskond 2030 (mkm.ee PDF): principles and digital-state results read.
- justdigi.ee: reform announcement of 16.07.2026; IKT reform page (updated 11.11.2026); consolidation final report (passage on governance and legal mapping); digital-society programme drafts 2025-2028 and 2027-2030 (searched for open source, koodivaramu, development projects).
- valitsus.ee: commented agenda of the Government session of 17.12.2026 (items on the reorganisation from 01.01.2027).
- Riigikontroll: 2019 audit report (summary and risk section re-read, URL resolves); 2025 overview of IT investments (English summary page).
- Tallinna Halduskohus, case 3-11-2614, 13.12.2011 (Riigi Teataja court database): read; brand-specific ICT specification annulled under the then § 33(7) RHS (now § 88(6)). Seven other decisions returned by the search were opened and discarded as not relevant.
- Rahandusministeerium, questions and answers on the RHS (version 03.12.2024) and digest of court positions (05.09.2024): searched for market research and software.
- koodivaramu.eesti.ee public interface: 567 public projects on 2026-12-27; RIA general terms of use read.
- OSOR (secondary): 2021 news on the State Assets Act (resolves; no longer relied on); 2016 news on Tallinn schools (secondary, used only as a practice lead).

## Could not read (and what was tried)

- **eelnoud.valitsus.ee** (official drafts database): curl returns a JavaScript shell. The draft regulation on ICT development projects is known only from an unofficial mirror of ministry correspondence found by web search; it is **not cited** as a source and is recorded as open question 1. Needs a browser.
- **Riigi Teataja full-text search**: `POST /otsing/tervik-tekst` returned HTTP 500 for four body variants. Acts mentioning *koodivaramu* / *lähtekood* and municipal acts could not be searched.
- **koodivaramu.eesti.ee/e-gov/cfr** (cross-functional requirements): application shell only.
- **Küberturvalisuse seadus § 3**: not fetched; the addressees of the cloud regulation are given by reference only.
- **Riigikontroll 2025 overview**: full Estonian report not opened (summary page only).
- **mkm.ee** HTML page of the development plan returned 403; the PDF on the same host was read.
- Versions of RHS, AvTS and RVS applying from 01.01.2027 not read (the versions read end on 31.12.2026).

## Case law, audit, competition authority (item 4)

One court decision (above) and two audit documents. Nothing found applying RHS § 85(6), RVS §§ 28^1-28^4 or RIHA Regulation § 7(11); no competition-authority or Chancellor of Justice decision on these rules found by web search. Recorded as a search gap, not as absence.

## Practice (item 5)

- Code publication happens at scale (567 public projects in the state repository); individual publication decisions under RVS § 28^2 were not found as published documents.
- No published comparative assessment or non-reuse justification was found, and no rule requires one. § 85(6) explanations would be inside individual tender documents (procurement register not sampled).

## Sub-national (item 6)

Unitary state, single tier of local government. Municipal databases and procurements are under the national rules; the state-software rules do not cover municipal software. No municipal rule, strategy or resolution on open source, reuse or pre-purchase evaluation identified for Tallinn or Tartu (web searches, one restricted to tallinn.ee and riigiteataja.ee; local-act full-text search unavailable). No `level: city` instrument added. Tallinn's school open-source desktop programme (from 2014) is reported by a secondary source only.

## Proposed matrix change (for the human reviewer; `i18n` not edited)

Current `matrix.countries.EE.req`:
> Covered public information systems and databases are registered in RIHA, with approval and compliance checks supporting architecture, reuse and interoperability. Not a universal software comparison.

Proposed (`existing_entry_check.proposed_text`, 58 words):
> Databases must be coordinated with RIA and registered in RIHA before establishment, change or use, and before any tender is published (interoperability, no duplicate data collection). Software tenders must count life-cycle costs or explain why not. State-owned software may be published and is shared between state bodies on request. Open-source preference is soft law. No universal software comparison.

`force` ("Mandatory when in scope") and categories (C, D) can stay. `evidence` could become "RIHA coordination and registration; procurement documents; state code repository". Suggested addition to `data.json` sources for EE, if the reviewer accepts: the Riigi Teataja texts (EE6-EE11).
