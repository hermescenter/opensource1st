# Cyprus (CY) — legal research report, 2026-12-27

Task L-CY-national and L-CY-subnational (session of 27 December 2026, issue #24). Agent: Claude (Fable 5.2), subagent `legal-CY`. File changed: `countries/CY.json`. Not yet reviewed by a person.

## Result in short

- No statute in Cyprus orders a comparative assessment of software, an open-source priority or a reuse check before purchase. This is now based on the text of Law 73(I)/2016, not on a search result.
- New: the **Cloud Policy** published by the Deputy Ministry of Research, Innovation and Digital Policy on 3 April 2026 contains pre-purchase rules for cloud and SaaS: G-Cloud by default, mandatory evaluation of total cost of ownership and portability, exit clauses and an Exit Plan in every contract, exemptions approved centrally. It does not mention open-source software.
- New: the national interoperability framework **eGIF v2.0** says reuse of existing government components "shall be examined by priority" and names open source as "a reasonable alternative". Its formal adoption act was not found.
- New: a prior-approval gate for ICT projects of EUR 300,000 and above existed from May 2015 to June 2020 (eGovernment Board, Council of Ministers decision 78.837). It was abolished and the competence moved to the Deputy Ministry. The present procedure was not found.
- New: two Audit Office special reports (2020 and 2026) on supplier dependence, missing cost analyses and missing comparison of alternatives in ICT contracts.
- Confidence raised from low to **medium** (not high: two statutes were read as unofficial consolidations through the Internet Archive, and the Council of Ministers decision on the Cloud Policy was not opened).

## What changed in `countries/CY.json` and why

| Field | Change | Reason |
|---|---|---|
| `summary` | Rewritten | Primary texts read; governance instruments found |
| `existing_entry_check` | `uncertain` → `corrected`, with `proposed_text` | See "Proposed matrix change" |
| `CY-73-2016` | Article numbers added (37, 38, 39, 29, 67, 68, 72, 84, 95); `in_force_from` null → 2016-04-28; Gazette No. 4565 of 28.4.2016; URL changed from CyLaw to the Treasury's legislative framework page | Text read; cylaw.org blocks this client |
| `CY-14-2020` | `in_force_from` 2020-02-01 → **2020-03-01** (art. 14); arts. 3, 4(2), 6(3)(δ), 12 added; amendment 95(I)/2023 noted; URL changed from the OSOR report to the CyLaw text | The earlier date was an approximation from a secondary report |
| `CY-CLOUD-POLICY-2026` | New instrument | Found on gov.cy |
| `CY-EGIF-2` | New instrument | Found on gov.cy |
| `CY-CM-78837-2015` | New instrument, status `repealed` | Known from the Audit Office report that reproduces it |
| `CY-AUDIT-TYP-01-2020`, `CY-AUDIT-EE-EY-07-2026` | New instruments (type `audit`) | Read on gov.cy; the audit observatory already holds them as cases |
| `analysis.*` | All eight fields rewritten | Evidence changed |
| `open_questions` | 4 old items closed or rewritten; 9 items now, each with what was tried | Rule 8 |
| `new_sources` | CY1-CY2 kept, CY3-CY16 added | |
| `categories` | Not changed (E) | Human decision |

Corrections to earlier claims (2): the commencement date of Law 14(I)/2020, and the statement that the articles on market consultation "were not identified" (art. 37).

Earlier open questions: (1) open Law 73(I)/2016 and find the articles — closed; KDP 138/2016 still not opened. (2) DITS/DMRID instruments on ICT approval and interoperability — partly closed (eGIF, Cloud Policy, abolished Board found; present approval procedure still open). (3) Treasury circulars and Auditor General reports — closed (circular list read, two reports read). (4) 2025-2026 strategy updates and open-source commitments — partly closed (Cloud Policy, strategic plan read; Digital Strategy PDF has no text layer).

## Sources opened on 2026-12-27

| URL | What was confirmed |
|---|---|
| https://publicprocurement.gov.cy/monades/armodia-arxh-dhmosiwn-symbasewn/rythmistiko-plaisio/nomo8etiko-plaisio/ | Treasury list of procurement laws. Its "consolidated edition" PDF of Law 73(I)/2016 (documents/97) is a one-page pointer to CyLaw |
| https://web.archive.org/web/20260713185051/https://cylaw.org/nomoi/enop/non-ind/2016_1_73/full.html | Consolidated Law 73(I)/2016 (unofficial CyLaw consolidation): arts. 2, 29, 37-41, 67, 68, 72, 84, 95; amendment history 205(I)/2020, 74(I)/2022, 113(I)/2025 |
| https://web.archive.org/web/20241125225039/https://cylaw.org/nomoi/arith/2016_1_073.pdf | Scan of the Gazette: Ε.Ε. Παρ. Ι(Ι), Αρ. 4565, 28.4.2016 (first page only) |
| https://web.archive.org/web/20240523225007/http://www.cylaw.org/nomoi/enop/non-ind/2020_1_14/full.html | Law 14(I)/2020, whole text; in force 1 March 2020 |
| https://publicprocurement.gov.cy/monades/armodia-arxh-dhmosiwn-symbasewn/rythmistiko-plaisio/egkyklioi/ | List of circulars ΓΛ/ΑΑΔΣ 053-119 and ΚΕΑΑ 01-21: none on software or ICT |
| https://publicprocurement.gov.cy/monades/armodia-arxh-dhmosiwn-symbasewn/rythmistiko-plaisio/kanonismoi/ and .../katey8ynseis-politikhs/ | Lists of regulations and policy directions: none on software (titles only) |
| https://www.gov.cy/dmrid/documents/cloud-policy/ and the PDF "Παράρτημα Ι" | Cloud Policy v0.3 of 10.2.2026, sections 1.2, 1.3, 2.2-2.4, 3, 5.1-5.5, 11 |
| https://www.gov.cy/media/sites/13/2026/04/Cloud-Controls-and-Governance-Final-1.docx | Architecture Board, exit planning, FS903 feasibility study under DITS STD-105 |
| https://www.gov.cy/media/sites/13/2026/04/Cloud-Strategy-Architecture-Final-1.docx | Openness and lock-in principles; keyword scan only |
| https://www.gov.cy/dmrid-dits/documents/cyprus-egovernment-interoperability-framework/ and the PDF | eGIF v2.0 (13.7.2017): principles 8 and 10, sections 6.7, 10.1, 11.1, 11.2 |
| https://www.gov.cy/dmrid/documents/stratigiko-schedio-2027-2029/ (docx dated 25.6.2026) | National cloud policy, G-Cloud, Enterprise Architecture Office; no mention of open source |
| https://www.gov.cy/dmrid/tmima-ypiresion-pliroforikis-typ-2/ and https://www.gov.cy/dmrid-dits/about/poioi-eimaste/ | Role of the Department of Information Technology Services |
| Audit Office Special Report ΤΥΠ/01/2020 (gov.cy/media/sites/12/2024/08/2020-07-24-…pdf) | Summary, recommendations, sections on the eGovernment Board (decision 78.837, EUR 300,000 threshold, abolition 10.6.2020), Annex 2.1 (STD-902) |
| Audit Office Special Report ΕΕ-ΕΥ 07/2026 (gov.cy/media/sites/12/2026/02/…pdf) | Sections 1.1.5, 1.2, 1.2.1, 1.6 and recommendations |
| Audit Office Special Reports ΥΦΕΚΨΠ/01/2024 and ΥΦΕΚΨΠ/01/2025 | Keyword scan only: nothing on project approval, open source or cloud; not cited |
| https://www.gov.cy/dmrid/apofaseis-symvoylioy-prosforon/ and https://www.gov.cy/dmrid-dits/documents/apofaseis-anathesis-symvaseon/ | Award decisions published by year 2019-2026 (index pages only) |
| https://interoperable-europe.ec.europa.eu/…/OSS%20Country%20Intelligence%20Report%20Cyprus%202024.pdf | Still resolves; secondary |
| https://cyprus-mail.com/2026/09/22/cloud-technology-becomes-routine-as-cyprus-targets-strategic-resilience | Press, secondary: Council of Ministers approval of the Cloud Policy in March 2026 |

## What could not be read

- **cylaw.org** (live): HTTP 403, Cloudflare block, with a normal browser User-Agent. Read through Internet Archive snapshots instead; these are unofficial consolidations.
- **Official Gazette** texts of Laws 73(I)/2016 (beyond the first page of the scan), 14(I)/2020 and the amending laws 205(I)/2020, 74(I)/2022, 113(I)/2025, 95(I)/2023: not opened.
- **Council of Ministers decision** approving the Cloud Policy: not found on any official page.
- **gov.cy/dmrid/documents/page/2/ … /4/**: HTTP 403 (Azure WAF JavaScript challenge), three attempts with 6 s spacing. Needs a browser.
- **Digital Strategy Cyprus 2020-2026 (r. 2026)**, https://www.gov.cy/app/uploads/sites/13/2026/03/Digital-Strategy-Cyprus-2020-2026.pdf: downloaded (11 MB, 20 pages), no text layer. Needs OCR.
- **Treasury circular ΓΛ/ΑΑΔΣ 101**: scanned, imperfect text layer; keyword scan only.
- **Tender Review Authority**: http://www.tra.gov.cy/aap/aap.nsf/… redirects to HTTPS and returns 404; https://www.tra.gov.cy/ did not connect. No case law found.
- **DITS standards STD-105, STD-902, FS903**: referred to in official documents, not published on the pages opened.
- The 2020 EU Digital Public Administration factsheet for Cyprus was opened as a lead only (it is the 2020 edition under a generic file name) and is not cited.

## Sub-national level

Cyprus is unitary; municipalities and communities are the only sub-national level. No municipal rule or strategy on open source, reuse or pre-purchase software evaluation was identified (Greek-language web searches for the four largest municipalities; municipal sites were not crawled). The Cloud Policy announces its extension to local authorities "in the near future". No instrument with `level` was added.

## Proposed matrix change (for the human reviewer; `i18n` not edited)

Current `matrix.countries.CY.req`: "Public Procurement Law 73(I)/2016; central IT governance may also apply. No software-specific comparison verified."

Proposed (`existing_entry_check.proposed_text`, 43 words): "Law 73(I)/2016, art. 37: market consultation optional. Cloud Policy (2026): G-Cloud by default, total cost of ownership and portability criteria, exit clauses, central exemptions. Interoperability framework eGIF: reuse of government components examined first, open standards. No open-source priority or software comparison duty identified."

Also for the reviewer: `force` could change from "Open research question" to "Government policy (central administration)" and `evidence` to "Cloud selection criteria; audit reports". The category stays E in the file; whether the Cloud Policy's exemption mechanism justifies C or D is a legal judgement. Before accepting, the Council of Ministers decision should be located.

## Method note

The Treasury's "consolidated edition" file of Law 73(I)/2016 is only a pointer to CyLaw, and CyLaw blocks non-browser clients. For Cyprus the workable route is the Internet Archive `id_` snapshot of the CyLaw page (encoding windows-1253). Audit Office special reports are a reliable official source for the content of unpublished Council of Ministers decisions on ICT governance.
