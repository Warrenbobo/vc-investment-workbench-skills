# Media Asset Catalog Schema and Storage Contract

## 1. Canonical outputs

The project Media Library uses:

- `media_library_manifest.json` — project identity, authorized roots, run state and catalog/index synchronization.
- `media_asset_index.sqlite` — canonical structured asset/entity/link/review data; the only source of truth.
- `media_asset_catalog.json` — derived, read-only export for versioning, diffing, backup and recovery.
- `media_asset_catalog.md` — compact human navigation guide generated from JSON/manifest, not a full asset dump.
- `run_reports/` — historical execution reports.
- `retrieval_reports/` — optional retrieval benchmark and diagnostic reports.
- `assets/extracted/` — newly extracted assets only, when authorized.

Original source and parser-extracted images remain in their actual authorized locations. The Organizer references them; it does not move or rename them by default.

## 2. Schema files

- `schemas/media_asset_catalog.schema.json` — export/restore contract v1.2.0.
- `schemas/media_library_manifest.schema.json` — manifest schema v1.2.0.
- `schemas/vision_analysis_record.schema.json` — structured visual-analysis record.
- `schemas/entity_taxonomy.schema.json` — controlled entity types and relationship types.
- `schemas/visual_requirement_manifest.schema.json` — Writer-owned task requirement contract.
- `schemas/asset_match_report.schema.json` — Writer-owned match/qualification contract.
- `schemas/visual_placement_manifest.schema.json` — Writer-owned placement contract.

All use JSON Schema Draft 2020-12. The three Writer schemas are interface contracts, not additional canonical Media Library records.

## 3. Catalog top-level structure

The v1.2 export contains:

- `schema_version`: `1.1.0`
- `project_id`
- `catalog_version`
- `generated_at`
- `taxonomy_version`
- `entities`: project entity registry
- `assets`: canonical unique image records

The entity registry uses the controlled types in `references/entity_taxonomy.md`. Entity IDs are project-scoped.

## 4. Asset record structure

Each asset preserves the v1.0 fields and adds `entity_links` and `intrinsic_qualification`.

### Identity and file metadata

- `image_id`
- `asset_status`
- `image_path`
- `image_path_type`
- `file_name`
- `content_hash`
- `hash_algorithm`
- `file_metadata`

### Description

- `title`
- `content_type`
- `main_subject`
- `content_description`
- `observed_content`
- `interpretation`
- `key_information`
- `context_description`
- `evidence_role`

### Classification

- `status`
- `primary_dimension_id`
- `secondary_dimension_ids`
- `tags`
- `rationale`
- `not_applicable_reason`

### Value assessment

`memo` and `deck`, each with `score`, `status` and `rationale`.

### Quality

- `readability`
- `visual_quality`
- `reusability`
- `limitations`

### Intrinsic qualification (v1.1)

- `technical_visual_status`: `usable`, `conditional`, `unusable`, `unassessed`
- `file_integrity_status`: `verified`, `missing`, `corrupt`, `not_checked`
- `resolution_assessment`: `sufficient`, `limited`, `insufficient`, `unknown`
- `subject_completeness`: `high`, `medium`, `low`, `unknown`
- `identity_confidence`: `high`, `medium`, `low`, `unknown`
- `provenance_status`: `complete`, `partial`, `unresolved`, `unknown`
- `usage_restriction_status`: `no_known_restriction`, `restriction_recorded`, `unknown`, `not_assessed`
- `limitations`
- `assessed_at`

`no_known_restriction` is not legal clearance. Intrinsic usability is not task-specific slide readiness.

### Entity links (v1.1)

Each link has:
- `entity_id`
- `relationship`: `depicts`, `mentions`, `evidences`, `compares` or `belongs_to`
- `confidence`: 0–1
- `link_status`: `confirmed`, `inferred` or `needs_review`
- `evidence_basis`
- `source_occurrence_id` or null

A `mentions` relationship does not mean the asset depicts the entity.

### Provenance and processing

- `source_occurrences`: source image path, source document path/name, artifact/version, page/locator, extraction method and first/last-seen timestamps.
- `related_assets`: version, derivation or visual-similarity relationships.
- `processing`: vision, classification and value-assessment statuses and timestamps.

Source occurrences remain nested in the export for continuity. The SQLite store normalizes them into `source_documents` and `asset_occurrences` tables for querying.

## 5. Score and status semantics

Memo and Deck scores remain independent integers from 0 to 3:

- 0 — no meaningful use identified.
- 1 — low/contextual or supplementary use.
- 2 — medium/useful supporting material.
- 3 — high/strong evidence or presentation candidate.

A `null` score means not assessed, blocked or unavailable. It is not equivalent to score 0. A numeric score requires status `completed` and a rationale. A blocked/not-assessed score must be null.

Readability, visual quality, intrinsic qualification, source reliability and task-specific suitability are separate concepts. The catalog does not authenticate claims or assign legal clearance.

## 6. Compact Markdown navigation

The Markdown file is deliberately compact. It should contain:
- Library overview and processing counts.
- Intrinsic qualification status counts.
- D01–D17 distribution.
- A small set of high-value asset highlights.
- Entity coverage overview.
- Retrieval instructions.
- Index synchronization metadata.

It must not contain:
- A full expanded record for every image.
- Every source occurrence.
- A full pending-image list.
- A duplicate full-text index for secondary dimensions.

Recommended structure:

```markdown
# Project Media Library

## 1. Library Overview

## 2. Processing Status

## 3. Intrinsic Qualification Status

## 4. Asset Distribution by D Dimension

### D04 — Products and Services

## 5. High-value Asset Highlights

## 6. Entity Coverage Overview

## 7. Retrieval Instructions

## 8. Index Synchronization Metadata
```

The Markdown is for human orientation. Agent search must use SQLite/retrieval scripts.

## 7. Manifest responsibilities

The v1.1 manifest stores:
- Stable project identity and aliases.
- Resolved source, parsed and library roots.
- Read/write authorization.
- Catalog/schema/taxonomy versions.
- Next image ID sequence.
- Last scan/update/run metadata.
- Catalog SHA-256.
- Index filename/schema version/status.
- Export hash/build timestamp and store counts.
- Overall, Unicode61 and trigram FTS5 capability status.
- Markdown navigation generation timestamp.

Do not store secrets, credentials or raw model reasoning.

## 8. Paths and portability

Preserve actual runtime paths. Record `absolute`, `project_relative`, `uri` or `unknown`. Do not assume the project root and media-library root share a parent.

Safe path resolution must verify containment within confirmed project roots. Do not guess the base for a relative path. Newly extracted files may be written under `assets/extracted/` only when authorized.

## 9. Persistence order

For data updates:
1. Apply changes to the canonical SQLite in a transaction (update `full_record` and the derived query cache).
2. Run foreign-key and SQLite integrity checks; commit.
3. Regenerate the JSON export from SQLite.
4. Validate the export against the 1.2.0 export schema.
5. Atomically replace the previous JSON export.
6. Update manifest export hash and timestamp.
7. Generate compact Markdown navigation.
8. Validate generated outputs and write the run report.

If export generation fails after the SQLite is committed, keep the canonical SQLite and the prior JSON export, and mark the export stale in the manifest. Do not claim retrieval is current until synchronization succeeds.
