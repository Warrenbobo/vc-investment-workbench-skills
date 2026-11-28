# Incremental Update and Validation

## 1. Purpose

Maintain a stable project-level media catalog across repeated runs without unnecessary rescanning, reanalysis or loss of provenance.

## 2. Operating-mode behavior

### Initial Build

- Discover the full authorized source/parsed scope.
- Create the first manifest and catalog.
- Allocate stable IDs.
- Analyze all unique eligible assets.
- Report incomplete or inaccessible scope.

### Incremental Update

- Read and validate the existing manifest/catalog.
- Reconcile current authorized roots.
- Discover new/changed files.
- Reuse unchanged assets and their completed analysis.
- Add new source occurrences for exact duplicates.
- Reanalyze only changed content or assets whose relevant context/assessment needs updating.
- Regenerate derived outputs.

### Targeted Organization

- Restrict processing to the user-specified authorized scope.
- Reuse IDs and update source occurrences where matches exist.
- Do not claim the entire project catalog has been rescanned or fully refreshed.

### Catalog Lookup

- Search existing catalog metadata only.
- Do not perform full discovery, hashing or visual analysis unless the user explicitly escalates to an update/targeted task.

## 3. Change detection

Use the following order where capabilities permit:

1. File path and metadata comparison to identify potential changes.
2. SHA-256 content comparison to confirm exact content identity.
3. Source-context comparison to identify new provenance or context.
4. Vision reanalysis only when content or relevant interpretation context changes.

A metadata-only change with identical content does not automatically require vision reanalysis.

## 4. Update rules

| Event | Action |
|---|---|
| New exact content | Allocate a new image ID and analyze it. |
| Exact content already cataloged at another path | Reuse the canonical ID and add a source occurrence. |
| Same path, changed content | Create a new asset ID; preserve and link the prior record. |
| File moved, exact content unchanged | Keep ID; update the actual path/occurrence information. |
| File temporarily inaccessible | Mark the occurrence/asset as inaccessible or unresolved; do not delete. |
| Similar but non-identical content | Keep separate IDs; optionally create a similarity relationship. |
| New source context for an existing image | Add provenance; reassess interpretation only if context materially changes. |
| User requests full rebuild | Perform the explicit rebuild; do not silently substitute incremental mode. |

## 5. Safe persistence

- Validate candidate records before committing to the canonical SQLite.
- Prefer atomic writes or staged replacement for the derived JSON export.
- Preserve the last valid version if validation or persistence fails.
- Do not update the manifest's last-successful timestamp until the SQLite commit is confirmed.
- Do not claim successful persistence unless confirmed by the runtime.
- If only part of the output set is written, report the exact partial state and provide a recovery recommendation.

## 6. Validation checks

### Project and identity

- Catalog and manifest `project_id` match the resolved project.
- Image IDs are unique and conform to the agreed format.
- Sequence counter is greater than every allocated numeric suffix.
- Occurrence IDs are unique within the catalog.

### File and provenance

- Every asset has a valid representative path or an explicit inaccessible state.
- Every asset has at least one source occurrence.
- Occurrence image paths are present and are not fabricated.
- Source document/page fields are preserved when available.
- Exact duplicate content is not represented as multiple canonical assets unless hashing was unavailable or an explicit exception is recorded.

### Classification and assessment

- Primary and secondary dimension IDs belong to D01–D17.
- Classified records have exactly one primary dimension.
- Not-applicable records have a reason and no primary dimension.
- Secondary dimensions are unique and do not repeat the primary dimension.
- Scores are 0–3 or null.
- A numeric score has completed status and a rationale.
- A blocked/not-assessed score is null.
- Vision-blocked assets do not contain fabricated visual findings.

### Derived Markdown

- A single master catalog is generated.
- Topic chapters use Markdown heading hierarchy.
- Each full asset record appears once under its primary dimension or unclassified/not-applicable section.
- Secondary dimension references do not duplicate full records.
- Every JSON asset is represented in the Markdown catalog.
- Paths and IDs match the canonical store.

### Run report

- Discovered/unique/duplicate counts reconcile.
- Completed/blocked/unreadable/pending analysis counts reconcile.
- New/reused/changed/inaccessible asset counts reconcile.
- Extraction attempts and unresolved gaps are reported.
- Persistence and validation outcomes are explicit.

## 7. Run states

Use:

- `running`
- `completed`
- `completed_with_warnings`
- `blocked`
- `failed`

A run is `completed` only when all work required for the requested scope is accounted for, validation passes and persistence succeeds when persistence was requested and authorized.

Use `completed_with_warnings` when the requested scope is substantially processed but known non-critical limitations remain. Use `blocked` when a prerequisite prevents meaningful completion. Use `failed` when execution cannot safely produce a valid result.

## 8. Execution report template

Every non-lookup run should produce a Markdown report with:

1. Project and run metadata.
2. Mode and requested scope.
3. Resolved source/parsed/library roots.
4. Discovery totals and format coverage.
5. Unique canonical assets and duplicate occurrences.
6. New/reused/changed/inaccessible records.
7. Vision-analysis statuses.
8. Classification and Memo/Deck assessment coverage.
9. Extraction-gap assessment and actions.
10. Schema/consistency validation.
11. Persistence result.
12. Limitations, unresolved issues and recommended next action.

Do not expose hidden reasoning or raw model traces in the report.


## 8. v1.2 canonical data updates

When a catalog is updated:
- Keep `entities` as the project-level controlled entity registry.
- Reuse stable entity IDs and aliases when identity is confirmed.
- Add `entity_links` only with an explicit relationship, confidence, link status and evidence basis.
- Preserve `mentions` versus `depicts`.
- Add intrinsic qualification only when assessed; use `unassessed`/`unknown` rather than inventing results.
- Do not write Writer-specific contextual suitability or placement into the canonical catalog.

## 9. Derived JSON export

After a successful canonical SQLite commit, regenerate the JSON export using the bundled scripts. The export must match the canonical SQLite state. If export generation fails, preserve the previous valid export and mark it stale in the manifest.

`update_media_index.py` regenerates the export when the SQLite state changes and no-ops otherwise. Row-level mutation is native to the canonical SQLite.

## 10. Compact navigation

Regenerate `media_asset_catalog.md` as a compact navigation summary. Do not restore the v1.0 full asset dump. SQLite is the data layer; the JSON is a derived export; Markdown is navigation.
