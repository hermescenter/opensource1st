# Hungary — policy advice

Basis: `countries/HU.json` (agent-draft, confidence **medium**, last verified 2026-12-05; categories C, A). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a Hungarian lawyer.

## Current position

1. Government Decree 301/2018: state IT development and procurement only after ministerial approval through DKÜ, DMÜ and NHIT; contracts in breach are void (§5(6)–(7)) ([301/2018](https://njt.jog.gov.hu/jogszabaly/2018-301-20-22)).
2. Decree 314/2018 §§14, 16: before application development, check the *Állami Alkalmazás-katalógus* and file a reasoned declaration that no suitable state application exists or that an existing open- or closed-source one will be extended ([314/2018](https://njt.jog.gov.hu/jogszabaly/2018-314-20-22)).
3. The ÁAK is a closed register; off-the-shelf software (*dobozos szoftver*) is outside 314/2018.
4. Decree 63/2022: preliminary market consultation is mandatory before most procedures, with published drafts and reasoned responses ([63/2022](https://njt.jog.gov.hu/jogszabaly/2022-63-20-22)).
5. No requirement to justify proprietary over open-source software; municipalities' coverage unclear.

## Refinement proposals

### P1. Extend the catalogue check to off-the-shelf software and add an open-source step (strongest proposal)
- **Block:** BB-01, BB-03. **Model in force:** Italy CAD art. 68(1-ter) ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Portugal DL 107/2012 art. 4-A (OSS/TCO evaluation for licences).
- **Proposal:** before buying licences, the DKÜ submission records a comparison with open-source solutions and lifecycle cost.
- **Effort:** implementing regulation (government decree amendment).
- **Directive 2014/24/EU:** upstream; the DKÜ tender stays neutral.
- **Interoperable Europe Act:** art. 4(6) for interoperability solutions.

### P2. Open the ÁAK to public view
- **Block:** BB-09, BB-12. **Model in force:** Spain's CTT entries with licence conditions and reuse costs (RD 203/2021, ENI art. 17) ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)); Italy Developers Italia.
- **Proposal:** publish the non-sensitive part of the catalogue and of the 314/2018 declarations.
- **Effort:** implementing regulation.

### P3. Licence and source-code terms
- **Block:** BB-07. **Model in force:** Slovakia §15(2)(g) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)).
- **Effort:** implementing regulation.

### P4. Put open-source options in scope of the 63/2022 consultation
- **Block:** BB-05. **Model in force:** Finland §65(3) (market survey *or* alternatives assessment) ([Act 519/2026](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519)).
- **Effort:** guideline.

## What Hungary can teach others

- Gate plus catalogue in one chain: the 314/2018 supportive decision is a precondition for the DKÜ submission (301/2018 §5(12)).
- Mandatory market consultation with published drafts and reasoned responses (63/2022), stronger than the Directive's option.
- Void contracts as consequence.

## Caveats

- Medium confidence; criteria for approval and sub-HUF 15m treatment not traced; 63/2022 version from 2024; 314/2018 scope not traced.
