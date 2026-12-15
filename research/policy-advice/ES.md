# Spain — policy advice

Basis: `countries/ES.json` (agent-draft, confidence **medium**, last verified 2026-12-05, category A). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by a Spanish lawyer.

## Current position

1. Ley 40/2015 art. 157(3): before acquiring, developing or maintaining an application, every administration consults the AGE general directory (CTT) and must use a full or partial reusable solution unless non-reuse is justified in efficiency terms (art. 7 LO 2/2012) ([Ley 40/2015](https://www.boe.es/eli/es/l/2015/10/01/40)).
2. RD 203/2021 art. 64(5): the conclusions go into the *expediente de contratación* ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)); ENI art. 16 (as rewritten) sets licensing defaults (EUPL sought, IP for the administration).
3. There is no open-source-first or general comparative duty; declaring software open source is permissive (art. 157(2)).
4. LCSP art. 115 regulates market consultation when used (published reasoned report); art. 126 neutral specifications ([LCSP](https://www.boe.es/eli/es/l/2017/11/08/9)).
5. The format of the efficiency justification is undefined; no CTT statistics, audits or case law were found.

## Refinement proposals

### P1. Add an open-source step and a justification template to RD 203/2021 art. 64(5) (strongest proposal)
- **Block:** BB-01, BB-03. **Model in force:** Italy, CAD art. 68(1-ter) and AgID phase 2: after the public-reuse search, an open-source search, ending in a reasoned *accertamento impossibilità* before a proprietary licence ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)); Portugal, DL 107/2012 art. 4-A (OSS and total-cost evaluation for licences).
- **Proposal:** extend the recorded search from the CTT to open-source solutions generally, and fix the content of the efficiency justification (candidates, criteria, lifecycle cost, reasons).
- **Effort:** implementing regulation (Real Decreto amending RD 203/2021); a technical interoperability standard (*norma técnica*) could carry the template.
- **Directive 2014/24/EU:** internal pre-tender step; the tender that follows stays neutral (art. 42(4), LCSP art. 126).
- **Interoperable Europe Act:** aligns with art. 4(6) for interoperability solutions.

### P2. Publish the reuse/non-reuse justification
- **Block:** BB-12. **Model in force:** Slovakia §15(2)(f) (justification published) ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Spain's own LCSP art. 115 already publishes consultation reports.
- **Proposal:** publish the art. 64(5) conclusions on the *perfil de contratante* with the tender documents.
- **Effort:** implementing regulation.
- **Directive:** neutral.

### P3. Lifecycle and exit analysis for larger applications
- **Block:** BB-10. **Model in force:** Latvia MK 581 pts 37, 39 (≥7-year analysis; lifecycle-cost test for refusing a shared resource) ([text](https://www.vestnesis.lv/op/2026/189.20)); Italy CAD art. 68(1-bis) (TCO incl. migration per AgID).
- **Proposal:** above a threshold, the efficiency justification includes multi-year lifecycle and exit cost.
- **Effort:** guideline (SGAD guidance) or implementing regulation.
- **Directive:** consistent with arts. 67–68 life-cycle costing.

### P4. Market consultation above a threshold
- **Block:** BB-05. **Model in force:** Finland §65(3) ([Act 519/2026](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519)); Hungary 63/2022 §1 ([text](https://njt.jog.gov.hu/jogszabaly/2022-63-20-22)).
- **Proposal:** make the art. 115 consultation mandatory for large software contracts, with open-source and reusable options within scope; keep the existing published-report rule.
- **Effort:** statute amendment (LCSP).
- **Directive:** art. 40 permits; art. 115 already includes art. 41-type safeguards.

### P5. Pre-procurement testing
- **Block:** BB-06. **Model in force:** Portugal CCP art. 35-C ([DL 177/2026](https://files.diariodarepublica.pt/gratuitos/1s/2026/09/17200.pdf)).
- **Proposal:** a regulated, published test period so that CTT and open-source candidates can be tested before the specification.
- **Effort:** statute amendment (LCSP).
- **Directive:** arts. 40–41 safeguards.

## What Spain can teach others

- A reuse catalogue with legal effect: consulting the CTT is a statutory precondition for acquiring, developing or maintaining software, for all administrations including regions and municipalities, with no threshold.
- The result is recorded in the procurement file, a low-cost evidence trail.
- ENI art. 16 licensing defaults (EUPL, IP and reusability for the administration).
- LCSP art. 115: the best-drafted market-consultation transparency rule in the sample.

## Caveats

- Medium confidence; CTT content and usage, regional instruments and 2025–2026 amendments not checked.
- No sanction specific to art. 157 identified.
