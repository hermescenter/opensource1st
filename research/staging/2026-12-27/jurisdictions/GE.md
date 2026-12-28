# Georgia (GE): first legal analysis, staging report

Task newj-GE, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/GE.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | Georgia |
| cats | B, D |
| force | General procurement law (binding); digital-governance statute with soft enforcement |
| req | Procurement law (2005 Law, Art. 8¹; Order No. 78/2025) requires market research before every tender and direct award, published in the e-procurement system; direct awards for exclusive rights need the procurement agency's agreement. No software-specific comparison, reuse or open-source rule identified; information systems are notified to the Digital Governance Agency after creation, under a technological-neutrality principle. |
| evidence | Market research notice and record; agency agreement for direct awards; registry notification after go-live |

## Bottom line

- No software-specific rule on comparative assessment, reuse-first or open-source priority was identified. This is a research gap, not proof of absence: the 2025-2030 digital strategies and the Digital Governance Agency's secondary acts could not be read.
- Binding today: Law on Public Procurement of 2005, Art. 8¹ (mandatory market research, *ბაზრის კვლევა*) and Order No. 78 of 30 December 2025 of the State Procurement Agency (in force 1 January 2026): notice in the MRS module of the electronic system plus one more method, before each tender and each direct award; successful with at least two responding suppliers; valid three months. It is a market and price sounding, not a comparison of solution types.
- Lock-in gate: direct award for exclusive rights only if no reasonable alternative exists, and direct award to the original supplier capped at the initial value; both need prior agreement with the State Procurement Agency (2005 Law, Art. 10¹(3)(a), (c), (3³)). Specifications: functional description preferred, no trademarks or manufacturers except with "similar"/"equivalent" (Art. 12¹(6)).
- Digital side: Law on the Unified State Registry of Information (2011): notification of new or changed information systems to the Digital Governance Agency within 30 days after creation; stated principle of technological neutrality; recommendations and warnings only. The Agency sets standards, runs the state cloud and builds software for other bodies under agreements; it does not approve purchases.
- EU link: Georgia approximates (does not transpose) EU procurement law under the Association Agreement, Chapter 8 and Annex XVI, drafted against Directive 2004/18/EC (technical specifications are a mandatory phase-2 element). The 2023 Law on Public Procurement (Art. 46 market research, Art. 49 specifications with optional transfer of intellectual property, Art. 33 negotiated procedure without publication) applies to procurements announced from 1 January 2030, after a new postponement by Law No. 1687 of 10 June 2026.
- Regional level: Adjara has a shared government IT service (Decree No. 12/2017) that advises on technical characteristics for equipment purchases; no software rule found. Municipal level not researched.
- Case law and audit findings: none identified (sources unreadable, see below).

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| GE1 | Law on Public Procurement No. 1388 (2005), https://matsne.gov.ge/en/document/view/31252 | direct; official English consolidated version marked final; Georgian final downloaded, spot-checked |
| GE2 | Order No. 78 of 30 December 2025 (market research rule), https://matsne.gov.ge/ka/document/view/6727186 | direct; initial version only (consolidated version is paid) |
| GE3 | Law on Public Procurement No. 2549 (2023), Georgian final consolidated version, https://matsne.gov.ge/ka/document/view/5714621 | direct; Arts. 99-100 read in Georgian |
| GE4 | Same Law, official English consolidated version of 10 June 2026, https://matsne.gov.ge/en/document/view/5714621 | direct; Arts. 33, 46-49 read |
| GE5 | Law on the Unified State Registry of Information No. 4634 (2011), https://matsne.gov.ge/ka/document/view/1338521 | direct; Georgian final version plus English translation of the initial version |
| GE6 | Law on the LEPL Digital Governance Agency No. 6297 (2020), https://matsne.gov.ge/ka/document/view/4893222 | direct; Georgian final version plus English translation of the initial version |
| GE7 | EU-Georgia Association Agreement, OJ L 261, 30.8.2014, CELEX 22014A0830(02) | Internet Archive capture (19 December 2024) of the official EUR-Lex page; EUR-Lex returned HTTP 202 with an empty body |
| GE8 | Adjara Government Decree No. 12 of 17 May 2017 (Information Technologies Service), https://matsne.gov.ge/ka/document/view/3673856 | direct; initial version only |

## Could not be read (recorded in open_questions)

