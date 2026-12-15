# Policy advice layer

Status: agent draft, 2026-12-15. Not reviewed by lawyers. Not legal advice.

This folder turns the 28 legal analyses in `countries/` into concrete, comparative refinement proposals: for each Member State and for the EU level, how the evaluation of existing, reusable and open-source software before purchase could be improved, using only mechanisms **already in force in another Member State** as reference. It is the shared source for the "policy advice" passage of every article placed in a national legal venue (see `outreach/editorial/RULES.md`, issue #14).

## Files

| File | Content |
|---|---|
| [BUILDING-BLOCKS.md](BUILDING-BLOCKS.md) | 13 legal mechanisms (BB-01 … BB-13) found across the analyses: where each exists (instrument, article, official URL), legal force, evidence required, known weaknesses, countries where it was not identified; plus the Directive 2014/24/EU compatibility screen |
| `<CC>.md` (27 files) | per Member State: current position in five points, 3–6 refinement proposals (or, for BE, CY, LU, orientation only), what the country can teach others, caveats |
| [EU.md](EU.md) | EU institutions as buyers, EU-level lines for the procurement review, and the placeholder *Reform proposal cross-check* |

## Method

1. **Source base.** Only `countries/XX.json` (with the instrument URLs recorded there) and `data.json`. The one addition is Directive 2014/24/EU arts. 12, 42, 67 (opened 2026-12-15 via the legislation.gov.uk reproduction of the OJ text, because EUR-Lex refused automated access). Nothing was added from memory; no country file was edited.
2. **Building blocks.** Every mechanism in an `instruments[]` entry or `analysis` field that bears on pre-market evaluation was classified into one of 13 blocks. A block describes the character of a rule, like categories A–E, and is not a ranking.
3. **Gap mapping.** For each block, the countries where it was not identified are listed. These are research gaps.
4. **Proposals.** A proposal is admissible only if (a) the country file shows the gap, (b) at least one Member State or the EU already has the mechanism in force, cited with the URL from its country file, and (c) it passes the compatibility screen:
   - Directive 2014/24/EU: product neutrality (art. 42), market consultation and prior involvement (arts. 40–41), in-house and public-public cooperation (art. 12), life-cycle costing (arts. 67–68);
   - Interoperable Europe Act (Reg. 2024/903) arts. 3, 4(1), 4(6), 8(4) where relevant.
5. **Legislative effort.** Each proposal carries one grade: **guideline** (circular, administrative instruction, agency methodology, model contract), **implementing regulation** (decree, ordinance, government regulation, ministerial rulebook), **statute amendment** (act of parliament or decree-law). Where the instrument to be amended was not read, the grade says so.
6. **Strongest proposal.** One proposal per country is marked *strongest*: the one that closes the largest gap shown in the file at the lowest legislative effort, using a model whose text was read in primary form.
7. **Confidence carried over.** Each file repeats the country file's `confidence`. For `low` files the proposals are marked *conditional*; for BE, CY and LU the evidence is too thin and the file gives orientation only.

## How article writers must use these files

Every article placed in a national venue carries a **policy advice passage** with two parts:

1. **The venue's country.** Take the strongest proposal (and, if space allows, one more) from `<CC>.md`. State the foreign mechanism precisely (instrument, article, official URL) and the legislative effort. Present it as what the comparison shows is possible, not as what the country must do.
2. **The EU line.** One or two lines from `EU.md` Part B relevant to the argument, and, once filled, the corresponding row of *Reform proposal cross-check*.

Rules:

- **Re-verify before use.** Open the cited articles again, check the country file's `last_verified` and `open_questions`, and recompute any figure. These files are dated 2026-12-15 and inherit the 2026-12-05 country snapshot.
- **Respect confidence.** If the venue country's file is `low`, say so in the article ("preliminary, agent-drafted analysis not yet reviewed by a national lawyer"). Do not publish advice for BE, CY or LU until their files are upgraded.
- **Raw material, not text.** Do not paste these files into an article. Rewrite for the venue, in its language and legal vocabulary (RULES.md §2: one venue, one angle).
- **Neutral.** No vendors or products; no claim that a country "lags" or "leads". Categories and blocks describe the character of rules.
- **Directive compatibility is part of the argument.** Always state how the proposal fits arts. 40–42 (and art. 12 where reuse between authorities is involved); a jurist reader will ask.
- **Feed back.** If a reader, reviewer or new source changes a fact, correct the country file first (pull request, review queue), then this layer.

## Maintenance

- When a country file changes (status, confidence, new instrument), update the matching `<CC>.md` and any block in BUILDING-BLOCKS.md that cites it.
- When `analyses/eu-procurement-reform-2026/` is published, fill the *Reform proposal cross-check* table in EU.md, with articles and dates, from that analysis only.
- No script checks these files yet; a future check could verify that every URL cited here appears in a `countries/*.json` `instruments[].url` or `data.json` `refs` (Directive 2014/24/EU via legislation.gov.uk is the documented exception).
