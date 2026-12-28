# Ireland (IE) — legal research report, 2026-12-27

Task `L-IE-national` + `L-IE-subnational` (session of 27 December 2026, issue #24). Agent: Claude (Fable 5.2), Claude Code.
File changed: `countries/IE.json`. Nothing else was touched. `categories` (`C`) and `i18n` are unchanged.

## Bottom line

- The full text of **Circular 14/2021** was read for the first time (the 5 December draft had only the landing page). The matrix row is **confirmed**.
- No Irish statute, regulation or circular was identified that requires a comparative assessment of proprietary and open-source software, a reuse search or an open-source priority. On 8 December 2026 a Dáil question asked the Minister to "specify the rule or confirm that no such requirement exists"; the reply named no rule and pointed only to optional preliminary market consultation.
- Confidence raised from **low** to **medium**: all core legal claims now rest on primary texts read today; some practice items remain unread or closed (see "Could not be read").
- No matrix change proposed (`verdict: confirmed`, `proposed_text: null`).

## What changed and why

| Item | Before (2026-12-05) | Now | Evidence |
|---|---|---|---|
| Circular 14/2021 text | Not read | Read in full | PDF `assets.gov.ie/static/documents/142021.pdf` (9 pages, ref. DPE 034/010/2021) |
| `in_force_from` of Circular 14/2021 | 2021-08-18 | **2021-07-01** | Part 1 s. 2: "This Circular applies from 1 July 2021"; 18 August 2021 is the gov.ie publication date |
| Circular 02/16 status | in-force (provisional) | **repealed** | Circular 14/2021, cover letter: "This Circular supersedes ... Circular 02/2016" |
| S.I. 284/2016 amendments | Not checked | Checked | Irish Statute Book chronological table (updated to 14 December 2026): only S.I. 203/2017, Regs. 57, 72, 76; Regs. 40-42, 67-68 unamended |
| Connecting Government 2030 | Known via OSOR (secondary), URL pointed to OSOR | Strategy text read, URL now gov.ie | One open-source sentence: building blocks "embracing an open-source approach, as appropriate" |
| Department name | Unclear (DPENDR) | Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation | gov.ie circular page and Dáil record |
| Instruments | 5 | 18 | see below |

### Content of Circular 14/2021 now recorded

- Scope: voted or centrally funded bodies; non-commercial state bodies with administrative budget of EUR 5m+ and ICT spend of EUR 100,000+; smaller ones via the parent Department. Commercial state bodies are out of scope (also confirmed by a ministerial reply, Dáil Q. 206 of 7 July 2026).
- Trigger: specific DGOU approval for every new initiative above EUR 25,000, for any initiative not using central shared services or frameworks (any value), and for significant variations; request before publication of procurement documents; no retrospective approval.
- Not required for recurring business-as-usual expenditure: renewals of installed systems normally escape a fresh evaluation.
- Evaluation criteria (s. 5): strategy alignment, engagement with OGCIO on Build to Share, business case and value for money, commonalities with other bodies, use of central frameworks, governance.
- Costs on a total-cost-of-ownership basis over contract life or five years (s. 6).
- Peer Review: approval in principle only above EUR 2m; DGOU-managed from EUR 5m; self-managed EUR 2-5m.
- Consequence of non-compliance: special approval arrangements, sanction revoked.
- No mention of open source, code reuse, lock-in or exit.

### Instruments added

| id | What | Why it matters |
|---|---|---|
| IE-C05-2023 | Circular 05/2023, s. 3.1 | Encourages preliminary market consultation, case by case (permissive) |
| IE-OGP-GUIDELINES-2023 | OGP Guidelines v3, paras 67-72, 87-88 | Business case first; check central frameworks; PMC optional; Circular 40/2002 returns |
| IE-C16-2013 | Circular 16/13 | Value-for-money justification when a central framework is not used (comply-or-explain, not on software choice) |
| IE-CLOUD-ADVICE-2025 | OGCIO Cloud Computing Advice Note, May 2025 | Cloud-first, documented decisions, TCO, exit strategy (advice) |
| IE-OGP-CLOUD-2025 | OGP Cloud Services Procurement Guidance Note, May 2025 | Pre-market engagement, lock-in, exit management, sample exit clause (guidance) |
| IE-DIGITAL-AI-2030 | Digital Ireland strategy, 18 February 2026 | No open-source content; sovereignty declaration noted; central AI procurement under study |
| IE-NPPS-2026 | National Public Procurement Strategy 2026-2030, 5 August 2026 | No software, open-source or lock-in action; A1.10 supports on market engagement by Q2 2027 |
| IE-PQ-2026-12-08 | Dáil written answers 282-284 | Direct question on an open-source assessment rule; reply names none |
| IE-PQ-2026-10-06 | Dáil written answers 164, 166 | OGP "does not set IT policy"; open-source suitability left to each IT unit |
| IE-DAIL-2026-07-07 | Dáil priority question 2 | Central licence-renewal framework tender cancelled; no examination of alternatives reported |
| IE-CAG-V9-2023 | Appropriation Account 2023, Vote 9 | Declared non-compliant direct award of software licences (EUR 37,507) |
| IE-IG-2023 | Infrastructure Guidelines | Successor of the Public Spending Code referred to by the circular (page only) |
| IE-LG-DIGITAL-2030 | Local Government Digital and ICT Strategy 2030 | Sub-national: voluntary sharing and reuse, no open source, no gate (`level: local`) |

Note on `level`: the track spec lists `region|city`. The only sub-national instrument found is a strategy of the whole local-government sector (31 city and county councils), so it is marked `level: local`; a reviewer may prefer another value.

Neutrality: the Dáil record names a vendor and several products; the country file describes the framework as "renewal of one vendor's software licences" without naming them.

## Open questions of 5 December: status

1. Read Circular 14/2021 — **closed**.
2. Date discrepancy 1 July / 18 August 2021 — **closed** (application date vs publication date).
3. Amendments to S.I. 284/2016 and new procurement legislation — **closed** for amendments; no new Act; national legislation is announced only for the future revision of the EU directives (kept as a follow-up item).
4. Connecting Government 2030, Build to Share, OGP frameworks, Public Spending Code — **closed** for the first three; Infrastructure Guidelines PDFs not read (rewritten as open question).
5. Department name and DGOU publications — **closed** for the name; no DGOU decisions or templates are published (rewritten as open question on the non-public eDGOU templates).

Closed: 4 of 5 fully, 1 partly. Nine open questions remain in the file, each with what was tried.

## Sources opened today (all 2026-12-27)

| URL | What was confirmed |
|---|---|
| https://www.gov.ie/en/department-of-public-expenditure-infrastructure-public-service-reform-and-digitalisation/circulars/142021-arrangements-for-oversight-of-digital-and-ict-related-initiatives-in-the-civil-and-public-service/ | Resolves (200); published and effective 18 August 2021; links the PDF |
| https://assets.gov.ie/static/documents/142021.pdf | Full circular text (see above) |
| https://www.ogcio.gov.ie/en/corporate-pages/policy/digital-oversight/ | Unchanged; "applies from 1 July 2021" |
| https://www.ogcio.gov.ie/en/corporate-pages/policy/build-to-share/ , `/strategies/` , `/cloud-advice/` , `/en/publications/` | Build to Share = central shared infrastructure and applications; CG2030 replaces earlier strategies; no DGOU outputs published |
| https://circulars.gov.ie/pdf/circular/per/2016/02.pdf | Still served; content as cited; superseded |
| https://www.irishstatutebook.ie/eli/2016/si/284/made/en/print | Regs. 1(2), 40, 67, 68 re-read |
| https://www.irishstatutebook.ie/isbc/si2016_251-300.html | Only S.I. 203/2017 amends S.I. 284/2016 |
| https://assets.gov.ie/static/documents/connecting-government-2030-a-digital-and-ict-strategy-for-irelands-public-service-e7a3.pdf | Strategy text, March 2022 |
| https://assets.gov.ie/static/documents/Cloud_Computing_Advice_Note_2025_-_PDF.pdf | Cloud-first, documentation, exit strategy |
| https://assets.gov.ie/static/documents/OGP_Cloud_Services_Procurement_Guidance_Note_-_May_2025.pdf | s. 2.4, lock-in, CCT.5, clause 27 |
| https://assets.gov.ie/static/documents/OGP_Public_Procurement_Guidelines_2023_WEB.pdf | paras 67-72, 87-88 |
| https://www.gov.ie/en/office-of-government-procurement/publications/preliminary-market-consultations/ | "There is no legal requirement for a PMC" |
| https://assets.gov.ie/static/documents/circular-05-2023-initiatives-to-assist-smes-in-public-procurement.pdf | s. 3.1; applies to all public sector bodies from publication (28 March 2023) |
| https://circulars.gov.ie/pdf/circular/per/2013/16.pdf | paras 2 and 4 |
| https://assets.gov.ie/static/documents/5e511b3a/National_Digital_and_AI_Strategy_2030.pdf | No "open source"; AI procurement passage; sovereignty footnotes |
| https://assets.gov.ie/static/documents/621ffc7d/20260805_National_Public_Procurement_Strategy_2026-2030_WEB_3.pdf | Action A1.10; no software or open-source action |
| https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-12-08/writtens/mul@/main.xml | Questions 281-284 and replies |
| https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/writtens/mul@/main.xml | Questions 164-166 and replies |
| https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-07-07/debate/mul@/main.xml | Priority question 2 |
| https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-07-07/writtens/mul@/main.xml | Question 206 (commercial state body outside the circular) |
| https://www.audit.gov.ie/en/find-report/publications/2024/vote-9-office-of-the-revenue-commissioners.pdf | Non-compliant software-licence direct award, 68 non-competitive contracts |
| https://www.gov.ie/en/department-of-public-expenditure-infrastructure-public-service-reform-and-digitalisation/collections/infrastructure-guidelines/ | Replaces Public Spending Code capital requirements (page only) |
| https://localgov.ie/sites/default/files/2024-09/digital-ict-strategy_2024_2030_web_final-compressed.pdf | Commitments 30, 31, 34, 38; Build to Share case study; no "open source" |
| gov.ie press releases of 17 February 2026 (AI pre-market consultation) and 18 November 2025 (digital sovereignty declaration) | Dates and content |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSS%20Country%20Intelligence%20Report%20Ireland%202024_0.pdf | Resolves (secondary source, labelled as such) |

Method note (reusable): the Oireachtas questions API (`https://api.oireachtas.ie/v1/questions`, max 1,000 records per request, paged by month) lets an agent filter question texts locally and then read the official answers from the daily Akoma Ntoso XML on `data.oireachtas.ie`. This works where `www.oireachtas.ie` shows a CAPTCHA. It is how the three parliamentary records were found. Worth adding to the country prompt for IE.

## Could not be read

- `www.oireachtas.ie/en/debates/...` pages: HTTP 405 with a CAPTCHA (not solved). Read through open-data XML instead.
- `https://circulars.gov.ie/pdf/circular/per/2021/14.pdf` and `.../2023/05.pdf`: 404; the circulars were read from `assets.gov.ie`.
- Circular 40/2002: text not opened (known through the OGP Guidelines and the Vote 9 account).
- Infrastructure Guidelines PDFs: not read.
- eDGOU templates, Peer Review guidance, DGOU decisions: not public.
- Deferred replies to Dáil Q. 281 (8 December 2026) and Q. 165 (6 October 2026): not yet in the record.
- courts.ie judgments: not searched directly; web search found no judgment on software specifications or the DGOU gate.
- Council-level documents (minutes, resolutions): not searched systematically; the reported shared open-source web platform of councils rests on secondary sources and is flagged as unverified.
- Audit-side items listed in `audit/data/jurisdictions/IE.json` (2007 eGovernment special report, 2008 report on terminated ICT projects, 2016 Revenue account) were not re-verified here; only the 2023 Vote 9 account was opened.

## Proposed matrix change

None. The row "Circular 14/2021 establishes DGOU oversight for relevant public-service digital and ICT initiatives, including evaluation and governance review." matches the text. Optional refinement for the human reviewer, not proposed as a correction: mention the EUR 25,000 threshold, approval before publication of procurement documents, and the total-cost-of-ownership rule. Category `C` still fits (prior approval gate); no element of categories A or B was found.
