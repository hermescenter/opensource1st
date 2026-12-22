# Knowledge base RAG and provenance

This knowledge base is a structured export of the original research in Italian, intended for human review and downstream AI. Source titles remain in their original languages where available. 

## Input recommendation

- Embed **corpus.jsonl** for substantive knowledge.
- Embed **source_index_corpus.jsonl** for discoverability of references with titles, domain, and record links, or keep it as a separate lexical/metadata index.
- If the system accepts only one file, use **rag_corpus_complete.jsonl** (the union, 1 record per line). Never ingest the combined file and both separate files simultaneously.
- Each record is UTF-8 JSON. The text is intended to be self-contained. For unusually long documents, chunk further using section boundaries, preserving record IDs, country code, qualification and citation metadata. Do not lose the source relationships during embedding.
- The corpus contains synthesized research, not original full-text webpages. A missing original text is not evidence that the site does not contain relevant information.

## Entity and provenance model

- A `chunk.id` is a deterministic hash of type and record ID. The original dataset has stable keys for countries (ISO code or EU), institutions, audit cases, research and sources.
- `record_id` refers to a record in the original dataset, group of country fields, source recheck or methodology; source-index records refer to source keys.
- `source_key` is a deterministic identifier derived from the exact URL; fragments, query strings, and distinct URL variants remain preserved.
- **Direct links:** the reference is directly associated with the case, study, institution or governing reference in that chunk. This is not a guarantee of full verification, nor claim-level evidence for every part of a country narrative.
- **Context links:** the original research associates the source with the country or theme; the link does not assert that every claim in the corresponding text is supported by it.
- **Registry links:** link the bibliographic index record to the URL itself.
- Country sources are catalogued in full, even if a particular document has not been linked to an individual assertion or fully read. Titles can be research labels, not guaranteed exact catalogue titles. The source registry includes origin paths in the dataset/raw notes and original record identifiers.
- `verification_status` distinguishes a rechecked excerpt of an official page, a registered research reference and an embedded URL.
- `source_status` distinguishes 69 case records based on official report or summary from 10 secondary/unverified leads. It is not a universal proof or assessment of legality.
- `as_of` is the snapshot date. The original dataset's `accessed_date` is a registration/ricognizione date and must not be interpreted as proof that the full document has been read.
- `full_text_archived: false` for all external references; there is no mirrored third-party text. Citations link to the original.

## Files

| File | Format / purpose |
|---|---|
| stats.json | Counts/checks for the package |
| corpus.jsonl | Substantive chunks, including profiles, technical capacity, procurement, authority, cases, bibliography, method and uncertainty |
| source_index_corpus.jsonl | One retrieval note per URL |
| rag_corpus_complete.jsonl | Concatenated complete retrieval corpus |
| corpus_index.csv | Chunk inventory and metadata |
| source_registry.jsonl / .json / .csv | Source records, host, URL, statuses, paths, direct/context chunk IDs |
| source_sites.json / .csv | Deduplicated index grouped by exact hostname |
| source_urls.txt | Plain URL list suitable for planning a lawful recheck |
| source_links.jsonl / .csv | Relationship table: chunk ID → source key, direct or context |
| bibliography.json | CSL-style bibliographic data (known metadata only; not all required citation fields verified) |
| retrieval_plan.jsonl | Prioritized original source verification queue for the receiving AI |
| knowledge.sqlite | Read-only retrieval database with structured chunks, sources, relation table, FTS5 lexical index |
| dossiers/ | Human-readable notes grouped by country, case, research, original hostname, method and checked core sources |

## Search

Run from the root of the extracted ZIP:

```bash
python scripts/query_knowledge.py '"open source" OR Microsoft' --type audit_case --limit 10
python scripts/query_knowledge.py 'TCO OR licenze' --country FR
```

The SQLite database also supports relational joins on source and chunk IDs. To make a retrieval system use the metadata as filters, not only embedding text. Preserve distinctions in `evidence_status`, `type`, `country_code`, and `qualification`.

## Source and redistribution conditions

Only the distilled research and link catalog are bundled. Do not republish whole pages or reports without checking their reuse terms, rights and document-specific license. A public URL is not equivalent to permission for bulk replication. For new source acquisition, prefer official publications, APIs and downloads provided by the author/editors, protect any personal or confidential data, respect robots/rate limits and attribution, record retrieval date/hash/page/section. The source registry is a reproducible recovery map; coverage is limited to URLs retained in available research materials and supplementary rechecks, not a reconstruction of browsing history or results not saved.

## Regenerating

```bash
python scripts/rebuild_dataset.py
python scripts/build_knowledge_base.py
```

The second command regenerates the core corpus, registry, dossiers and FTS. The priority queue and manifest are generated by the package validation script. The handoff notes and recheck supplement must remain with the archive.
