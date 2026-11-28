# SQLite Retrieval Index

## 1. Purpose and authority

`media_asset_index.sqlite` is the canonical store. `media_asset_catalog.json` is a derived, read-only export/backup, not a second source of truth. Rebuild the SQLite from the JSON export only for recovery.

The store uses Python's standard-library `sqlite3`. No external database server or third-party runtime dependency is required.

## 2. Logical tables

| Table | Purpose |
|---|---|
| `assets` | Query-critical asset fields and summary text |
| `source_documents` | Normalized source-document identities and known metadata |
| `asset_occurrences` | Image-to-document/page occurrence relationships |
| `entities` | Controlled project entity registry |
| `entity_aliases` | Canonical names and aliases for entity lookup |
| `asset_entity_links` | Relationship-specific asset/entity associations |
| `asset_dimensions` | Primary and secondary D01–D17 mapping |
| `asset_tags` | Normalized descriptive tags |
| `asset_fts_unicode` | Unicode token full-text index |
| `asset_fts_trigram` | Trigram substring full-text index |
| `index_metadata` | Schema version, export hash, counts and tokenizer availability |

The SQLite schema is implemented in `scripts/media_index.py`. Each asset/entity row carries a `full_record` JSON column holding the complete canonical record; relational columns, child tables and FTS are a derived query cache.

## 3. Source-document normalization

The catalog preserves source occurrence details within each canonical asset record. During indexing, occurrences are normalized into `source_documents` and `asset_occurrences` for efficient SQL filtering.

A stable document ID is derived from an explicit source artifact ID/version when available; otherwise the actual source path/version is used, with readable filename only as a last-resort key. The derived ID does not replace the source's own artifact ID.

Document type, year and reporting period are indexed only when explicitly present in the canonical occurrence metadata. Do not infer them from filenames.

## 4. FTS5 strategy

Use two optional FTS5 virtual tables:

- `unicode61` for conventional Unicode token search, especially English terms, IDs, model numbers and alphanumeric terms.
- `trigram` for substring matching in Chinese and mixed-language text.

The trigram tokenizer indexes overlapping three-character sequences. A query shorter than three Unicode characters cannot rely on trigram matching; use structured fields, entity aliases or a bounded `LIKE` fallback.

At build time, probe both tokenizers independently. Record:
- `fts5_unicode61_status`
- `fts5_trigram_status`
- combined `fts5_status`: `available`, `partial`, `unavailable` or `not_checked`.

Do not assume FTS5 or the trigram tokenizer is compiled into every SQLite runtime. If unavailable, structured SQL remains usable and keyword retrieval must disclose its fallback/degraded method.

## 5. Query strategy

1. Apply structured filters: D dimension, content type, asset status, intrinsic status, value minimum, entity type, source document type/year and relationship.
2. Apply entity ID and alias matching.
3. Run quoted/bound FTS phrase search through available tokenizers.
4. If no FTS match is available or the query is shorter than three characters, use a bounded literal `LIKE` fallback over indexed text and aliases.
5. Return a bounded, paginated candidate set.
6. Load full JSON details only for selected image IDs.

All SQL values must be bound parameters. Do not interpolate user text into SQL. FTS query input must be treated as a quoted phrase, not raw FTS syntax.

## 6. Search ranking

Text relevance is the primary ordering signal for text queries. Intrinsic status and general Memo/Deck scores may be secondary ordering hints. Do not treat a high `deck_value` as proof of suitability for the current slide.

For structured-only searches, use stable value and ID ordering, and disclose that no text relevance ranking was applied.

## 7. Index freshness

SQLite is canonical and does not go stale against the JSON. The manifest records the JSON export hash and generation timestamp; the export is regenerated on demand.

## 8. Scale and context

A program reads the SQLite locally (the JSON export only for recovery). Neither the full SQLite nor the full JSON must be injected into LLM context for ordinary search. Default Level 1 retrieval returns at most 20 summaries; use pagination for more. Level 2 retrieves selected full records from SQLite `full_record`; Level 3 opens selected images.

## 9. Indexed source metadata

The FTS text also includes available source-document names, paths, locators, document types and years. Structured source filters still use occurrence/document relations; absent type/year metadata is not inferred.
