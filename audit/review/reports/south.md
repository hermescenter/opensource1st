# SOUTH review (IT, ES, PT, MT, CY, GR) — verification of 2026-12-22

Outputs: cases.jsonl (19), sources.jsonl (72), gaps.jsonl (18); every case_id and source_key from input.json appears exactly once.

- Cases: 6 confirmed, 6 partially_confirmed, 7 not_accessible (4 Malta: Cloudflare; 2 Italian rulings known only from the press: Corte dei conti case-law database needs credentials, not used; Cyprus e-Justice letter not published), 0 contradicted.
- Sources: 50 ok, 11 blocked, 5 redirect, 2 captcha, 2 timeout, 1 not_found, 1 JS-only. P1 22/36 ok, P2 25/31, P3 3/5.
- Gaps: 6 closed, 6 narrowed, 6 still open; candidates Cyprus ΤΥΠ/01/2020, Navarra Cámara de Comptos 2016/21, lead on Portuguese Acórdão 04/2015 (SAP visa refusal).

Key findings: TCu 664 RHODAS (body was the Ministerio de Administraciones Públicas; Linux abandonment informal and unjustified; Windows XP/Office 2003 decided without cost comparison, minimum EUR 5m licences; savings only conditional); TCu 1502 (2022, councils skipped the CTT reuse check, art. 157 Ley 40/2015; provincial platforms about half the cost, group totals not TCO); Cyprus ΕΕ-ΕΥ 07/2026 Digital Citizen (no cost estimate, no hosting options assessment, dependence; no OSS comparison); TCu 694 (27 Oct 2005; ~EUR 70m licences 2002–2003; qualitative OSS pros/cons).

Corrections: Italy 2019 Referto issued by the Sezioni riunite in sede di controllo; Portugal 8/2024 Oracle/SAP only listed in Annex 5; Portugal 25/2015 is a follow-up, free-software platform an adoption fact; Greece: IT-audit powers arts 107–110 Organic Law, citizen complaint art. 78. A Portuguese source is a personal profile of a judge: flagged not relevant (kept in the import, not displayed as evidence).

Method: read-only, ≥5.5 s per host, residential route only as one retry, certificate checks disabled only for elsyn.gr and camaradecuentasclm.es (broken chains), no logins, CAPTCHAs or forms, no personal names.
