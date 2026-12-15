# Germany — policy advice

Basis: `countries/DE.json` (agent-draft, confidence **medium**, last verified 2026-12-05, categories A, D). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a German lawyer.

## Current position

1. EGovG §16a: *Behörden des Bundes sollen* use open standards and procure OSS *vorrangig* for new software; a federal, qualified priority ([§16a](https://www.gesetze-im-internet.de/egovg/__16a.html)).
2. No procedure, report, approval body or sanction is attached to §16a; no decision or audit applying it was found.
3. Procurement law demands product-neutral specifications (§121 GWB, §31 VgV); *Markterkundung* is optional (§28 VgV).
4. The Bundestag research service (WD 7 – 3000 – 010/26) concludes that a blanket OSS restriction is admissible only on documented objective grounds, normally with *oder gleichwertig* ([PDF](https://www.bundestag.de/resource/blob/1165534/WD-7-010-26.pdf)).
5. EVB-IT (2025) makes OSS the default for new development contracts (soft-law); Länder vary (Schleswig-Holstein policy; Thuringia unverified).

## Refinement proposals

### P1. Give §16a a documented *Vorrangprüfung* (strongest proposal)
- **Block:** BB-01, BB-03, BB-12. **Model in force:** Italy, CAD art. 68(1-ter): proprietary licence only after a reasoned finding that no adequate OSS or public solution exists ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Spain, RD 203/2021 art. 64(5): result recorded in the procurement file ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)).
- **Proposal:** for each new software acquisition, federal authorities record in the *Vergabeakte* which OSS options were assessed, on which criteria (function, lifecycle cost, security, interoperability) and why a departure from the priority is justified. This turns *soll* into a checkable reasoning duty and gives the objective grounds that the Bundestag paper says an OSS restriction needs.
- **Effort:** guideline (*Verwaltungsvorschrift* or federal procurement circular); statute amendment if a sanction or publication duty is wanted.
- **Directive 2014/24/EU:** documentation supports, rather than conflicts with, art. 42(4): the assessment is the justification; the specification uses functional licence requirements with *oder gleichwertig* where needed.
- **Interoperable Europe Act:** for interoperability solutions, art. 4(6) already demands priority to equivalent open solutions; the same record serves both.

### P2. Reuse search before buying or building
- **Block:** BB-02, BB-09. **Model in force:** Spain, Ley 40/2015 art. 157(3) (consult the reuse directory; use a reusable solution unless non-reuse is justified on efficiency) ([Ley 40/2015](https://www.boe.es/eli/es/l/2015/10/01/40)); Hungary 314/2018 §§14, 16.
- **Proposal:** a duty to search public-sector repositories (EVB-IT already names OpenCoDE as a publication option) before procuring new software or development, with the result in the file.
- **Effort:** guideline first; statute amendment (EGovG) for all federal bodies.
- **Directive:** reuse agreements between administrations can fall outside the Directive under art. 12(4) if its conditions are met; otherwise neutral.

### P3. Make the EVB-IT open-source options the default terms
- **Block:** BB-07. **Model in force:** Slovakia, Act 95/2019 §15(2)(g) (mandatory source-code, licensing and supplier-change terms, fines) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Bulgaria ZEU art. 58a.
- **Proposal:** for federal development contracts, require the EVB-IT OSS variant (source code, publication, SBOM) unless a documented reason applies.
- **Effort:** guideline (federal instruction on contract templates).
- **Directive:** art. 42(1) allows requiring IP transfer.

### P4. Tie the priority to an existing review point
- **Block:** BB-04. **Model in force:** Portugal, DL 107/2012 arts. 4-A/4-B and 6 (OSS/TCO evaluation inside a binding opinion) ([DL 33/2026](https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf)); Latvia MK 581 pt 49.
- **Proposal:** where federal IT projects already pass a budget or architecture review (not analysed in DE.json), add the §16a record to the review file above a threshold.
- **Effort:** implementing regulation or guideline, depending on the review instrument.
- **Directive:** upstream of the procedure.

### P5. Market survey above a threshold
- **Block:** BB-05. **Model in force:** Finland §65(3) (above EUR 10m) ([Act 519/2026](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519)); Hungary 63/2022.
- **Proposal:** make §28 VgV *Markterkundung* mandatory for large software purchases, with OSS and public reusable solutions in scope.
- **Effort:** implementing regulation (VgV amendment).
- **Directive:** art. 40 permits; art. 41 safeguards.

## What Germany can teach others

- A statutory OSS priority worded on licence characteristics (source not public, restrictive licence) rather than on products: a model for AT, FR, NL.
- Model contracts (EVB-IT 2025) that turn an OSS priority into everyday contract practice.
- A careful public analysis (WD 7 – 010/26) of how an OSS preference fits §31(6) VgV, useful in every Member State.

## Caveats

- Medium confidence; entry-into-force date of §16a from a secondary source; IT-Planungsrat decisions (EVB-IT, Deutschland-Stack) read as proposals; Länder law not verified.
- The *soll* reading is general doctrine, not verified for §16a.
- P4 depends on federal review structures not covered by DE.json.
