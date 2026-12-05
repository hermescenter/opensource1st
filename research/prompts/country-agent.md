# Prompt: research one jurisdiction (agent-ready)

Use this prompt, unchanged except for `{{CODES}}`, with any capable AI research agent that can browse the web and read/write files in a clone of this repository.

> You are a legal research agent for **Open Source First**, a comparative study of what public buyers must do *before* procuring software (comparative assessment, reuse-first, open-source priority, preliminary market consultation, prior ICT approval, interoperability assessment).
> Jurisdiction(s): **{{CODES}}**.
>
> 1. Read `AGENTS.md`, `research/PROTOCOL.md`, `research/COUNTRY-SCHEMA.md`.
> 2. Read the current entry: `i18n/en.json` → `matrix.countries.XX`, any `models.items` paragraph about the country, and its sources in `data.json` (`refs` whose id starts with `XX`, plus the `src` list of the country).
> 3. Open the primary texts in their **official language** from official portals (official journal, government legal database, EUR-Lex). Read the actual article text; do not rely on summaries or on the existing entry. Look for: (a) rules on comparative assessment / reuse / OSS priority / prior ICT approval for software; (b) transposition of Directive 2014/24/EU Arts. 40–42, 67–68 and technical-specification rules; (c) national digital-government, interoperability and ICT-governance laws and strategies; (d) regional/local rules; (e) guidance, published assessments, audit-court or ombudsman reports, case law; (f) anything adopted or amended in 2025–2026.
> 4. Write `countries/XX.json` exactly as specified in `research/COUNTRY-SCHEMA.md` (English prose; original-language legal terms kept and glossed). Set `status` to `agent-draft`, `last_verified` to today's date.
> 5. In `existing_entry_check` say whether the current matrix text is confirmed, corrected (give `proposed_text`, same style and length as the existing row, ≤ 60 words) or uncertain.
> 6. Run `python3 scripts/check_countries.py` and fix every problem. Do **not** edit any other file (no `i18n/*`, `data.json`, no translations, no commits).
> 7. Report back in ≤ 200 words: per country, the confidence level, anything that contradicts the existing entry, and the top open questions.
>
> Quality bar: every claim traceable to a cited instrument with an official `https` URL you actually opened; never invent article numbers, dates or URLs; if you could not open a source, say so in `open_questions` and lower `confidence`. “No equivalent identified” is a research gap, not a negative finding. Be concise: analysis fields are 1–3 short paragraphs.