- Order No. 78/2025, consolidated text and its seven amending orders of 2026 (Nos. 80, 81, 92, 95, 96, 97, 113): consolidated version behind the matsne.gov.ge paywall; amending orders not opened.
- Government Decree No. 49 of 21 February 2025 (digital economy and information society strategy 2025-2030) and the "Digital governance strategy 2025-2030": not located on matsne.gov.ge (one candidate document was an unrelated decree; portal search gave nothing usable). Known only through citations.
- State Audit Office, sao.ge: TLS chain error for curl and the fetch tool; with verification disabled the home page loads, but the report list is script-driven and the keyword search returned nothing. No audit report read.
- Parliament audit-group document on digital health (web-api.parliament.ge PDF): HTTP 403.
- EUR-Lex live page of the Association Agreement: empty response (HTTP 202) to curl, empty page to the fetch tool.
- Dispute Resolution Council decisions and the State Procurement Agency's direct-award agreements (SMP module): electronic procurement system not queried.
- Digital Governance Agency secondary acts (interoperability framework, information-system standards, state cloud rules), Law on Information Security: not found or not read; the Agency's website was not opened.
- Adjara decree, versions of 11 September 2017 and 31 July 2018; municipal rules (Tbilisi): not read.

## Notes for the reviewer

- Categories B and D are a judgement call: B for the mandatory market research and the gate on direct awards; D for the technological-neutrality principle and the standards and interoperability mandate of the Digital Governance Agency. C was not used because the registry duty is a notification after the fact, not an approval. E would be defensible if only software-specific rules count.
- Art. 8¹ of the 2005 Law carries the amendment note "Law No. 1056 of 12 November 2025"; whether that law inserted or only reworded the article was not traced.
- Entry-into-force dates of the Association Agreement and of the Digital Governance Agency law were left null in the data file because they were not checked in a text opened today.
- English translations on matsne.gov.ge lag behind the Georgian text (registry and Agency laws: initial versions only); claims on those two laws rest on the Georgian final versions.
- No company or product names are used.

## Verification

Task newjv-GE, 28 December 2026. Adversarial check of every instrument and new_source.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| GE-PPL-2005-ART8-1 (GE1) | yes (HTTP 200, 28/12) | confirmed, analysis corrected | Official English consolidated version marked final, header 'Invalid from 1 January 2030 – 9.2.2023, No 2549'; Art. 8¹(1)-(5) and Art. 9(6)(e) match the quotes; amendment note 'Law No 1056 of 12 November 2025'; Art. 25 'This Law shall enter into force from 1 January 2006'. Error fixed in analysis: state secrets are excluded from the whole Law by Art. 1(2), not by Art. 8¹(5); Art. 1(4) concerns procedures of international financial institutions. |
| GE-SPA-ORDER-78-2025 (GE2) | yes (HTTP 200, 28/12) | confirmed with one correction | Metadata match: adopted 30/12/2025, published 31/12/2025, in force 01/01/2026 (also Art. 2 of the order), registration code 040170050.57.069.016226; amending orders 80, 81, 92, 95, 96, 97, 113 (latest 26/11/2026) listed. Arts. 1(2), 1(3), 1(5), 1(6), 3(2), 4(1)-(2), 4(4), 4(5)(a), 9(1)-(3), 10(2) match. Corrected: the Georgian letter „ლ“ in Art. 4(5)(b.a) is subparagraph (k) of Art. 10¹(3) in the English lettering, not (l). Paywall on the consolidated text not re-tested. |
| GE-PPL-2005-ART10-1-12-1 (GE1) | yes (same page) | confirmed with corrections | Art. 10¹(3)(a), (c), Art. 12¹(6) quotes match. Corrected: the exclusive-right test also uses GEL 4,000,000 for works; prior agreement with the Agency covers grounds (a), (c), (d) and (b) below EU thresholds, through the electronic system, with a public application open to comments. |
| GE-PPL-2023 (GE3, GE4) | yes, both (HTTP 200, 28/12) | confirmed | Georgian final text: Art. 99(1) applies to procurements announced from 1 January 2030; Art. 100(1)-(3) as stated, both amended by Law No. 1687 of 10 June 2026 (earlier by Law No. 4397 of 5 September 2024); later amending laws of 23 and 25 June 2026 listed. English page is a non-final consolidated version (10/06/2026-23/06/2026), as declared. Arts. 33(1)(b.b), (b.c), (e), (2), (3), 46(1)-(3), 49(3), (5)(b), (6), (7), (8) match. Note: the English Art. 100(3) reads 'Article 16(1) to (12)', the Georgian says paragraphs 1 and 12; the data file follows the Georgian, correctly. |
| GE-USRI-2011 (GE5) | yes (HTTP 200, 28/12) | confirmed | Georgian consolidated text (versions 25/05/2011 and 12/06/2020): No. 4634-Iს of 5 May 2011, published 25/05/2011; Art. 13 'in force from 1 June 2011'; Art. 1 (technological neutrality), Art. 2(ვ) registry subject and 2(მ) definition, Art. 3(1)-(4), (7), Art. 4(1)-(3) (30 days after creation, first use by users, substantial changes), Art. 7(1) (30 days before closing), Art. 9(1)-(2) (recommendation to refrain; written warning, then letter to the head) all match. English translation of the initial version not re-opened. |
| GE-DGA-LAW-2020 (GE6) | yes (HTTP 200, 28/12) | confirmed with minor corrections | No. 6297-IIს of 12 June 2020, published 26/06/2020; amendment by Law No. 404 of 2 April 2025 listed. Art. 2 (LEPL under the Ministry of Justice) and Art. 6(1)(ა)-(ღ) match the functions cited (Georgian letters ვ, ზ, თ, ი, კ, ლ, პ, ფ, ღ = (f), (g), (h), (i), (j), (k), (o), (u), (w) of the English text); no purchase-approval power in Art. 6. Corrected: (u) covers private-law entities too; entry-into-force rule of Art. 15 added (15th day after publication), date left null. |
| GE-EU-AA-2014 (GE7) | live EUR-Lex: no (HTTP 202, empty body, 28/12); Internet Archive capture 20241219232243 of the official EUR-Lex HTML: yes | confirmed (through the archived official page) | OJ L 261, 30.8.2014; Chapter 8 runs Arts. 141-149; Art. 141(2) bases approximation on Directive 2004/18/EC; Art. 146(1)-(2) quoted correctly, including 'due account ... of any modifications of the Union acquis'; Annex XVI-B phases 2 and 4 (five and seven years, indicative schedule) and Annex XVI-C (phase 2) containing 'Article 23 Technical specifications' confirmed. Entry into force of the Agreement still not verified; in_force_from stays null. |
| GE-AJ-IT-SERVICE-2017 (GE8) | yes (HTTP 200, 28/12) | confirmed | Decree No. 12 of 17/05/2017 of the Government of Adjara; statute Art. 2(2)(ე), (ზ), (კ), (ნ) = (e), (g), (k), (n) match (information systems and equipment standards; testing and introducing new software; specialised software; advice and tender technical characteristics for computer equipment purchases). Consolidated versions 24/05/2017, 11/09/2017, 31/07/2018 listed. Entry-into-force clause noted in the provision. |

