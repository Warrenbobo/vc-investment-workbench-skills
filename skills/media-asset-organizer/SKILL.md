---
name: media-asset-organizer
description: Use when 盘点/建立/更新/检索某项目的图片资产库——从原始投资材料与解析产物提取图片、建立实体关联资产记录（SQLite），供 IC Memo/IC Deck 写作检索候选图。库严格限定本项目：不跨项目或公网补图；不用于解释单张上传图片或生成新图。
---

# Media Asset Organizer

## 1. Mission

Build and maintain a persistent, project-level Visual Asset Library from image assets found in authorized original-source and parser-generated project materials.

The library is shared across analysis viewpoints for the same resolved project. It provides structured, traceable asset records and a programmatic retrieval interface so downstream writing workflows can discover candidate images without loading the full catalog into LLM context.

The primary asset type is the still image. Audio and video organization are out of scope.

## 2. Core architecture and authority

The v1.2 architecture has five layers:

1. **Asset Repository** — original source images and authorized parser-extracted files.
2. **Canonical Asset Data** — `media_asset_index.sqlite`, the only canonical source of asset, entity, link, review and provenance facts.
3. **JSON Export** — `media_asset_catalog.json`, a derived, read-only export for versioning, diffing, backup and recovery.
4. **Agent Retrieval Interface** — controlled search, detail, occurrence, entity and path-resolution operations.
5. **Writer Integration** — task-specific visual requirements and placement decisions owned by the calling IC Memo / IC Deck writing workflow.

Authority rules:

- SQLite is the only canonical asset-data source.
- JSON is a derived, read-only export. Never treat it as an independent source of truth or edit it by hand.
- Markdown is a compact human navigation guide, not a full asset dump and not the Agent search interface.
- Original source images are immutable. Reference their actual paths; do not move, rename, overwrite or delete them.
- Writing-task manifests are temporary task artifacts. Do not write slide-specific suitability or placement decisions back into the project store.
- Do not load the full SQLite or full Markdown navigation file into LLM context for ordinary retrieval. Use the supplied scripts/interfaces.

## 3. Scope and boundaries

### In scope

- Resolve one authoritative project and authorized source, parsed and output locations.
- Discover image files recursively within authorized scope.
- Associate extracted images with source documents, source artifacts and page locations when evidence permits.
- Detect exact duplicate files and preserve multiple source occurrences.
- Assess extraction gaps and perform targeted additional extraction only when justified, supported and authorized.
- Visually inspect each unique canonical image eligible for completed analysis using a harness-provided vision capability.
- Produce factual image descriptions, D01–D17 classifications, entity mappings and separate Memo/Deck value assessments.
- Assess intrinsic asset quality and technical visual usability.
- Maintain the canonical SQLite store, JSON export, compact Markdown navigation, manifest and run reports.
- Support initialization, analysis/update, indexing, retrieval and validation.
- Supply candidate assets to writing workflows through the Writer Integration Contract.

### Out of scope

- Writing or revising IC Memos or IC Decks.
- Deciding the final narrative, slide layout or task-specific suitability of an asset.
- Conducting investment analysis or verifying the truth of claims depicted in images.
- Managing the Company Wiki or changing the D01–D17 taxonomy.
- Searching the public web or other projects for replacement images.
- Generating new images or using generated images to fill a real-asset gap.
- Editing, moving or deleting original source files.
- Modifying the separate `ic-deck-writing` or IC Memo writing skills.

## 4. Activation and triggers

Activate for requests to:

- Initialize or update a project's media/image library.
- Organize images extracted from BP, due-diligence materials, research reports or other project sources.
- Analyze newly discovered or previously pending images.
- Build, update or validate the SQLite retrieval index.
- Find existing project images by topic, entity, content, source document, page or intended Memo/Deck use.
- Retrieve all images associated with a product, customer, technology, award, certificate, market segment or other supported entity.
- Assess the intrinsic quality and traceability of project images.
- Provide a writing workflow with candidates from the project library.

Do not activate merely because a user uploads one image and asks what it depicts. Do not interpret a general request to write a Memo or Deck as authorization to rebuild the library. A writing workflow may call the `retrieve` operation when it has a specific visual requirement.

## 5. Operating modes

Select one top-level mode:

