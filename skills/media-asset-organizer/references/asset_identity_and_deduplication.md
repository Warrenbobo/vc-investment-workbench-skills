# Asset Identity and Deduplication

## 1. Three separate concepts

- **Canonical asset:** one unique image-content record in the project media catalog.
- **Source occurrence:** one appearance/file instance of that asset in a source document, parser output or authorized folder.
- **Related asset:** a different image that is visually similar, derived from, or a later version of another asset.

Do not conflate canonical identity with file location or source placement.

## 2. Stable image IDs

Use the project-scoped sequence format:

`IMG-000001`, `IMG-000002`, ...

Rules:

1. Allocate IDs from `next_image_sequence` in the project manifest.
2. Never infer an ID from a filename or directory.
3. Never recycle an ID, including after an asset is superseded or archived.
4. Moving a file does not change its ID if its exact content is unchanged.
5. An ID remains stable across analysis viewpoints within the same project.
6. Do not reuse IDs across different projects as though they identify the same global asset.

If the manifest is missing but a catalog exists, reconstruct the next sequence only from a fully validated catalog and record the recovery. If identity cannot be reconciled safely, stop and request guidance.

## 3. Exact duplicate detection

Use SHA-256 over the actual file bytes when supported.

- Same SHA-256 and same bytes: one canonical asset with multiple source occurrences.
- Different SHA-256: distinct canonical assets, even if filenames match.
- Hash unavailable: do not claim exact deduplication. Use conservative separate records or a clearly documented pending identity check.

A matching filename, dimensions or OCR text is not sufficient to establish an exact duplicate.

## 4. Visually similar assets

Perceptual hashes, embeddings or visual comparison may identify candidates for review if the runtime supports them. They are not required for v1.0.

Do not automatically merge:

- Different chart versions.
- Charts with changed data or periods.
- Cropped or annotated variants that may omit important context.
- Re-encoded images with different bytes unless an authorized equivalence process establishes that they are the same asset for this library's purpose.

Record a `related_assets` relationship such as `visually_similar`, `version_of`, `supersedes` or `derived_from`, with a concise rationale.

## 5. Source occurrences

Every canonical asset should retain one or more source occurrences. Each occurrence should record:

- Stable occurrence ID, e.g. `OCC-000001`.
- Actual image-file path.
- Source document path/name, if known.
- Source artifact ID and version, if available.
- Source page number/label or other locator, if known.
- Extraction method.
- First-seen and last-seen timestamps.

An occurrence may have an unknown source document. Preserve the image and mark provenance as unresolved rather than inventing a source.

## 6. Changed content and version history

If a path previously associated with one asset now contains different bytes:

1. Do not overwrite the old canonical record.
2. Allocate a new image ID for the new content.
3. Preserve the prior asset record.
4. Link the records using a suitable relationship such as `supersedes` or `version_of`.
5. Update the source occurrence to reflect the new file state without erasing historical provenance.

If the old file is merely inaccessible, do not assume it was replaced or deleted.

## 7. Representative retrieval path

The canonical record's `image_path` should point to an actual, currently accessible representative file path when available. Prefer a stable original source path. If the only available copy was newly extracted, use its actual path under the authorized media-library root.

All additional occurrences retain their own `image_file_path`. Never invent or normalize a path in a way that changes its meaning.

## 8. Canonical record versus source-placement IDs

Project-level IDs in this skill identify unique canonical content. A downstream document-ingestion workflow may assign a separate ID to each placement of a visual object on a source page. These namespaces serve different purposes and must not be silently substituted for one another.
