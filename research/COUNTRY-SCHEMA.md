# Country analysis file (`countries/XX.json`)

One file per jurisdiction (ISO 3166 alpha-2, `EL` is written `GR` as in `data.json`; `EU` = EU institutions, bodies and agencies).
The file is **language-neutral data in English**: it is rendered as `/en/country/xx/`, exposed as `/api/countries/xx.json`, and folded into `llms-full.txt`.
Validate with `python3 scripts/check_countries.py`.

```jsonc
{
  "code": "IT",
  "name": "Italy",
  "status": "agent-draft",            // agent-draft | human-reviewed | outdated
  "last_verified": "2026-12-05",      // date the primary texts were last read
  "categories": ["A"],                // A–E as in the matrix legend (character of the rule, not a ranking)
  "summary": "2–4 sentence bottom line a public officer can use.",
  "existing_entry_check": {           // review of the current matrix row in i18n/en.json (matrix.countries.XX)
    "verdict": "confirmed",           // confirmed | corrected | uncertain
    "notes": "What was checked and what differs.",
    "proposed_text": null             // replacement for matrix.countries.XX.req, only if verdict = corrected
  },
  "instruments": [                    // every legal text relied on, newest first or by importance
    {
      "id": "IT-CAD-68",
      "title": "Codice dell'Amministrazione Digitale, Arts. 68–69",
      "citation": "D.Lgs. 7 March 2005, n. 82",
      "type": "statute",              // statute | regulation | decree | guideline | policy | case-law | audit | other
      "binding": "binding",           // binding | binding-central-only | soft-law | policy
      "status": "in-force",           // in-force | repealed | pending | not-yet-in-force
      "in_force_from": "2005-12-31",  // YYYY-MM-DD or null if unknown
      "url": "https://…",             // official publication (official journal / government legal portal) whenever possible
      "official_language": "it",
      "consulted": "2026-12-05",
      "provision": "What it says, paraphrased, with article/paragraph numbers. Keep key original-language terms in italics."
    }
  ],
  "analysis": {                       // each field 1–3 short paragraphs; say "not identified" rather than guessing
    "scope_and_addressees": "Who is bound: ministries, agencies, local authorities, state-owned entities, thresholds.",
    "core_obligation": "What must be done before procuring/developing software; the sequence of steps.",
    "binding_force": "Binding law vs government policy vs soft law; sanction or consequence of non-compliance.",
    "justification_and_exceptions": "Comply-or-explain, exemptions (security, defence, thresholds), what a valid justification contains.",
    "oversight_and_enforcement": "Which body checks, approves or audits; published decisions; case law; audit reports.",
    "interplay_with_procurement_law": "How it connects to Directive 2014/24/EU transposition (preliminary market consultation, technical specifications, Arts. 40–42, 67–68).",
    "regional_and_local_level": "Federal/regional/local rules and gaps.",
    "practice_and_evidence": "What is known about real application (catalogues, published assessments, audits); mark absence of evidence as such."
  },
  "open_questions": ["Concrete next research steps."],
  "confidence": "medium",             // high = primary text read for every claim | medium = some claims rest on secondary sources | low = mostly secondary
  "sources": ["IT1", "IT2"],          // existing IDs from data.json used by this file
  "new_sources": [                    // sources not yet in data.json; id = XX + next number
    {"id": "IT5", "type": "Legislation", "title": "…", "url": "https://…", "consulted": "2026-12-05"}
  ]
}
```

## Rules

- Every legal claim in `analysis` must be traceable to an entry in `instruments` (and each instrument has an official URL) or to a source in `sources`/`new_sources`.
- Prefer the official publication of the legal text in its original language; EUR-Lex for EU law. Secondary sources (OSOR, Commission country profiles) are labelled as such and lower `confidence`.
- Say what is *not* known. “No equivalent identified” is a research gap, never a negative finding.
- Sub-national instruments carry `level` (`region`, `city` or `local`) and, where known, `unit` (the Land, region or city, e.g. "München (Bayern)"); the page shows it under the citation. An instrument may carry `verified` (`date`, `verdict`: confirmed or corrected, `note`) when a second, independent agent re-read it on the source; this is provenance, not human review.
- Do not translate legal terms; keep them in the original language with a gloss.
- No vendor endorsement. No legal advice.
