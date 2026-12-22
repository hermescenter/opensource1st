# Audit observatory: data model and mapping

Module added by [#21](https://github.com/hermescenter/opensource1st/issues/21). It sits next to the legal analysis (`countries/XX.json`) and does not change it.

- **Legal analysis** (`countries/`) answers: *what must a public buyer do before buying software?*
- **Audit observatory** (`audit/`) answers: *which independent body can check whether the buyer spent more than necessary on proprietary products or IT services, with which powers, through which channels, with which technical capacity, and what has it found so far?*

The two meet on the jurisdiction code. Every audit record points to the legal analysis of the same jurisdiction (`os1st.legal_analysis`), and every jurisdiction file lists its institutions, cases and sources.

## Files

| File | Records | Content |
|---|---|---|
| `import/2026-12-22/` | 329 files | The package as received (see `import/PROVENANCE.md`) |
| `data/meta.json` | 1 | Dataset ID, versions, snapshot, scope, counts, package validation |
| `data/jurisdictions/XX.json` | 32 | One per jurisdiction: EU-27, EU, and the UK, CH, NO, IS benchmarks |
| `data/institutions.jsonl` | 75 | National SAIs, the ECA, 16 German Landesrechnungshöfe, 13 Spanish OCEX, territorial directories |
| `data/audit_cases.jsonl` | 79 | ICT audit precedents and leads |
| `data/sources.jsonl` | 397 | Country source records (329 distinct URLs) |
| `data/research.jsonl` | 31 | Studies, standards, manuals, audit networks |
| `data/methodology.json` | 1 | Method sections and the technical checklist |
| `data/rechecks.jsonl` | 4 | Official pages re-read on 2026-12-22, with locator, evidence and qualification |
| `data/source_registry.jsonl` | 391 | One record per exact URL: host, origins, statuses, direct and context chunks, rights |
| `data/source_links.jsonl` | 1,178 | Chunk ↔ source relations, `direct` or `context` |
| `data/backlog.jsonl` | generated | Research backlog: gaps, leads to verify, source queue |
| `review/` | 4 + reports | Resolutions, case reviews, source checks, gap findings, new candidates (see `review/README.md`) |
| `i18n/en.json` | 1,664 | English translation of every Italian text, by key; originals in `data/i18n/it.json` |
| `BACKLOG.md`, `CONFLICTS.md` | generated | Readable backlog; differences and overlaps with the legal analysis |

The retrieval corpus (`knowledge_base/corpus.jsonl`, `source_index_corpus.jsonl`), the SQLite databases, the Markdown dossiers and the research notes stay in `import/` and are used from there. The chunk IDs in `source_links.jsonl` resolve in the corpus.

## Keys and provenance

- **IDs are the original ones**: country code (`AT` … `UK`, `EU`), `sai-…` and `inst-…` (institutions), `audit-…`, `src-…`, `research-…`, `web-…` (source key, derived from the exact URL), `kb-…` (chunk).
- **Country codes** are those of the package. `GR` matches this project. `UK` is kept as received (ISO 3166 would be `GB`).
- **Provenance**: every record has `os1st.source_dataset = {dataset: "eu-public-audit-kb-2026-12-22", pointer: "site/data/dataset.json#/<table>/<index>"}`.
- **Separation**: the original record is unchanged. Everything this project adds is under `os1st`, so it can be stripped to get the original back. `audit/check.py` does exactly that on every run.

## Jurisdiction file

The original country record has 38 fields. They are split into blocks, following step 2 of the handoff protocol, so that mandate, powers, access, territorial level, procurement and technical capacity are never collapsed into one flag.

| Block | Original field → field in block |
|---|---|
| `identity` | `code`, `country` → `name`, `country_code`, `scope`, `as_of`, `case_count`, `institution`, `website`, `model_label`, `jurisdiction_model` |
| `mandate` | `mandate` → `text`, `mandate_matrix_source` → `matrix_source`, `jurisdictional_function`, `ex_ante_audit`, `parliamentary_oversight_structure`, `national_sai_central`, `national_sai_regional`, `national_sai_local`, `national_sai_municipalities`, `territorial_matrix_note` |
| `powers_and_actions` | `intervention` → `text` |
| `citizen_access` | `citizen_route`, `contact_url`, `contact_details`, `directory_url` |
| `territorial` | `territorial` → `text`, `territorial_directory` → `directory` |
| `procurement` | `procurement` → `text`, `premarket_type`, `premarket_legal` |
| `technical_capacity` | `technical_capabilities` → `declared_and_structure`, `technical_observed` → `observed_activity`, `technical_capacity_status` → `status`, `technical_capacity_status_note` → `status_note`, `itwg_member`, `itwg_note` |
| `gaps` | `gaps` → `research_priorities`, `data_gaps` |
| `os1st` | `legal_analysis` (path or null), `institutions`, `audit_cases`, `sources` (IDs), `lang`, `source_dataset` (with `original_key_order`) |

A field missing from the original stays missing (`contact_details`, `territorial_directory` and `jurisdiction_model` exist for 9 jurisdictions only). `null` stays `null`. In the flags it means *not verified or not applicable*, never *no*. The ECA 2024 flags describe the national SAI's perimeter for EU funds and are qualified in `territorial_matrix_note`.

## Audit case: the evidence ladder

`os1st.evidence_ladder` keeps apart the seven things the handoff asks never to merge. Each step only restates an original qualification and says which one (`basis`). Without one, the value is `not_assessed`.

| Step | Values | Derived from |
|---|---|---|
| `ict_audit` | `documented`, `lead_to_verify` | `source_status` |
| `technical_or_economic_comparison` | `reported_in_research_notes`, `not_assessed` | category `alternatives` |
| `explicit_oss_comparison` | `direct`, `oss_adoption_or_project_not_comparison`, `not_demonstrated`, `unknown` | `oss_comparison_status` |
| `local_provider_comparison` | `category_comparison_without_price`, `not_demonstrated` | `local_provider_comparison_status` |
| `economy_finding` | `signal_in_research_tags`, `not_assessed` | cost, TCO, pricing, economy… tags |
| `concrete_action` | `signal_in_research_tags`, `not_assessed` | tag `follow-up` |
| `verified_result` | `core_page_rechecked`, `not_verified` | `research_notes/verified_core_sources.json` |

After a primary-source review (`review/case_reviews.jsonl`), the steps are restated from the primary text: `verified_result` becomes `primary_confirmed`, `primary_partially_confirmed`, `primary_not_confirmed`, `primary_contradicts_notes` or `primary_not_accessible`; for confirmed cases `explicit_oss_comparison`, `local_provider_comparison` (`not_in_primary_text` when absent), `economy_finding` (`in_primary_text`) and `concrete_action` (the action type) follow the review, and `basis` names the document and locator. The import-time values stay in the import.

`direct` means an explicit comparative reference or OSS adoption in the document. It is not proof of a net saving. A "signal" is a research tag to be checked in the report, not a finding. Nothing in the ladder says that the use of proprietary or foreign software was inefficient, unlawful or harmful. Gross spend, estimated cost, net saving and realised saving are different things and are never equated.

## Institutions, sources, research

- Institution: the original fields, plus `os1st.level_type` (`national_sai`, `supranational_sai`, `regional_audit_body`, `territorial_directory`) next to the original `level` label. `source_status` describes the type of evidence, not a certification.
- Source: the original fields, plus `os1st.source_key`, which joins it to `source_registry.jsonl`. There, `verification_status`, the origins and the direct/context chunks tell how far each reference was used. `accessed_date` is the date of registration, not proof that the document was read.
- Research: the original fields and provenance.

## Checks

`python3 audit/build.py && python3 audit/check.py` (pipeline stage `audit-validate`).

- **Import**: SHA-256 of every file against MANIFEST.json.
- **Lossless**: the original `dataset.json`, registry, links and rechecks are rebuilt from `data/` and compared value by value, including types, nulls, missing keys and key order.
- **Relations**: unique IDs; every country, `source_id`, `source_key` and chunk ID resolves.
- **Registry coverage**: every URL in the dataset and in the research notes is in the registry.
