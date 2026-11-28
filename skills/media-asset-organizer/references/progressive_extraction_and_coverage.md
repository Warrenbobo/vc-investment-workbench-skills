# Progressive Extraction and Coverage Assessment

## 1. Purpose

Prioritize already-extracted image assets while identifying specific signals that original source documents may contain important visuals missed by parsers.

The skill must not repeat a full source-document visual-completeness workflow by default. It performs targeted coverage assessment and escalates to additional extraction when justified.

## 2. Three-level strategy

### Level 1 — Existing extracted assets

1. Discover image files in parser-generated directories and other authorized source locations.
2. Read Markdown image references, parser manifests and available source-artifact metadata.
3. Associate extracted images with original source documents and pages where possible.
4. Inventory and visually analyze the discovered unique images.

### Level 2 — Coverage assessment

Look for concrete signals of possible missing visuals, including:

- Markdown contains image references that resolve to missing files.
- Parser metadata reports failed or omitted image extraction.
- Source-document page references identify figures or visual objects absent from the parsed asset inventory.
- A relevant source page appears to contain a chart, diagram, screenshot or photograph that has no corresponding extracted asset.
- The user explicitly reports that important images are missing.
- A source document is known to contain visual material but the parsed output has no corresponding visual assets.

A lack of images alone is not proof that extraction failed. Do not infer that every page must contain an image.

### Level 3 — Targeted additional extraction

When a material gap is supported:

1. Identify the specific source document and affected page/region.
2. Confirm the source is within authorized scope.
3. Check whether native-object extraction, document rendering or another supported extraction capability is available.
4. Extract only the relevant visual objects where feasible.
5. Preserve source document, page, object/region locator and extraction method.
6. Store newly extracted files under the authorized project media-library root.
7. Register them in the canonical catalog and run the normal visual-analysis workflow.

If a source page must be rendered to inspect or extract a figure, use the harness's supported document-rendering capability. Do not prescribe a specific parser or library.

## 3. Escalation criteria

Additional extraction is justified when:

- A specific parser failure or unresolved image reference is found.
- A source page contains a material visual object with no corresponding asset.
- The user explicitly asks for broader source-document visual extraction.
- A high-priority source package has a demonstrable visual-coverage gap.

Do not perform expensive whole-document page rendering merely because it is technically possible. First use existing parser outputs and coverage evidence.

## 4. Extraction outcomes

Record one of:

- `extracted` — a new image file was successfully created and registered.
- `already_present` — the visual object matches an existing canonical asset.
- `not_extractable` — the runtime cannot extract the object.
- `not_authorized` — extraction or destination write is not authorized.
- `not_attempted` — no extraction was justified or requested.
- `needs_review` — evidence of a gap exists but its resolution is uncertain.

A source-coverage gap must remain visible in the run report until resolved or explicitly accepted as a limitation.

## 5. Distinguish object placement from canonical asset

One canonical image may appear on multiple source pages or in multiple documents. Each placement/source occurrence is recorded separately. Extraction of a second occurrence does not automatically create a second canonical asset if the extracted bytes are exactly identical.

## 6. Boundary with downstream writing workflows

This progressive project-level process does not replace a downstream skill's own source-document ingestion or visual-completeness gate. If another workflow requires every page and every visual placement to be reconciled, it must perform that workflow independently.

Do not claim source-document visual completeness based solely on the project media catalog.
