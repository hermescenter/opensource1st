# European Union — policy advice

Basis: `countries/EU.json` (agent-draft, confidence **medium**, last verified 2026-12-05; categories B, C, D), the 27 national files and [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Directive 2014/24/EU articles consulted 2026-12-15 (see the compatibility screen in BUILDING-BLOCKS.md). Advice drafted 2026-12-15. Not legal advice; not reviewed by an EU lawyer.

This file has two parts: (A) the EU institutions as software buyers; (B) EU-level lines of improvement for Member States, in particular for the 2026 review of the public procurement rules. The reform itself is analysed separately in `analyses/eu-procurement-reform-2026/` (in preparation); this file does not describe its content.

## Current position

1. EU institutions buy under the Financial Regulation 2024/2509: widest competition, neutral specifications (Annex I point 17), optional preliminary market consultation (art. 169(1)); no software-specific assessment or open-source rule ([Reg. 2024/2509](https://eur-lex.europa.eu/eli/reg/2024/2509/oj)).
2. The only binding open-source priority is the Interoperable Europe Act art. 4(6): priority to equivalent interoperability solutions without restrictive licensing, limited to trans-European digital public services ([Reg. 2024/903](https://eur-lex.europa.eu/eli/reg/2024/903/oj)).
3. Commission reuse-first and open-source orientation is policy: Digital Strategy C(2022) 4388 (reuse, then market, custom development last) ([C(2022) 4388](https://commission.europa.eu/system/files/2022-06/c_2022_4388_1_de_act.pdf)); Decision C(2021) 8759 lets services release code under EUPL ([Decision](https://www.boe.es/doue/2021/495/Y00001-00005.pdf)).
4. COM(2026) 503 (3 June 2026) says an "open source first principle in the purchase and procurement of software by public administration could revert" lock-in and announces guidelines building on the upcoming review of procurement rules; it creates no obligation ([COM(2026) 503](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52026DC0503)).
5. Directive 2014/24/EU leaves pre-market evaluation to Member States: art. 40 consultation is optional; art. 42 requires neutral specifications and allows IP-transfer requirements. The comparison shows 27 different answers, from none identified (BE, CY, LU, SE) to a statutory comparative duty (IT).

## Part A — EU institutions as buyers

### A1. A binding internal rule for a documented reuse and open-source assessment
- **Block:** BB-01, BB-02, BB-03. **Model in force:** Italy CAD art. 68 ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Spain RD 203/2021 art. 64(5) ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)); Latvia MK 581 ([text](https://www.vestnesis.lv/op/2026/189.20)).
- **Proposal:** turn the Digital Strategy's reuse-first sequence into a Commission decision (and inter-institutional equivalents) requiring each IT investment file to document the reuse search, the open-source option and lifecycle cost, with reasons; COM(2026) 503 already announces "structured assessment criteria" in governance checks.
- **Effort:** guideline / internal decision (Commission decision; no change to the Financial Regulation needed).
- **Financial Regulation:** upstream of the procedure; neutral specifications under Annex I point 17 still apply.

### A2. Publish the IT-governance decisions and assessments
- **Block:** BB-12. **Model in force:** Portugal DL 107/2012 art. 9 ([DL 33/2026](https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf)); Slovakia §15(2)(f).
- **Proposal:** publish the names, legal basis and decisions of the Commission IT governance bodies (not public in the sources read) and summaries of assessments.
- **Effort:** guideline.

### A3. Default source-code terms in development contracts
- **Block:** BB-07. **Model in force:** Slovakia §15(2)(g) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Bulgaria ZEU art. 58a.
- **Proposal:** standard clauses securing source code and EUPL release rights, so that Decision C(2021) 8759 is not limited by contract terms.
- **Effort:** guideline (model contracts).

## Part B — EU-level lines of improvement for Member States

These lines follow from the comparison. Each is tied to mechanisms already in force; none is presented as the only option.

### B1. A documented pre-procurement options appraisal for software
- **Evidence:** a recorded assessment of solution types already exists in IT (art. 68), LV (MK 581), SK (§15(2)(f)), PL (Pzp art. 83, generic), FI (§65(3), generic, above EUR 10m) and partly PT (arts. 4-A, 4-B), with weaker economic or business-case variants in CZ and DK; 18 of the 27 national files identify nothing comparable (BB-01).
- **Line:** the procurement rules could require, for software above a threshold, a short appraisal recorded in the procurement file covering: reuse of public-sector solutions, open-source solutions, market products and development, on lifecycle cost and exit cost, with reasons for the choice. Spain's file-based model (RD 203/2021 art. 64(5)) shows it can be light.
- **Directive fit:** an internal preparatory step, like the Polish art. 83 analysis; it does not prescribe the result and leaves art. 42 neutrality intact.

### B2. Mandatory market consultation above a threshold, with a published report
- **Evidence:** FI §65(3), HR art. 198, HU 63/2022, LT art. 27 (failed-competition trigger), LV §§18, 41(12) (incentive); ES LCSP art. 115 for report content (BB-05, BB-12).
- **Line:** convert art. 40 from option to duty for large contracts or after failed competition; require that open-source and public reusable solutions be within scope for software; publish a reasoned report (ES art. 115 is the drafting model).
- **Directive fit:** amendment of art. 40; art. 41 safeguards unchanged.

### B3. Legal certainty for licence-based requirements under art. 42
- **Evidence:** DE Bundestag research service WD 7 – 010/26 (OSS restriction admissible only on documented objective grounds, normally with *oder gleichwertig*); SE Upphandlingsmyndigheten (anti-OSS requirements must be proportionate); DE §16a and BG art. 58a operate on licence characteristics (BB-03).
- **Line:** clarify in the Directive or recitals that functional requirements on licence rights (use, study, modify, redistribute), source-code access and open standards are performance requirements, not references to a make or source, when linked to the subject matter.
- **Directive fit:** amendment or interpretive recital to art. 42.

### B4. Reuse between administrations and acquisition of free open source
- **Evidence:** ES art. 157 (sharing between administrations, cost-sharing agreements), HU 314/2018, SE Upphandlingsmyndigheten (free OSS without counter-performance generally outside LOU); Directive art. 12(4) cooperation conditions (BB-02, BB-09).
- **Line:** state expressly that obtaining open-source software free of charge is not a public contract, and that reuse agreements between authorities can use art. 12(4), so that reuse-first rules do not collide with procurement duties.
- **Directive fit:** recital or art. 12 clarification.

### B5. Default IP and source-code terms for custom-developed software
- **Evidence:** SK §15(2)(g), BG art. 58a, GR art. 88(2), IT art. 69(2), ES ENI art. 16, LV MK 581 Annex 1 (BB-07, BB-08).
- **Line:** art. 42(1) already lets buyers require IP transfer; a default (rights and source code to the buyer, open licence such as EUPL, supplier-change cooperation) with a reasoned opt-out would align six national models.
- **Directive fit:** builds on art. 42(1).

### B6. Regulated pre-procurement testing
- **Evidence:** PT CCP art. 35-C only (BB-06).
- **Line:** a common framework for published, free, time-limited tests of IT systems with reversibility and no data reuse by providers, giving open-source and market products a common test stage.
- **Directive fit:** must sit within arts. 40–41 safeguards.

### B7. Lifecycle and exit costs in the appraisal and the award
- **Evidence:** IT art. 68(1-bis) (TCO incl. migration), LV pts 37, 39, PT art. 4-B; Directive arts. 67(2), 68 (BB-10).
- **Line:** a common life-cycle costing method for software that includes exit, migration and data-portability costs.
- **Directive fit:** art. 68 methodology.

### B8. Extend the Interoperable Europe Act formula
- **Evidence:** IEA art. 4(6) priority with equivalence conditions; art. 3 published assessments; art. 8(4) EUPL on portals.
- **Line:** the art. 4(6) formula (priority to non-restrictively-licensed solutions if equivalent in functionality, total cost, user-centricity, cybersecurity or other objective criteria) is the only EU-wide open-source priority in force and already reconciles priority with equivalence; it could serve as the drafting model if the procurement review introduces an open-source principle for software generally.
- **Fit:** consistent with the existing EU acquis.

## What the EU level can teach Member States

- The equivalence-conditioned priority of IEA art. 4(6).
- Published interoperability assessments (IEA art. 3).
- The Commission's reuse → market → build sequence (C(2022) 4388), if made binding.

## Reform proposal cross-check

> **Placeholder.** To be completed once `analyses/eu-procurement-reform-2026/` exists. For each line B1–B8, record: whether the reform proposal addresses it (article), how, and whether the national mechanisms cited above would be preserved, displaced or generalised. Do not fill this section from secondary reporting.

| Line | Addressed in the reform proposal? | Article | Effect on national mechanisms | Checked on |
|---|---|---|---|---|
| B1 options appraisal | — | — | — | — |
| B2 mandatory consultation | — | — | — | — |
| B3 art. 42 licence requirements | — | — | — | — |
| B4 reuse / free OSS | — | — | — | — |
| B5 IP defaults | — | — | — | — |
| B6 testing | — | — | — | — |
| B7 lifecycle and exit | — | — | — | — |
| B8 IEA formula | — | — | — | — |

## Caveats

- Medium confidence; EUR-Lex was not readable from this environment (EU.json read the OJ via a BOE reproduction; Directive 2014/24/EU here via legislation.gov.uk); re-verify article numbers on EUR-Lex.
- CADA proposal and the procurement review were not read; Parliament, Council and agencies' rules unknown.
- The country counts in B1 depend on files of mixed confidence (10 of 28 are low).
