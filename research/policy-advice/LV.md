# Latvia — policy advice

Basis: `countries/LV.json` (agent-draft, confidence **medium**, last verified 2026-12-05; categories A, B, C, D). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a Latvian lawyer.

## Current position

1. Cabinet Regulation No. 581 (2026): ICT activities above EUR 140,000 need a utility and investment case with alternatives (do nothing, COTS / open source, extension, new development) over ≥7 years ([MK 581](https://www.vestnesis.lv/op/2026/189.20)).
2. Pts 38–39: assess shared state/EU resources and reusable public software first; refusing a comparable shared resource needs materially higher utility or lower lifecycle cost.
3. Pt 49: level 2–3 procurement may not start before VARAM approval; Annex 1 pt 2: custom software published in a code repository.
4. PIL §18, §41(12): voluntary consultation, but a qualifying one avoids suspension of single-tender procedures ([PIL](https://likumi.lv/ta/en/en/id/287760)).
5. The repealed Regulation 367/2023 reportedly set open source as first choice (secondary); MK 581 contains no equivalent wording found.

## Refinement proposals

### P1. Restore an explicit open-source justification step (strongest proposal)
- **Block:** BB-03. **Model in force:** Italy CAD art. 68(1-ter) ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Germany EGovG §16a ([§16a](https://www.gesetze-im-internet.de/egovg/__16a.html)).
- **Proposal:** where the chosen alternative is a proprietary licence, the case states why the open-source alternative was not adequate (as Regulation 367/2023 reportedly did).
- **Effort:** implementing regulation (amend MK 581) or VARAM guidelines in VIRSIS.
- **Directive 2014/24/EU:** upstream; neutral specification after.
- **Interoperable Europe Act:** aligns with art. 4(6).

### P2. Publish VARAM opinions and investment cases
- **Block:** BB-12. **Model in force:** Slovakia §15(2)(f) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Portugal art. 9.
- **Effort:** implementing regulation.

### P3. Contract terms for exit
- **Block:** BB-07, BB-10. **Model in force:** Slovakia §15(2)(g).
- **Proposal:** complement code publication with supplier-change and data terms.
- **Effort:** implementing regulation.

## What Latvia can teach others

- The most complete recent regulation: reuse first, alternatives incl. open source, lifecycle-cost test for refusing shared resources, approval before procurement, code publication, all in one Cabinet regulation that also covers municipalities as derived public persons.
- The PIL incentive design: a qualifying consultation protects against suspension of single-tender procedures.

## Caveats

- Medium confidence; MK 581 is very recent (published 1 Oct 2026), entry-into-force date and VARAM guidelines unverified; PIL only partly read.
