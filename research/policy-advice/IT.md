# Italy — policy advice

Basis: `countries/IT.json` (agent-draft, confidence **medium**, last verified 2026-12-05, category A). Advice drafted 2026-12-15. Building blocks: [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md). Not legal advice; not reviewed by an Italian lawyer.

## Current position

1. CAD art. 68 binds every *pubblica amministrazione*, with no value threshold, to a *valutazione comparativa tecnico-economica* of six solution types before acquiring software ([art. 68](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68)).
2. A proprietary licence is allowed only if the comparison shows, *motivatamente*, that no adequate public-sector or free/open-source solution exists (art. 68(1-ter)); criteria include total cost, open formats and interfaces, security, data protection, SLAs (art. 68(1-bis)).
3. Art. 69 requires publication of commissioned code under an open licence and that the administration hold the rights ([art. 69](https://docs.italia.it/italia/piano-triennale-ict/codice-amministrazione-digitale-docs/it/stabile/_rst/capo_VI-articolo_69.html)).
4. AgID guidelines set a three-phase path with Developers Italia as the search catalogue; their binding weight under art. 71 CAD is unverified.
5. No ex-ante body checks the assessment; no published assessments, audits (Corte dei conti, ANAC) or case law were found.

## Refinement proposals

### P1. Publish the *valutazione comparativa* (strongest proposal)
- **Block:** BB-12. **Model in force:** Slovakia, Act 95/2019 §15(2)(f): the owner justifies the chosen solution against alternatives and *makes this public* ([text](https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html)); Portugal, DL 107/2012 art. 9: ARTE publishes opinions and methodologies ([DL 33/2026](https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf)).
- **Proposal:** require that the art. 68 assessment, including the *accertamento impossibilità* that precedes a proprietary licence, be published (e.g. with the procurement documents or on Developers Italia), with security-based redactions.
- **Effort:** guideline first (art. 68(1-ter) delegates method and criteria to AgID); if the guidelines' binding force is insufficient, implementing regulation or statute amendment.
- **Directive 2014/24/EU:** publication of a pre-tender internal assessment does not touch arts. 40–42; it improves transparency (art. 18 principles). Sensitive content can be withheld.
- **Interoperable Europe Act:** none directly; for trans-European services the art. 3 interoperability report is already public.

### P2. A check point with a consequence for larger purchases
- **Block:** BB-04, BB-13. **Model in force:** Portugal's binding *parecer prévio* with nullity of contracts concluded without it (DL 107/2012 arts. 6, 8); Latvia, MK 581 pt 49: procurement may not start before VARAM approval above EUR 140,000 ([text](https://www.vestnesis.lv/op/2026/189.20)); Slovakia §15(2)(i) and fines in §29.
- **Proposal:** above a value threshold, make the art. 68 assessment subject to verification (by AgID or a designated body) before the tender, with a clear consequence if it is missing.
- **Effort:** statute amendment (new gate and consequence). First check what art. 18-bis CAD already provides (open question in IT.json).
- **Directive:** a national pre-tender approval is outside the Directive's procedural rules; it must not lengthen or distort the procedure (deadlines, as in PT's 15 days).
- **IEA:** none directly.

### P3. Record the result in the procurement file with a standard format
- **Block:** BB-02, BB-12. **Model in force:** Spain, RD 203/2021 art. 64(5): conclusions of the reuse search are incorporated in the *expediente de contratación* ([RD 203/2021](https://www.boe.es/eli/es/rd/2021/03/30/203)).
- **Proposal:** a short mandatory form (searches done, candidates found, reasons for rejection, TCO figures) attached to the procurement file; also update art. 68(1-bis), which still cites D.Lgs. 50/2016, to D.Lgs. 36/2023.
- **Effort:** guideline (form, via AgID Annex E); statute amendment for the cross-reference fix.
- **Directive:** neutral; internal documentation.

### P4. Lifecycle and exit terms in contracts
- **Block:** BB-07, BB-10. **Model in force:** Slovakia §15(2)(g): no limits on use of system, documentation and source code; support suppliers chosen from an open circle; licensing to any other public body; data belong to the buyer; supplier cooperation on change of supplier; fines for breach.
- **Proposal:** complement art. 69(2) (rights in developed software) with mandatory exit terms (data, documentation, supplier-change cooperation) for all software contracts, including licences and SaaS.
- **Effort:** guideline (model clauses) or statute amendment for mandatory effect.
- **Directive:** art. 42(1) allows specifying IP transfer; exit terms must be linked to the subject matter and must not exclude equivalent offers.

### P5. Structured pre-procurement testing
- **Block:** BB-06. **Model in force:** Portugal, CCP art. 35-C (DL 177/2026): published, free, time-limited tests (30 days, up to 90), no consideration, single-operator tests need reasons ([DL 177/2026](https://files.diariodarepublica.pt/gratuitos/1s/2026/09/17200.pdf)).
- **Proposal:** allow and regulate test periods so that open-source and reusable candidates found in the art. 68 search can be tested against market products on equal terms.
- **Effort:** statute amendment to D.Lgs. 36/2023 (not read; check whether an equivalent exists).
- **Directive:** must respect arts. 40–41 (no distortion, measures for prior involvement), as PT's text does.

## What Italy can teach others

- The only statute in the sample that fixes an order of solution types and conditions a proprietary licence on a reasoned finding (art. 68(1-ter)): model for DE §16a, FR art. 16, ES RD 203/2021.
- A combined inbound/outbound design: search before buying (art. 68) and publish what is commissioned (art. 69), linked to one catalogue.
- Assessment criteria written in statute (TCO, open formats, interoperability, security, data protection, SLAs).

## Caveats

- Medium confidence; art. 69 read on the docs.italia.it copy, not Normattiva; D.Lgs. 36/2023 not read.
- Open questions: AgID adoption act and art. 71 effect; art. 18-bis sanctions; regional open-source laws; any published assessments.
- The lack of found audits and case law is a research gap, not evidence of non-compliance.
