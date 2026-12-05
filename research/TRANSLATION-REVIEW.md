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
