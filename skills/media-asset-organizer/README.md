# media-asset-organizer v1.2.0

A portable, vendor-neutral Agent Skill for project-level visual asset organization, entity-linked metadata, low-context retrieval and controlled handoff to IC Memo / IC Deck writing workflows.

See [`REVISION_REPORT.md`](REVISION_REPORT.md) for the v1.1-to-v1.2 change log, validation results and deployment caveats.

## Architecture

- `media_asset_index.sqlite` — canonical source of truth (structured tables + `full_record` + FTS5).
- `media_asset_catalog.json` — derived, read-only JSON export for versioning, diffing and recovery.
- `media_asset_catalog.md` — compact human navigation guide, not a full asset dump.
- `media_library_manifest.json` — project identity, authorization and store/export synchronization metadata.
- `scripts/` — standard-library store/export management, search, detail, entity, occurrence, path and validation utilities.
- `references/` — workflow, taxonomy, data, qualification, retrieval and Writer integration contracts.
- `schemas/` — JSON Schemas for canonical data and Writer interface artifacts.
- `examples/` — synthetic sample catalog, navigation, entity mapping, product/market retrieval and Writer handoff manifests.
- `tests/` — acceptance scenarios, retrieval benchmark cases and executable unit tests.

## Quick start

All commands below require Python 3.10+ and use the standard library for runtime indexing/search. JSON Schema validation in the package validator uses `jsonschema` when installed; it is an optional development-time dependency.

### 1. Migrate a v1.0 catalog (if needed)

Migration never overwrites the v1.0 input:

```bash
python scripts/migrate_v1_catalog.py \
  --catalog path/to/v1.0/media_asset_catalog.json \
  --output-catalog path/to/v1.1/media_asset_catalog.json \
  --manifest path/to/v1.0/media_library_manifest.json \
  --output-manifest path/to/v1.1/media_library_manifest.json
```

The migration adds empty entity links and explicitly unassessed intrinsic qualification. It does not invent entities or visual findings.

### 2. Recover/import the store (from the JSON export)

```bash
python scripts/build_media_index.py \
  --catalog path/to/media_asset_catalog.json \
  --manifest path/to/media_library_manifest.json
```

The index is created under the manifest's resolved `library_root` unless `--output` is supplied; any explicit output must remain inside that authorized root.

### 3. Search

```bash
python scripts/search_media_assets.py \
  --index path/to/media_asset_index.sqlite \
  --catalog path/to/media_asset_catalog.json \
  --query "晶圆检测设备市场" \
  --dimension D06 \
  --content-type chart \
  --limit 20
```

Short queries use a bounded `LIKE` fallback when trigram search is not applicable. Structured SQL remains available if FTS5 is not compiled into the runtime.

### 4. Retrieve selected details

```bash
python scripts/get_asset_details.py \
  --catalog path/to/media_asset_catalog.json \
  --image-id IMG-000123
```

### 5. Search by entity

```bash
python scripts/get_entity_assets.py \
  --index path/to/media_asset_index.sqlite \
  --catalog path/to/media_asset_catalog.json \
  --entity-id ENT-PRODUCT-A \
  --relationship depicts
```

### 6. Regenerate export and validate

```bash
python scripts/update_media_index.py \
  --index path/to/media_asset_index.sqlite \
  --output path/to/media_asset_catalog.json \
  --manifest path/to/media_library_manifest.json

python scripts/validate_media_index.py \
  --index path/to/media_asset_index.sqlite \
  --catalog path/to/media_asset_catalog.json
```

### 7. Regenerate navigation

```bash
python scripts/generate_catalog_navigation.py \
  --catalog path/to/media_asset_catalog.json \
  --manifest path/to/media_library_manifest.json
```

## Operating constraints

- The project Media Library is shared across analysis viewpoints.
- Vision analysis requires actual image inspection through the harness-selected vision capability.
- D01–D17 remains the authoritative analytical taxonomy.
- Entity types and relationships are controlled and evidence-based.
- Intrinsic asset qualification is separate from Writer-owned contextual suitability.
- Progressive retrieval defaults to 20 summaries, then 3–5 full records, then selected image inspection.
- Strict Library Only: no public-web or cross-project asset search, and no generated substitutes to fill gaps.
- Existing `queue.json` formats are not guessed; Tier/wave filters require a documented schema and explicit adapter.
- Original source files are immutable; task-specific Writer manifests live outside the canonical library.

## Validation

Run:

```bash
python scripts/validate_package.py
python -m unittest discover -s tests -p "test_*.py" -v
```

The package tests do not replace runtime tests of filesystem authorization, vision routing, parser extraction or the target agent harness.