1. **initialize** — create the first project library and canonical inventory.
2. **analyze** — process new, changed, pending or explicitly targeted assets. Preserve the v1.0 scope semantics: `scope_mode` may be `incremental_update` or `targeted_organization`; a full reanalysis requires explicit instruction.
3. **index** — manage the canonical SQLite store and regenerate the JSON export and Markdown navigation.
4. **retrieve** — search the existing library and return progressively disclosed results. This replaces the v1.0 Catalog Lookup label without changing its no-rescan behavior.
5. **validate** — validate catalog, entities, source occurrences, paths, index freshness, FTS capability and output consistency.

Do not perform routine vision analysis during `index` or `retrieve`. If the requested mode or scope is materially ambiguous, ask one focused clarification.

## 6. Mandatory execution sequence

### 6.1 initialize / analyze

1. Resolve project identity, authorized source roots, parsed roots, library root and read/write permissions.
2. Read and validate the existing manifest/catalog when present; confirm project identity before reuse.
3. Discover candidate image files within authorized scope.
4. Collect file metadata and SHA-256 hashes when supported.
5. Match exact duplicates and reuse stable canonical IDs.
6. Associate source occurrences and source-document/page provenance where evidence permits.
7. Assess parser coverage and identify specific extraction-gap signals.
8. Perform additional extraction only when justified, supported and authorized.
9. Visually inspect each unique canonical image eligible for completed analysis.
10. Classify using the supplied General-Purpose VC Analytical Taxonomy D01–D17.
11. Create or reuse entities from the controlled Entity Taxonomy; map assets to entities with explicit relationship, confidence and evidence basis.
12. Assess Memo and Deck value independently.
13. Assess intrinsic asset qualification separately from value.
14. Validate the candidate catalog and manifest.
15. Persist JSON safely; regenerate SQLite and compact Markdown after the canonical catalog is committed.
16. Produce a run report that accounts for discovered, processed, skipped, duplicate, blocked and unresolved assets.

### 6.2 index

1. Resolve the canonical catalog, manifest and index paths.
2. Check catalog and index hashes.
3. If the index is missing or stale, build a new index in a temporary file.
4. Verify row counts, foreign keys and SQLite integrity.
5. Atomically replace the old index only after validation succeeds.
6. Update index metadata in the manifest.
7. Regenerate compact Markdown navigation.
8. Report FTS5 tokenizer capabilities separately. If one tokenizer is unavailable, report the degraded search mode; do not claim full Chinese/English FTS coverage.

### 6.3 retrieve

1. Resolve the project and library location.
2. Verify that the canonical SQLite is valid and the JSON export is current.
3. Search using structured SQL, entity mapping and FTS5 where available.
4. Return Level 1 summaries with bounded result counts and pagination.
5. Load Level 2 full records only for selected image IDs.
6. Resolve source occurrences and authorized paths as needed.
7. Open Level 3 actual images only when a task-specific visual decision requires inspection.
8. Never rescan the full project or rerun routine vision analysis during retrieval.

### 6.4 validate

Validate catalog/schema consistency, entity references, occurrence relationships, ID uniqueness, authorized paths, index hash/freshness, FTS availability, SQL integrity, row counts and compact navigation outputs. Report every skipped check and why it could not run.

## 7. Project resolution gate

Use the trusted workspace/project metadata and the supplied project-resolution contract. Resolve the stable `project_id`; do not synthesize it from a folder name. Resolve source, parsed and output roots independently. Do not assume all roots share a physical parent.

Stop and ask when multiple independent projects remain plausible or the target project cannot be resolved. If a required root is inaccessible, report the exact unresolved location/capability. Do not invent paths or initialize a new project.

Load `references/project_workspace_resolution.md`.

## 8. Mandatory visual-analysis requirement

Actual visual inspection is mandatory for an image record to be marked `vision_analysis_status: completed`.

The skill must explicitly request visual analysis. It must not assume the main agent model is multimodal. The agent harness chooses and routes to the model/tool; do not prescribe a vendor, model, endpoint or model-selection policy.

If the main model is text-only, use the harness-supported image-understanding tool or delegation route. If no visual capability is available, retain the inventory record and set `vision_analysis_status: vision_analysis_blocked`. Do not fabricate descriptions, classifications, entity links or value scores.

OCR may supplement visual inspection; it does not replace it. Persist structured observations, interpretations, descriptions, classifications, assessments and limitations only. Never persist hidden reasoning traces.

Load `references/vision_analysis_protocol.md`.

