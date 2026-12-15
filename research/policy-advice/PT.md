# Portugal — policy advice

Basis: `countries/PT.json` (agent-draft, confidence **medium**, last verified 2026-12-05, categories A, C). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a Portuguese lawyer.

## Current position

1. DL 107/2012 (amended by DL 33/2026, in force 1 May 2026): State ICT procurements at or above the CCP direct-award threshold are notified to ARTE, which may issue a binding *parecer prévio* ([DL 33/2026](https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf)).
2. Contracts concluded without notification or positive opinion are null (original art. 8) ([DL 107/2012](https://files.diariodarepublica.pt/gratuitos/1s/2012/05/09700.pdf)); opinions and methodologies are published (art. 9).
3. For software licences the assessment includes a free/open-source and total-cost evaluation (arts. 4-A, 4-B), which may be dispensed with if the purchase is competed on total cost of use; the consolidated text was not read.
4. DL 177/2026 adds a regulated pre-procurement test period (CCP art. 35-C) and optional market consultation (art. 35-A) ([DL 177/2026](https://files.diariodarepublica.pt/gratuitos/1s/2026/09/17200.pdf)).
5. Central-State regime only; regions and local authorities not identified as covered.

## Refinement proposals

### P1. A public-sector reuse search before the open-source evaluation
- **Block:** BB-02, BB-09. **Model in force:** Spain, Ley 40/2015 art. 157(3) and RD 203/2021 art. 64(5) ([Ley 40/2015](https://www.boe.es/eli/es/l/2015/10/01/40)); Hungary 314/2018 §§14, 16 ([text](https://njt.jog.gov.hu/jogszabaly/2018-314-20-22)).
- **Proposal:** the ARTE file records a search of public-sector solutions (and the reasons for not reusing them) before the OSS/total-cost evaluation.
- **Effort:** decree-law amendment (statute level) or ARTE methodology (guideline; art. 9 already provides for published methodologies).
- **Directive 2014/24/EU:** reuse between administrations can fall under art. 12(4) if its conditions are met.
- **Interoperable Europe Act:** art. 4(1) sharing on request supports such reuse for interoperability solutions.

### P2. Close the total-cost bypass with exit and migration costs (strongest proposal)
- **Block:** BB-10. **Model in force:** Italy, CAD art. 68(1-bis) and AgID guidelines (TCO incl. migration cost) ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Slovakia §15(2)(g) (supplier-change cooperation).
- **Proposal:** when art. 4-B lets the OSS evaluation be replaced by competition on total cost of use, the total cost must include exit, data migration and lock-in costs, on a published ARTE method.
- **Effort:** guideline (ARTE methodology) or decree-law amendment.
- **Directive:** consistent with art. 68 life-cycle costing (costs must be objectively verifiable).

### P3. Extend the evaluation to regions and local authorities
- **Block:** BB-01, BB-02. **Model in force:** Spain art. 157 (all administrations); Slovakia §15 (municipalities and regions are bound).
- **Proposal:** at least the OSS/total-cost evaluation (without the ARTE gate) applies to autonomous regions and local authorities.
- **Effort:** statute amendment; regional autonomy rules (Azores, Madeira) not examined.
- **Directive:** neutral.

### P4. Mandatory source-code and licence terms
- **Block:** BB-07. **Model in force:** Slovakia §15(2)(g) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Bulgaria ZEU art. 58a; Greece L 4727/2020 art. 88(2).
- **Proposal:** for development contracts in the DL 107/2012 scope, default rights to source code, documentation and redistribution, and supplier-change cooperation; ARTE conditions can already demand this case by case.
- **Effort:** decree-law amendment.
- **Directive:** art. 42(1).

### P5. Link the art. 35-C test to the ARTE file
- **Block:** BB-06, BB-12. **Model in force:** Portugal's own art. 35-C and art. 9.
- **Proposal:** test results (including open-source candidates) feed the evaluation submitted to ARTE.
- **Effort:** guideline.

## What Portugal can teach others

- The strongest enforcement in the sample: a binding prior opinion with nullity of contracts.
- The only gate in which the OSS/total-cost evaluation of software licences is a written criterion.
- Publication of opinions and methodologies.
- A regulated, published, consideration-free test period for IT systems (art. 35-C).

## Caveats

- Medium confidence; arts. 4-A and 4-B read only through the DL 33/2026 amending text; ARTE opinions not inspected; transitional threshold rules unverified.
- Interaction between art. 35-C and DL 107/2012 unknown.
