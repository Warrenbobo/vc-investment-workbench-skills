# Index Synchronization and Migration

## 1. Canonical authority

The canonical SQLite is authoritative. JSON export and Markdown are derived. The manifest records synchronization metadata.

## 2. Hash contract

- Compute SHA-256 over the exact bytes of the JSON export (`media_asset_catalog.json`).
- Store it in manifest `catalog_sha256` (now the export hash).
- Record the export generation timestamp in the manifest.
- SQLite is canonical and does not match an external hash; it records its own schema version in `index_metadata`.

## 3. Safe export and recovery import

Regenerating the JSON export (the only derived JSON operation):
1. Open the canonical SQLite read-only.
2. Read `full_record` for every asset and entity.
3. Serialize the export with the current schema/catalog version.
4. Validate against the export schema.
5. Atomically replace the previous JSON export.
6. Update the manifest export hash/timestamp.

Recovery import (only when the canonical SQLite is lost or corrupt):
1. Read the JSON export.
2. Create a new SQLite and populate `full_record`, review columns and the derived query cache.
3. Run `PRAGMA foreign_key_check` and `PRAGMA integrity_check`.
4. Atomically replace the recovered SQLite.

If any step fails, preserve the previous file; do not claim the library is synchronized.

## 4. Update behavior

`update_media_index.py`:
- no-ops when the canonical SQLite is unchanged;
- regenerates the JSON export when the SQLite state changes.

The canonical SQLite supports native row-level mutation (transactional); the JSON is a derived dump.

## 5. v1.0 to v1.1 migration

Run `migrate_v1_catalog.py` with distinct output paths for the new catalog and manifest. The script:
- requires a v1.0.0 catalog;
- sets schema/catalog version to 1.1.0;
- adds an empty project entity registry;
- adds empty `entity_links` to each asset;
- adds `intrinsic_qualification` with `unassessed`/`unknown` values;
- preserves existing asset descriptions, scores, occurrences, hashes and IDs;
- marks the SQLite index as missing until built.

Migration must not invent entity mappings, quality findings, usage rights or source metadata. Never overwrite v1.0 inputs.

## 5.1 v1.1 to v1.2 migration (SQLite canonical)

Run a project-level `migrate_v1.1_to_sqlite.py` that:
- reads the v1.1 JSON catalog plus any separate review-decisions file;
- builds the canonical SQLite, storing each asset/entity as a `full_record` JSON column;
- merges review decisions into `asset_entity_links.review_result`/`review_comment` and into the full-record links;
- regenerates the JSON export (v1.2.0) and validates the round-trip (export == source + review merged).

## 6. Recovery

- Missing SQLite: restore from the JSON export (recovery import).
- Corrupt SQLite: preserve a copy if required by the workspace, then restore from export.
- Unsupported SQLite/FTS capability: retain structured SQL if possible and disclose unavailable tokenizer functionality.
- Failed export: keep the last known JSON export; do not mark it current.
