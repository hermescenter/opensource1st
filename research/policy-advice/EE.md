# Estonia — policy advice

Basis: `countries/EE.json` (agent-draft, confidence **low**, last verified 2026-12-05; categories C, D). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by an Estonian lawyer. **Low confidence: the Public Procurement Act, the Public Information Act and the State Property Act provisions were not read (Riigi Teataja served only a JavaScript shell).**

## Current position

1. Databases and information systems are coordinated with and registered by RIA in RIHA before establishment and commissioning ([RIA procedure](https://www.ria.ee/sites/default/files/documents/2022-11/RIHAs-kooskolastamise-ja-registreerimise-kord.pdf)).
2. The State Property Act (from 1 June 2021) lets the responsible authority publish state-owned software, with security exceptions (secondary) ([act](https://www.riigiteataja.ee/akt/122052021002)).
3. Koodivaramu hosts public-sector code (practice).
4. No rule requiring comparison of market, reuse and open-source options identified.
5. Riigikontroll (2019) audited software projects; closed code listed among risks ([report](https://www.riigikontroll.ee/sites/default/files/documents/2026-04/KA_80001_Avaliku%20sektori%20tarkvaraarendusprojektide%20juhtimine_2018.pdf)).

## Refinement proposals (conditional)

### P1. A reuse search in RIHA and Koodivaramu before new development (strongest proposal)
- **Block:** BB-02, BB-09. **Model in force:** Spain art. 157(3) ([Ley 40/2015](https://www.boe.es/eli/es/l/2015/10/01/40)); Hungary 314/2018 §14.
- **Effort:** implementing regulation (RIHA Regulation No. 58/2008 amendment).
- **Directive 2014/24/EU:** upstream.

### P2. Open-source alternatives at coordination stage
- **Block:** BB-01, BB-03. **Model in force:** Latvia MK 581 Annex 2 ([text](https://www.vestnesis.lv/op/2026/189.20)).
- **Effort:** implementing regulation.

### P3. Source-code delivery terms
- **Block:** BB-07. **Model in force:** Slovakia §15(2)(g); Greece art. 88(2).
- **Effort:** statute amendment.

## What Estonia can teach others

- A register-and-coordinate model (RIHA) covering state, local and private bodies with public functions, which is a ready search base for reuse.

## Caveats

- Low confidence; RIHA Regulation §5 principles may already include reuse; all proposals are conditional on reading the primary texts.
