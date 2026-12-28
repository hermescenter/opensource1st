# Malta (MT) — legal research report, 2026-12-27

Task L-MT-national and L-MT-subnational (session of 27 December 2026, issue #24). Agent: Claude (Fable 5.2), subagent `legal-MT`. File changed: `countries/MT.json`. Not yet reviewed by a person.

## Result in short

- The **matrix row is confirmed**. The Open Source Software Policy GMICT P 0097 v3.0 was read in full for the first time (four pages, 12 statements). Active consideration of OSS, total cost of ownership with exit and transition costs, reuse-first and "reasons for non-reuse whenever requested" are all in the text (statements 1 and 8).
- New: the **Enterprise Architecture Policy GMICT P 0067 v4.0**, effective 8 January 2026, issued by the Principal Permanent Secretary. It applies to the procurement of all ICT solutions: reuse of existing public ICT assets "to the maximum extent possible", data export, and "a documented technology roadmap and exit strategy" for every solution. MITA is named national competent authority for the Interoperable Europe Act.
- New: the **Centralised Digital Enabling Services Policy GMICT P 0121** (v4.0 read): preference for services provided through MITA; lock-in and exit strategy to be considered in contracts for alternatives. Later versions and the **Cloud Services Policy GMICT P 0124** (2024) could not be opened.
- The **Public Procurement Regulations (S.L. 601.03)** were read on legislation.mt: reg. 47 (market consultation, optional), reg. 53 (technical specifications), reg. 153(b), reg. 240, Schedule 4 (MITA is a central purchasing body). No software-specific rule.
- All of this is **government policy, not law**. No sanction, no publication duty, no written comparative assessment, no ex-ante approval gate found.
- No published reuse justification or comparative assessment was found. No sub-national rule was found; the national policies cover local councils by definition.
- Confidence raised from low to **medium** (not high: the GMICT policies were read on Internet Archive captures of the official files because mita.gov.mt blocks this client; two policies, the Board decisions and the audit reports were not opened today).

## What changed in `countries/MT.json` and why

| Field | Change | Reason |
|---|---|---|
| `summary` | Rewritten | Primary texts read |
| `existing_entry_check` | `uncertain` → `confirmed`, no `proposed_text` | Policy text read; see "Proposed matrix change" |
| `MT-GMICT-P0097` | Provision rewritten with statement numbers 1-12 and the deviation clause | Text read |
| `MT-SL601.03` | `in_force_from` 2016-09-01 → **2016-10-28**; citation now lists amendments up to L.N. 47 and 110 of 2025; regs. 1, 21-22, 47, 53, 59, 104, 105, 153, 240 and Schedule 4 from the text | Consolidated PDF read; the earlier entry rested on secondary extracts |
| `MT-DM2014` | URL changed from the OSOR report to a copy of the strategy itself (ITU repository); quote verified | The earlier entry knew the strategy only through a secondary report |
| `MT-GMICT-P0067`, `MT-GMICT-P0121`, `MT-CAP595`, `MT-MITA-STRATEGY-2024`, `MT-MALTA-DIGITALI`, `MT-NAO-ITLC-2020` | New instruments (6) | Found and read (the audit entry: read by the audit observatory on 2026-12-24, see below) |
| `analysis.*` | All eight fields rewritten | Evidence changed |
| `open_questions` | 4 old items closed or rewritten; 11 items now, each with what was tried | Rule 8 |
| `new_sources` | MT2-MT4 kept, MT5-MT18 added | |
| `confidence` | low → medium | |
| `categories` | Not changed (A, D) | Human decision |

Corrections to earlier claims (3):

1. In-force date of S.L. 601.03: 28 October 2016, the date printed under the title of the consolidated text, not 1 September 2016.
2. "Government OSS is to be published under the EUPL" was too strong. Statement 10 says organisations "shall consider" distributing their code as open source, case by case; statement 12 fixes the EUPL as the licence when they do.
3. "Whether the GMICT policies bind local councils is unknown": the GMICT Vocabulary v16.0 says "Entities also comprise Foundations and Local Councils", and Entities are part of the Public Administration to which the policies apply.

Earlier open questions:

1. Obtain GMICT P 0097 and verify clauses — **closed**. No newer version: the file under `/2025/10/` is still v3.0 of 18 July 2019.
2. Read S.L. 601.03 and confirm in-force date and amendments — **closed** up to the consolidation of 27 June 2025; a possible 2026 amendment remains open.
3. Current national digital strategy and guidance on OSS in tenders — **partly closed**: Malta Diġitali 2022-2027 and the MITA Strategy 2024-2026 read (neither mentions open source); Department of Contracts guidance not reachable.
4. Other GMICT policies — **closed** for P 0067 and P 0121 v4.0; P 0124, later P 0121 versions and the deviation procedure remain open.

## Sources opened on 2026-12-27

| URL | What was confirmed |
|---|---|
| https://web.archive.org/web/20261212075509/https://mita.gov.mt/wp-content/uploads/2025/10/GMICT_P_0097_Open_Source_Software.pdf | GMICT P 0097 v3.0, published and effective 18 July 2019, statements 1-12, deviation clause, issuing authority MITA. Whole text |
| https://web.archive.org/web/20261219212116/https://mita.gov.mt/wp-content/uploads/2026/03/GMICT_P_0067_EnterpriseArchitecture.pdf | GMICT P 0067 v4.0, published and effective 8 January 2026, statements 1-20, issuing authority Principal Permanent Secretary. Whole text |
| https://web.archive.org/web/20250420185856/https://mita.gov.mt/wp-content/uploads/2020/07/GMICT_P_0121_Centralised_Digital_Enabling_Services.pdf | GMICT P 0121 v4.0, 10 June 2020, statements 1-7 |
| https://web.archive.org/web/20250909154556/https://mita.gov.mt/wp-content/uploads/2025/08/GMICT_X_0003_Vocabulary_v16.pdf | Vocabulary v16.0 (6 August 2025): Public Administration, Entity (includes Local Councils), Agent (MITA), Assessor, CIO |
| https://web.archive.org/web/20250814163159/https://mita.gov.mt/portfolio/ict-policy-and-strategy/gmict-policies/ | List of GMICT policies; "The policies apply to all the Public Administration"; existence of the Cloud Services policy and of the Deviation Procedure |
| https://web.archive.org/web/20250809215146/https://mita.gov.mt/portfolio/ict-policy-and-strategy/gmict-policies/gmict-awareness-announcements/ | Publication history: 13 September 2024 (Cloud Services Policy v1.0, P 0121 v5.0), 9 December 2019 (P 0067 v3.0 replaces three policies; assessment forms repealed) |
| https://legislation.mt/eli/sl/601.3/eng and `/eng/pdf` | S.L. 601.03, consolidated text, point in time 27 June 2025, 171 pages: regs. 1, 21-22, 47, 53, 59, 104, 105, 153, 240, Schedules 3 and 4. Full-text search: no "software", no "open source" |
| https://legislation.mt/eli/ln/2025/110/eng | L.N. 110 of 2025, Government Gazette No. 21,460 of 27 June 2025 (record page only) |
| https://legislation.mt/eli/cap/595/eng/pdf | Public Administration Act, Cap. 595: commencement 1 March 2019, arts. 15 and 28 (directives) |
| https://digitalskills.mdia.gov.mt/wp-content/uploads/2023/12/MITA-Strategy-2024-2026.pdf | MITA Strategy 2024-2026 (December 2023): guiding principles, section 5.3. Keyword search plus the two passages read; no "open source" |
| https://www.maltadigitali.mt/ and the strategy PDF | Malta Diġitali 2022-2027: keyword search only; no "open source", "open standard", "lock-in", "procure", "sovereign" |
| https://www.itu.int/…/Malta_2014_Digital%20Malta%202014%20-%202020.pdf | Digital Malta 2014-2020: "Equal consideration will be given to open source and closed source software" |
| https://interoperable-europe.ec.europa.eu/…/OSS%20Country%20Intelligence%20Report_MT.pdf | Still resolves; secondary |
| https://joinup.ec.europa.eu/…/NIFO_2024%20DPAF_Malta_vFinal.pdf | Digital Public Administration Factsheet 2024; secondary, nothing on open source |

Web searches run (results used as leads only): Department of Contracts circulars on ICT and MITA; ICT project approval and OPM circulars; Public Contracts Review Board and Court of Appeal decisions on software tenders; NAO audits of software licences; 2026 amendments of S.L. 601.03; local councils, regional councils and Gozo with open source; government code repository and EUPL; MITA establishment order; OSOR reports after 2020.

## What could not be read

All sites of the Maltese government on the shared web platform answer HTTP 403 (Cloudflare "Attention Required") to curl with a browser User-Agent and to WebFetch. Only legislation.mt, maltadigitali.mt and digitalskills.mdia.gov.mt answered. The Internet Archive was partly offline during the session.

- **mita.gov.mt** (live): 403. Read through Internet Archive captures of the official files where they exist. Not captured or broken: GMICT P 0124 Cloud Services Policy (capture of the 2024/10 URL returns 530; no capture of the 2025/10 URL), GMICT P 0121 v5.0 and the 2026 files, GMICT R 0004 Deviation Procedure, Vocabulary v17.0.
- **procurement.mita.gov.mt**: 403 live; index pages read in the archive; the "High Level ICT Blueprint" document is not archived.
- **contracts.gov.mt** (circulars archive, 2026 background notes to circulars and procurement policy notes): 403, no archive capture.
- **pcrb.gov.mt** (decisions): 403, no archive capture. Cases indexed by search engines as software-related were not read and are not cited.
- **nao.gov.mt** and **parlament.mt**: 403, no archive capture. The two local-council IT audits are cited from the reading made by the audit observatory run on 2026-12-24 (`audit/data/jurisdictions/MT.json`); the instrument and sources carry `consulted: 2026-12-24` and say so.
- **economy.gov.mt** (Digital Decade Strategic Roadmap, 2026 revision): 403, no archive capture.
- **cloud.gov.mt** (terms of the Hybrid Cloud Platform): 403.

These need a browser on a residential route, as already done for the audit observatory.

## Points for the human reviewer

- **Binding force.** P 0067 v4.0 is issued by the Principal Permanent Secretary, who under art. 15 of Cap. 595 can issue directives binding on public officers. The policy does not call itself a directive. The file says the link is not established. If a lawyer finds it is, `binding` for P 0067 could move from `policy` to `binding-central-only`.
- **Category.** A and D were not touched. The texts support a reuse-first and consider-OSS rule with justification on request (soft comply-or-explain), in policy form.
- **MT-GMICT-P0121** carries the date of v4.0 because that is the version read; the current version is unverified.
- **MT-DM2014** is cited from a copy on the ITU site, not from a Maltese official host.
- **MT-NAO-ITLC-2020** was not re-opened in this run.

## Sub-national level (L-MT-subnational)

Malta is a unitary state. Local government is made of local councils and regional councils under the Local Government Act (Cap. 363). No own rule, strategy or resolution on open source, reuse or pre-purchase software evaluation was found for any council or for Gozo. No instrument with `level` was added. The national GMICT policies cover local councils through the Vocabulary definition. Searched: web search (terms above) and the NAO local-council audits as held by the audit observatory. The procurement regulations under Cap. 363 were not read.

## Proposed matrix change

None. Verdict `confirmed`. Optional addition for the reviewer: mention GMICT P 0067 v4.0 (2026) next to P 0097, for example "… and Enterprise Architecture Policy P 0067 v4.0 (2026): reuse of existing public ICT assets and a documented exit strategy for every solution."
