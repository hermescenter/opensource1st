# European public audit observatory

Who can check whether a public administration in Europe spent more than necessary on proprietary software or IT services, and recommend or order a correction? This module maps the bodies that can: supreme audit institutions, courts of auditors, regional and local audit bodies. For each, it records the mandate, the powers, how a citizen can ask for an audit and the technical capacity, together with the ICT audit precedents found so far.

It comes from a knowledge base received on 2026-12-22 and integrated in [#21](https://github.com/hermescenter/opensource1st/issues/21). The underlying research notes are in Italian.

- Data model, mapping and checks: [SCHEMA.md](SCHEMA.md).
- What is still to verify or research: [BACKLOG.md](BACKLOG.md).
- Differences and overlaps with the legal analysis: [CONFLICTS.md](CONFLICTS.md).
- Provenance of the import: [import/PROVENANCE.md](import/PROVENANCE.md).

Site: `/en/audit/`, one page per jurisdiction at `/en/audit/xx/`, data at `/api/audit/`.

## Status

These are imported research notes. On 2026-12-22 every case was read on its primary source where reachable and every source was checked (`review/README.md`): 44 cases confirmed, 24 partly confirmed, 11 not accessible, none contradicted. That review was done by AI agents; **no person has reviewed it yet**.

- **Desk research.** It is not legal advice, not a formal audit and not a finding of loss to the public purse.
- **References are leads until the primary text is read.** Only 4 official pages were re-read when the package was made, and 10 of the 79 cases rest on press or secondary sources.
- **Coverage varies by country.** Absence of evidence is not evidence of absence.

## Rules for anyone extending it

These apply to people and agents alike, on top of [AGENTS.md](../AGENTS.md). They come from the handoff of the original research.

1. **Never infer inefficiency, illegality, incompetence, breach, causality or loss** from the mere use of proprietary software or of a foreign vendor.
2. **Never equate spend figures.** Gross spend, hypothetical cost, net saving and realised saving are four different things.
3. **Unknown is not no.** Never turn `null` or "not verified" into `false`. Membership of a working group (such as EUROSAI ITWG) does not prove technical competence.
4. **Read before you publish.** Before a claim is published, read the primary source and record the locator (page, section), the date and the type of evidence. Keep URLs exact, including PDF page fragments. Keep direct and context references apart.
5. **Record each audit finding fully:** the period, the sample, the comparison criterion, the type of action, the administration's answer and the follow-up status, or say explicitly that they are not verified.
6. **Test every proposed alternative technically:**
   - equivalent requirements;
   - life-cycle cost, migration, integration, training and continuity;
   - security, interoperability and updates;
   - fees, hardware or cloud, staff and exit costs.

   Keep the vendor's origin, the licence, the hosting and the actual control apart.
7. **Track the law over time.** Rules change by date, threshold, exception, subject matter and level of government.
8. **Keep pre-market evaluation and ex-ante audit apart.** Pre-market evaluation is the buyer's preparatory step. Ex-ante audit is a review by the audit body before the act takes effect. Do not confuse either with remedies in tender litigation.
9. **Change data only through `audit/import/` or new dated records.** Never edit the imported values silently. A correction is a new record or a reviewed change with its source.

## Rebuild

```bash
python3 audit/build.py   # import -> audit/data, BACKLOG.md, CONFLICTS.md
python3 audit/check.py   # integrity, lossless round trip, relations
```