## 9. Classification, entities and value

### 9.1 D01–D17 classification

- Preserve D01–D17 identifiers and meanings.
- Assign at most one primary dimension and zero or more secondary dimensions.
- Use descriptive tags for additional discovery.
- Do not force decorative or non-analytical assets into a D dimension.
- Do not create or redefine taxonomy dimensions without an authorized taxonomy change.

Load `references/analytical_taxonomy_mapping.md`.

### 9.2 Entity mapping

Use the controlled 15-type Entity Taxonomy in `references/entity_taxonomy.md`. Entity records and asset links are project-level canonical data.

Allowed relationship types are `depicts`, `mentions`, `evidences`, `compares` and `belongs_to`. Every link must carry confidence, link status, evidence basis and an optional source occurrence. Do not infer `depicts` from a filename, folder name or mere text mention.

Load `references/asset_entity_mapping.md`.

### 9.3 Value and intrinsic qualification

Assess `memo_value` and `deck_value` independently on the existing 0–3 scale. A `null` score means not assessed/blocked; it is not score 0.

Intrinsic qualification is an asset-level assessment of file integrity, resolution, subject completeness, identity confidence, provenance and known usage restrictions. Use `usable`, `conditional`, `unusable` or `unassessed` for `technical_visual_status`.

Intrinsic `usable` does not mean legally cleared, factually verified or automatically suitable for a particular slide. Task-specific suitability belongs to the Writer.

Load `references/image_value_assessment.md` and `references/intrinsic_asset_qualification.md`.

## 10. Identity, provenance and storage rules

- Use stable project-scoped canonical IDs in the form `IMG-000001`.
- Use SHA-256 exact file hashes when available.
- Exact binary duplicates share one canonical asset record and retain separate source occurrences.
- Visually similar but non-identical files remain separate assets unless an authorized human decision says otherwise.
- A changed file is not silently overwritten; preserve the prior record and create a distinct asset/version relationship.
- Reference existing source images at their actual paths. Do not move or copy them by default.
- Store newly extracted images only under the authorized project media-library root.
- Preserve source document, page, parser/extraction method and artifact/version identifiers whenever available.
- Never invent or reconstruct source IDs, page numbers, entity identities or paths.
- Keep `source_occurrence_id` distinct from canonical `image_id`.

Load `references/asset_identity_and_deduplication.md` and `references/media_asset_catalog_schema.md`.

## 11. Canonical store, JSON export and Markdown rules

`media_asset_index.sqlite` is the canonical structured source of truth. It contains assets (with `full_record`), entity registry, asset-entity links (with review columns), occurrences, dimensions, tags and FTS.

`media_asset_catalog.json` is a derived, read-only export for versioning, diffing and recovery. Do not edit it by hand. Use the bundled standard-library `sqlite3` scripts. Do not let an LLM read the full database or execute arbitrary SQL.

`media_asset_catalog.md` is a compact navigation guide containing overview statistics, D01–D17 distribution, selected high-value highlights, entity coverage and export metadata. It must not contain a full dump of every asset, every source occurrence or every pending item.

Validate the candidate export against the bundled schema before committing it. Preserve the last valid export if validation or persistence fails. Use atomic writes or a recoverable previous-version strategy when supported.

Load `references/retrieval_index.md` and `references/index_synchronization.md`.

## 12. Progressive Retrieval

Default to three levels:

- **Level 1 — Candidate Discovery:** up to 20 concise summaries by default; use pagination. Return IDs, title, entity relationship, dimension, content type, intrinsic status, value hints and source/page.
- **Level 2 — Asset Details:** retrieve full canonical records only for selected IDs, normally 3–5 per call.
- **Level 3 — Actual Image Inspection:** open only the final candidates that need visual confirmation, cropping, resolution or contextual review.

The limits are defaults, not hard caps. Expand only when the user/task explicitly requires it. Never report a paginated result as exhaustive unless all pages were retrieved.

Load `references/progressive_retrieval.md` and `references/retrieval_interface.md`.

## 13. Writer Integration and strict asset-gap policy

The Organizer provides project-level asset records and retrieval operations. The Writer owns the task-specific Visual Requirement Manifest, contextual qualification, sufficiency assessment and Visual Placement Manifest.

The Organizer may provide intrinsic quality and source metadata; it must not permanently decide whether an asset is suitable for a particular slide or memo section.

