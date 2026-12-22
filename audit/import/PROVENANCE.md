# Provenance of the imported knowledge base

| | |
|---|---|
| Package | OpenSource1st European Public Audit Knowledge Base, version 1.0.0-handoff (dataset 1.0.0), snapshot 2026-12-22 |
| Received | 2026-12-22, from the maintainer, as a single ZIP (329 files + MANIFEST.json) |
| Integrity on receipt | every file matched MANIFEST.json (SHA-256 and size) |
| Kept in | `audit/import/2026-12-22/`, file for file |
| Language | Italian (source titles in their original languages) |
| Issue | [#21](https://github.com/hermescenter/opensource1st/issues/21) |

## The one change made on import

`START_HERE.md`, line 10: the address of a private online preview of the observatory was replaced by a note. It is not research content and is not meant to be public. The unmodified file and the original ZIP are kept outside the repository by the maintainer.

- SHA-256 in MANIFEST.json (original): `a3e342c3918accb7481fe030780619ddf0a70a26a34e2bbedf0f1a63470f9ba4`
- SHA-256 after the change: `4eed487d7b65f9ed9c2383ab8a9b543cc2f65f688e45f7761b45a61e30c89fc2`

`audit/check.py` verifies every other file against MANIFEST.json and this file against the hash above.

## What the package is, in its own words

Desk-based research, not legal advice, not a formal audit and not a finding of loss to the public purse. External sources are indexed, not copied: the package holds bibliographic metadata, URLs, links to evidence, summaries and derived data, and no full texts of third-party sites or reports (`full_text_archived: false` for every source). Not every registered URL was opened and read in full. Absence of evidence is not evidence of absence.

`site/data/observatory-github.zip` is an earlier standalone export identical to `site/` (same `dataset.json`); it is kept but not ingested.
