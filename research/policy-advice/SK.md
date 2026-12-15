# Slovakia — policy advice

Basis: `countries/SK.json` (agent-draft, confidence **medium**, last verified 2026-12-05; file categories A, B, C, `data.json` B, C). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a Slovak lawyer.

## Current position

1. Act 95/2019 §15(2)(f): for *veľké projekty* (above EUR 1m, Decree 401/2023) the *správca* justifies the solution against alternatives and the procurement approach on *hodnota za peniaze*, and publishes it ([Act 95/2019](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)).
2. §15(2)(i): large projects start only after assessment and approval by the *orgán vedenia* (Ministry of Investments, MIRRI).
3. §15(2)(g): mandatory contract terms on source code, licensing to other public bodies, open-circle support suppliers, data and supplier change; §15(6)(b) reuse evaluation.
4. §29: fines up to EUR 250,000 (start without approval) and EUR 150,000 (justification and contract terms); municipalities and regions are bound.
5. No open-source priority as such; Act 343/2015 on procurement not read; no published justifications or NKÚ audits reviewed.

## Refinement proposals

### P1. Name open-source and public reuse explicitly among the alternatives (strongest proposal)
- **Block:** BB-01, BB-03. **Model in force:** Italy, CAD art. 68(1) and (1-ter): six named solution types, proprietary licence only after a reasoned finding ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Latvia MK 581 Annex 2 (COTS/open source, extension, new development) ([text](https://www.vestnesis.lv/op/2026/189.20)).
- **Proposal:** the §15(2)(f) justification must cover named options (reuse of public IT, open source, market product, development) with lifecycle cost.
- **Effort:** implementing regulation (amend Decree 401/2023 / project intent template).
- **Directive 2014/24/EU:** internal pre-tender step; specification stays neutral.
- **Interoperable Europe Act:** art. 4(6) priority for equivalent open interoperability solutions fits the same comparison.

### P2. A central, searchable register of published justifications
- **Block:** BB-09, BB-12. **Model in force:** Spain's CTT directory with legal effect (RD 203/2021) ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)); Portugal art. 9 publication platform.
- **Proposal:** publish §15(2)(f) justifications and MIRRI approvals in one place, so that other bodies can find reusable solutions.
- **Effort:** guideline or implementing regulation.

### P3. Extend core duties below EUR 1m in simplified form
- **Block:** BB-02. **Model in force:** Spain art. 157(3) (no threshold for the reuse search).
- **Proposal:** a short reuse/OSS check for projects below the large-project threshold, using §11(4) scaling.
- **Effort:** implementing regulation.

### P4. Pre-procurement testing
- **Block:** BB-06. **Model in force:** Portugal CCP art. 35-C ([DL 177/2026](https://files.diariodarepublica.pt/gratuitos/1s/2026/09/17200.pdf)).
- **Effort:** statute amendment (Act 343/2015, not read).

## What Slovakia can teach others

- The most complete single article in the sample: alternatives justification, publication, prior approval, increments, and mandatory licence/source-code terms, all backed by fines.
- §15(2)(g) is the best model for exit and lock-in contract terms (open circle of support suppliers, licensing to any public body, supplier-change cooperation).
- Duties reach municipalities and regions.

## Caveats

- Medium confidence; decree numbering mismatch (§15(4) vs §15(2)(i)); Decree 46/2025 not read; the Act version read is valid to 31 Dec 2026.
- No evidence on how the published justifications look in practice.
