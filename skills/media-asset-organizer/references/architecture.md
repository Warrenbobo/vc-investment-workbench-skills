# v1.1 Architecture

## 1. Mission

The Media Asset Library is a project-level Visual Asset Supply System. It organizes and indexes actual project image assets so IC Memo and IC Deck writing workflows can discover, qualify and place them efficiently.

It is not a slide designer, investment analyst, public-web image search agent or image-generation workflow.

## 2. Five-layer architecture

1. **Asset Repository:** immutable original source images and authorized parser-extracted files.
2. **Canonical Asset Data:** `media_asset_index.sqlite`, the only canonical source for asset, entity, link, review and provenance facts (structured tables + full_record + FTS5).
3. **JSON Export:** `media_asset_catalog.json`, a derived, read-only export for versioning, diffing, backup and recovery.
4. **Agent Retrieval Interface:** controlled functions/scripts for candidate search, entity lookup, detail retrieval, occurrence lookup and safe path resolution.
5. **Writer Integration:** task-level visual requirements, contextual qualification, sufficiency and placement owned by the calling Writer.

## 3. Authority and data flow

`Original/Parsed Images → Canonical SQLite → JSON export + Markdown → Retrieval Interface → Writer Task Artifacts`

- SQLite owns facts and mutable state (full_record payloads, review columns, constraints).
- JSON is a derived, read-only export for versioning, diffing and recovery; never edit it by hand.
- Markdown is a human navigation summary.
- Writer task manifests are not written back to the project store.
- A JSON export can be regenerated from SQLite.
- A Markdown navigation file can be regenerated from SQLite and manifest metadata.

## 4. Top-level operating modes

| Mode | Responsibility |
|---|---|
| `initialize` | First project inventory and catalog creation |
| `analyze` | New/changed/pending or explicitly targeted image analysis; supports incremental or targeted scope |
| `index` | Manage canonical SQLite; regenerate JSON export and navigation |
| `retrieve` | Search and progressively disclose existing assets without rescanning |
| `validate` | Validate schemas, relationships, provenance, export freshness and outputs |

The v1.0 Initial Build maps to `initialize`; Incremental Update and Targeted Organization map to `analyze` with an explicit scope; Catalog Lookup maps to `retrieve`.

## 5. Qualification boundary

Organizer-owned:
- File integrity and metadata.
- Resolution and readability observations.
- Subject completeness and identity confidence.
- Provenance completeness.
- Recorded/unknown usage restrictions.
- Intrinsic technical-visual status.

Writer-owned:
- Suitability for a specific slide or memo section.
- Whether the asset supports the exact page argument.
- Required entity coverage and sufficiency.
- Composition, crop, placement and caption.
- Final rendered output QA.

## 6. Strict Library Only

Use only assets in the resolved project's library or assets extracted from that project's authorized source materials. Do not search the public web, other projects or unrelated libraries to fill gaps. Do not generate substitute images. Report gaps and request project materials.

## 7. Non-goals

Vector database, embeddings, internet image search, generated images, automatic slide composition and automatic chart creation are not part of v1.1.