### Corrected claims

1. Scope (analysis): the draft said procurement involving state secrets is outside the market research duty under Art. 8¹(5). In fact state-secret procurement is outside the whole 2005 Law (Art. 1(2)); Art. 8¹(5) excludes only the cases of Art. 1(4), which are procurements under the procedures of listed international financial institutions. Fixed.
2. Order No. 78/2025, Art. 4(5)(b.a): the Georgian letter „ლ“ was rendered as "(l)"; in the English lettering of Art. 10¹(3) of the 2005 Law it is (k) (repatriation of remains). The list of grounds is now spelled out. Fixed.
3. 2005 Law, Art. 10¹(3)(a): the exclusive-right test also has a GEL 4,000,000 threshold for works. Added.
4. 2005 Law, Art. 10¹(3³) / Art. 7(2)(b¹): prior agreement with the Agency covers grounds (a), (c), (d) and, below EU thresholds, (b); it runs through the electronic system and the application is public and open to comments. Made precise.
5. Digital Governance Agency law, Art. 6(1)(u): ICT support covers private-law entities as well as public institutions; the entry-into-force rule of Art. 15 is now recorded. Fixed.
6. Oversight (analysis): "decisions can be challenged in court" replaced by what Art. 23(1) of the 2005 Law actually says (disputes may be reviewed by the Dispute Resolution Council and a court); challenge of Agency refusals not analysed.

### Unchanged and still open

- Categories B and D checked against `i18n/en.json` (B: general procurement analysis/competition; D: open-source, standards or interoperability). Both hold. C ("ICT governance / approval") would also be arguable for the registry and Agency standard-setting role, even without a purchase approval. That call is left to the reviewer.
- Confidence stays medium. Every instrument was opened and the quoted provisions match. The gaps already in open_questions remain: the consolidated Order 78 and its amending orders, the 2025-2030 strategies, audit and case law, and the Agency's secondary acts.
- The paywall claims (consolidated texts on matsne.gov.ge) and the "web searches found nothing" statements were not re-tested, because this pass did no new research.
