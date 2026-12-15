# France — policy advice

Basis: `countries/FR.json` (agent-draft, confidence **medium**, last verified 2026-12-05, categories C, D). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a French lawyer.

## Current position

1. Loi 2016-1321 art. 16: administrations *veillent à préserver la maîtrise, la pérennité et l'indépendance* of their systems and *encouragent* free software and open formats; no comparison mechanism ([art. 16](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033205068)).
2. Décret 2019-1088 art. 3: State digital projects above cost criteria need a DINUM *avis conforme*; the review covers reuse of existing services and pooling (wording to re-read) ([décret](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000039281619/)).
3. Décret 2026-193 added art. 3 bis: contracts for *suites collaboratives* and *logiciels à la demande* on private cloud also need an *avis conforme* ([décret 2026-193](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053700822)).
4. The thresholds sit in an *arrêté du Premier ministre* that was not located; silence of DINUM for 30 days lets the project proceed; the gate covers the State, not local authorities.
5. The Code de la commande publique, SILL and the cloud circulars were not read from primary text.

## Refinement proposals

### P1. Put a documented reuse and open-source assessment into the DINUM file (strongest proposal)
- **Block:** BB-01, BB-03, BB-04. **Model in force:** Portugal, DL 107/2012 arts. 4-A, 4-B: the prior opinion on software licences includes a free/open-source and total-cost evaluation ([DL 33/2026](https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf)); Latvia, MK 581 pts 37–39: alternatives incl. COTS/open source and reuse, refusal of a shared resource only for materially higher utility or lower lifecycle cost ([text](https://www.vestnesis.lv/op/2026/189.20)).
- **Proposal:** require the project file under arts. 3 and 3 bis to contain a comparison of existing State services, open-source solutions and market offers, with lifecycle cost and reasons for the choice; the *avis conforme* checks it.
- **Effort:** implementing regulation (amendment of Décret 2019-1088 and of the file content set by arrêté).
- **Directive 2014/24/EU:** the gate is upstream of the procedure; the specification that follows must remain neutral (art. 42(4)); OSS requirements expressed as licence/source-access functions, not products.
- **Interoperable Europe Act:** art. 4(6) already requires priority for equivalent non-restrictively-licensed interoperability solutions; the DINUM file is a natural place to document it.

### P2. Publish the *avis* and the reasons
- **Block:** BB-12. **Model in force:** Portugal, DL 107/2012 art. 9 (opinions and methodologies published); Slovakia §15(2)(f) (justification published).
- **Proposal:** publish *avis conformes* and the assessment summary, with security redactions (ANSSI already takes part).
- **Effort:** implementing regulation.
- **Directive:** neutral.

### P3. A reuse search step for all administrations, including local authorities
- **Block:** BB-02, BB-09. **Model in force:** Spain, Ley 40/2015 art. 157(3) and RD 203/2021 art. 64(5): every administration, including autonomous communities and local entities, consults the reuse directory and records the result ([Ley 40/2015](https://www.boe.es/eli/es/l/2015/10/01/40)).
- **Proposal:** turn the art. 16 "encourage" into a duty to search existing public and open-source solutions and record the result before acquiring software, for the bodies of art. L. 300-2 CRPA.
- **Effort:** statute amendment (art. 16 is statute); guideline as an interim step.
- **Directive:** internal pre-tender step; compatible.

### P4. Licence and source-code terms for software developed for the State
- **Block:** BB-07. **Model in force:** Slovakia §15(2)(g); Bulgaria ZEU art. 58a(1)(b)–(c) ([text](https://www.lex.bg/laws/ldoc/2135555445)); Greece L 4727/2020 art. 88(2).
- **Proposal:** default terms securing source code, documentation, modification and redistribution rights, and supplier-change cooperation, for development contracts.
- **Effort:** guideline (model clauses) or statute amendment for mandatory effect.
- **Directive:** art. 42(1) allows requiring IP transfer.

### P5 (conditional). Market consultation above a threshold
- **Block:** BB-05. **Model in force:** Finland 1397/2016 §65(3) (above EUR 10m, market survey or alternatives assessment) ([Act 519/2026](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519)); Croatia ZJN art. 198.
- **Proposal:** only if the Code de la commande publique keeps *sourcing* optional (not read): require a documented survey including open-source and reusable options for large software purchases.
- **Effort:** statute amendment (Code de la commande publique).
- **Directive:** art. 40 allows it; art. 41 safeguards apply.

## What France can teach others

- A product-category gate: art. 3 bis targets collaboration suites and SaaS on private cloud at procurement stage, with short deadlines via central purchasing bodies; no other file has a gate aimed at specific software categories.
- A joint review (DINUM with ANSSI and the budget directorate) that combines security, cost and reuse in one *avis conforme*.

## Caveats

- Medium confidence; the threshold arrêté, the Code de la commande publique, the cloud circulars and SILL status were not read.
- Sanction for ignoring an *avis conforme* not identified.
- Proposals P3 and P5 depend on unread procurement-code provisions.
