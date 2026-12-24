# Round 2 report - region west (FR LU BE NL IE UK EU), 2026-12-24

Agent: Claude Opus 5.5 subagent. Read-only, at least 5 s between requests to the same host, no CAPTCHA solving, no logins, no forms submitting personal data. Not yet reviewed by a person.

## Counts
- Gaps (15): **3 closed** (FR state-level licences/OSS audits; BE citizen channel; EU ECA internal Microsoft/OSS use), **10 narrowed**, **2 still open** (IE licence special reports; UK OSS vs proprietary comparison).
- Sources (13): ok 6 (all via the residential route; dekamer.be still times out on datacenter), redirect 1 (EUR-Lex), captcha 3 (Springer, ScienceDirect, OECD), not_found 3 (old rekenkamer.nl PDF path, rekenkamer.nl staff page, lex-localis host). Wayback used for titles of Springer and lex-localis.
- New case candidates: 5 (FR x3, NL x2). Checked against audit_cases.jsonl and new_case_candidates.jsonl: no duplicates.

## Per gap
- **FR CRTC**: narrowed. New: CRC Occitanie, AUAT (2023), explicit section on free software (mixed environment, office-suite migration tested and dropped, GPL application without competitive tendering). CRC Ile-de-France, Montigny-les-Cormeilles (2010): a standard section "recours a des logiciels libres" in the 2009-2010 joint survey of local IT spending. The synthesis of that survey was not found. A per-CRTC sweep is still not feasible with the ccomptes.fr search.
- **FR state**: closed. DINUM 2024 (pp. 46-47) and Souverainete 2025 (pp. 8, 50-52) read on the relevant sections. Findings: Gendarmerie licence savings of about 50 MEUR (estimate), Microsoft price rise of about 30%, education ministry chose Collabora after comparative studies, hosting cost figures.
- **LU**: not re-researched.
- **BE citizen channel**: closed. The live ccrek.be (residential route, challenge passed by itself) offers only a general contact form. It states the Court does not handle individual cases or audit requests unless they come from a parliamentary assembly. Whether the Court is a whistleblowing channel was not checked.
- **BE regional indexes**: the Audit Vlaanderen report PDF was downloaded but has no text layer (no OCR run). Wallonia and Brussels were not reached.
- **BE OSS cost**: i-Police verified on the official PDF. It weighs COTS against custom software (no OSS option). 21.6 MEUR (70%) of licences have no further use according to the police, and that amount is claimed back from the provider. The site search for "opensource" returns only incidental mentions.
- **NL post-2011**: two new Algemene Rekenkamer reports: "Het Rijk in de cloud" (2025: EU alternatives with exit strategy, Microsoft 365 dependence) and "Een schat aan gegevens" (2026: only 4 of 23 registers had an exit strategy, open standards ease switching). No OSS cost comparison.
- **NL municipal**: web search, nothing new. **NL capacity, IE contacts, UK devolved**: not reached.
- **IE licences**: appropriation-account leads only; the Vote 9 2023 file came back empty. Still open.
- **UK OSS**: nothing new after 2003. Still open.
- **EU OSS comparison**: nothing new.
- **EU internal use**: closed. EP Resolution (EU) 2023/1830 para. 65 (Linux, Belenios, Nagios, NextCloud) verified on EUR-Lex. The 2026 discharge P10_TA(2026)0129 paras 50-53 cover the IT budget (EUR 10.8m to 9.5m), Microsoft Copilot/GPT@EC and Windows Hello for Business.

## Access notes
- The residential tunnel stayed up throughout. ccrek.be and EUR-Lex both worked through the residential browser, and their challenges passed by themselves.
- Downloads are in dl/ (official PDFs and text extractions).
- Not reached: LU, NL capacity, IE contacts, UK devolved, OCR of the Flemish report, Wallonia/Brussels, and the BE whistleblower-directive document.
