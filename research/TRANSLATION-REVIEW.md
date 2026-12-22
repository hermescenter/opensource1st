# Translation review queue (v0.1.0)

Machine-assisted translations; points flagged by the translating agents for native-speaker / legal review.

- **All languages**: official short title of Regulation (EU) 2024/903 (Interoperable Europe Act) and titles of Directive 2014/24/EU Arts. 40 and 68 to be checked against each EUR-Lex language version.
- **cs**: added gloss: DIA/OHA review under zákon č. 365/2000 Sb. (not in EN source).
- **da**: "Statens It-råd" named as risk-assessment body (not in EN source).
- **de**: gloss on *Soll-Vorschrift* (deviation only in justified atypical cases).
- **el**: added gloss on the National Digital Transformation Strategy (Βίβλος Ψηφιακού Μετασχηματισμού) for ν. 4727/2020.
- **fi**: inferred that Act 519/2026 amends hankintalaki 1397/2016 §65 — verify.
- **fr**: confirm that DINUM thresholds are set by *arrêté*.
- **ga**: DGOU / OGCIO Irish renderings are unofficial.
- **hr**: added names NN 120/2016 and *prethodno savjetovanje sa zainteresiranim gospodarskim subjektima*.
- **hu**: verify that Decree 301/2018 names DKÜ as evaluating body; "proprietary" changed to *zárt forráskódú*.
- **lt / lv**: verify statutory wording of VPĮ Art. 27 and PIL §§18/41.
- **mt**: Maltese title of 2024/903 unconfirmed.
- **pl**: PL entry paraphrases Art. 83 Pzp wording.
- **ro**: CTE expanded to "Comitetul Tehnico-Economic din cadrul ADR".

## Added in v0.2.0 (2026-12-05)

- **All languages:** new short UI strings machine-translated by the maintainer agent without a second reviewer: `cta.*` (call to action), `nav.contribute`, `matrix.analysis_link`. Check naturalness and register (formal address: DE, FR, HU, NL, RO, PT, EL, HR; informal: ES, IT).
- **ga, mt:** the new strings are the least certain (small-language review is a priority).
- **Planned:** a cross-check of every language edition by at least two independent LLMs, then native-speaker review; country analyses (`countries/*.json`) are English-only for now and have no translations.

## Cross-check by two LLMs (2026-12-05)

Every language edition was reviewed against the English by **two independent LLMs** (ChatGPT, Gemini; web chats, default models, same prompt from `scripts/review_prompt.py`). Raw findings: `research/review-2026-12/<lang>.json`. Policy: apply an edit only if both models flag the same words and a maintainer judges it safe; all other findings are *candidates for native-speaker review*, not errors. The models disagree often (ChatGPT rewrote far more than Gemini) and produced false positives, e.g. the “del Hermes Center” article and a self-contradicting Gemini finding on Art. 41 titles.

| Lang | ChatGPT findings | Gemini findings | Flagged by both | Applied |
|---|---|---|---|---|
| bg | 42 | 18 | 7 | 2 |
| cs | 39 | 13 | 6 | 0 |
| da | 46 | 18 | 7 | 0 |
| de | 35 | 14 | 5 | 0 |
| el | 29 | 10 | 3 | 0 |
| es | 26 | 13 | 2 | 0 |
| et | 40 | 16 | 4 | 1 |
| fi | 40 | 12 | 6 | 0 |
| fr | 36 | 14 | 4 | 1 |
| ga | 41 | 12 | 7 | 0 |
| hr | 39 | 15 | 5 | 0 |
| hu | 19 | 11 | 1 | 1 |
| it | 38 | 12 | 1 | 1 |
| lt | 42 | 13 | 4 | 0 |
| lv | 43 | 11 | 7 | 1 |
| mt | 64 | 20 | 9 | 1 |
| nl | 49 | 8 | 2 | 0 |
| pl | 50 | 10 | 4 | 2 |
| pt | 50 | 18 | 1 | 1 |
| ro | 33 | 15 | 5 | 0 |
| sk | 26 | 12 | 4 | 1 |
| sl | 55 | 10 | 7 | 0 |
| sv | 37 | 8 | 4 | 0 |

Applied (12): bg `cta.p` + AT row, et PT row (*eelarvamused* = “prejudices”, corrected to “opinions”), fr `cta.p`, hu NL force, it `site.project`, lv AT row, mt AT row, pl BE row + `site.project`, pt `cta.p`, sk `site.project`.

Highest-value open points for native reviewers (flagged by both, not applied): official titles of Directive 2014/24/EU Arts. 40–41 and Regulation (EU) 2024/903 in cs, el, hr, sl, sv, it; *comparative assessment* / *market consultation* terminology (da, et, sv, fi); Irish and Maltese rendering of “pull request”/“issue” (ga, mt); the German gloss *(sollen)* kept in the bg DE row; meaning shifts proposed for the LT row in fi/pl/cs (low-value vs. below the small-procurement threshold).

- **2026-12-05:** new strings `cta.needs_h` and `cta.needs` (support wanted: legal research, case law, language review, practice, dissemination) added in all languages, machine-translated and not yet reviewed (ga and mt least certain).

## 2026-12-22 — "Public audit" section (#21)

New strings `nav.audit` and `audit.{h,p,link}` in all 24 languages. Drafted by Claude Opus 5.5, then reviewed by a second, separate agent run for faithfulness, national public-audit terminology and naturalness: 9 languages confirmed (it, es, pt, cs, sk, sl, da, mt, ga), 14 corrected (el "εισηγμένη" meant "listed"; fr "juridictions" read as courts → "ordres juridiques"; et/lv/lt nav labels were the proper names of the national audit offices → generic terms; hu heading meaning; bg "въведено"; ro "Audit public"; fi "Julkisen talouden tarkastus"; de, pl, hr, sv, nl phrasing). A review by a different model family and by native speakers is still welcome.