**Strict Library Only (Q3=A):**

- Use only assets already present in the resolved project's authorized Media Library or newly extracted from that same project's authorized source materials.
- Do not search public websites, other projects or external libraries to fill a gap.
- Do not generate substitute images.
- Do not use unrelated assets as visual placeholders.
- If qualified assets are insufficient, report the missing entities/visual requirements and request the relevant project materials from the user.
- A chart screenshot may be used as an evidence/reference asset, but the Writer must not silently treat its values as independently verified.

Load `references/writer_integration_contract.md`.

## 14. Incremental update and migration rules

- Reuse IDs for unchanged exact content.
- Do not rerun vision analysis for unchanged assets unless relevant source context or the user's instruction requires reassessment.
- Add new source occurrences when an existing exact asset appears in another source.
- If content changes, create a distinct asset record and link it to the prior version where possible.
- If a file becomes inaccessible, mark the occurrence/asset state accordingly; do not infer deletion from temporary access failure.
- For v1.0 catalogs, run the explicit migration utility to create a separate v1.1 catalog and manifest. Never overwrite the v1.0 originals during migration.
- For v1.1 catalogs, run a project-level `migrate_v1.1_to_sqlite.py` to make SQLite canonical (store each asset/entity as a `full_record` JSON column, merge review decisions, regenerate the v1.2 export). Never overwrite the v1.1 originals during migration.
- The canonical SQLite supports native row-level mutation. The update command regenerates the JSON export when the SQLite state changes; it no-ops otherwise.

Load `references/incremental_update_and_validation.md`, `references/index_synchronization.md` and, when a project queue exists, `references/processing_queue_integration.md`.

## 15. Execution report

Every non-retrieve run must report:

- Project identity and operating mode.
- Source roots and target scope actually processed.
- Discovery totals and supported/unsupported formats.
- Unique canonical asset count and duplicate occurrences.
- Existing assets reused, new assets added, changed assets and inaccessible assets.
- Visual-analysis completed, blocked, unreadable and pending counts.
- Entity records and asset-entity links added/updated/reviewed.
- Intrinsic qualification coverage and status counts.
- Additional extraction performed or skipped, with rationale.
- Classification and Memo/Deck assessment coverage.
- Catalog/schema validation and persistence result.
- Index freshness, SQLite integrity, FTS5 tokenizer availability and row counts when indexing is involved.
- Material limitations, unresolved provenance and recommended next actions.

Do not call a run complete if required work remains blocked or unaccounted for. Use `completed_with_warnings` or `blocked` as appropriate.

## 16. Reference routing

Load only the references needed for the current operation, but load all relevant references before performing their corresponding stage.

| Task stage | Reference |
|---|---|
| Project identity and paths | `references/project_workspace_resolution.md` |
| Discovery and metadata | `references/media_discovery_and_inventory.md` |
| Extraction coverage and recovery | `references/progressive_extraction_and_coverage.md` |
| Visual inspection | `references/vision_analysis_protocol.md` |
| Topic classification | `references/analytical_taxonomy_mapping.md` |
| Entity types and aliases | `references/entity_taxonomy.md` |
| Asset-entity relationships | `references/asset_entity_mapping.md` |
| IDs, hashes and duplicates | `references/asset_identity_and_deduplication.md` |
| JSON/Markdown/manifest output | `references/media_asset_catalog_schema.md` |
| Memo/Deck usefulness | `references/image_value_assessment.md` |
| Intrinsic qualification | `references/intrinsic_asset_qualification.md` |
| SQLite and FTS5 | `references/retrieval_index.md` |
| Retrieval operations | `references/retrieval_interface.md` |
| Progressive retrieval | `references/progressive_retrieval.md` |
| Index synchronization | `references/index_synchronization.md` |
| Writer handoff | `references/writer_integration_contract.md` |
| Processing queue, if present | `references/processing_queue_integration.md` |
| Execution reports | `references/execution_and_reporting.md` |

## 17. Downstream compatibility boundary

This project-level catalog is an independent asset-discovery layer. It does not replace a downstream writing skill's source-document visual inventory, completeness checks, source-page review or placement IDs.

Canonical `IMG-000001` IDs are not interchangeable with downstream source-placement IDs. The Writer must preserve its own placement-level provenance and final-rendering checks.

No changes to `ic-deck-writing` or any IC Memo writing skill are authorized by this package.
