# Visual asset extraction, review and provenance catalog

## Purpose and hard gate

The source memo's visual content is part of the evidence set. Text extraction alone is insufficient. Every source page must be visually reviewed; every detected embedded image or meaningful visual object must receive an `IMG-NNN` ID, a local extracted image/crop, a vision review and an explicit disposition. A clean PDF text layer does not waive this requirement.

## Required extraction sequence

1. **Markdown conversion:** Convert the PDF to Markdown per the unified parser-selection rule (see memo_ingestion_and_coverage.md), preserving figure outputs/references and page mapping.
2. **Native object extraction:** Extract embedded raster images and image placements from the original PDF/Word document. For PDF, native image-object extraction (for example, when PyMuPDF is available, enumerate `page.get_images(full=True)` and extract each referenced object with `extract_image(xref)`) is required; do not stop at `get_text()`. Native raster enumeration is not exhaustive for vector drawings or page-composed charts, so continue to page-render review.
3. **Page-render review:** Render every source page and inspect it visually to detect vector diagrams, charts, shapes, screenshots or visual objects that are not represented by native raster-image extraction or the Markdown converter's figure output. Save a readable page crop when the visual object is not separately extractable.
4. **Reconciliation:** Compare the Markdown converter's figures, native object inventory and page-render review. Deduplicate only when the same visual placement is demonstrably the same object; if the same source image appears on multiple pages, record each placement/page occurrence so page-level coverage remains complete.
5. **Stable registration:** Allocate `IMG-001`, `IMG-002`, ... in source reading order. Extract each item to a safe local path such as `assets/images/img-001.png`.
6. **Vision review:** Inspect every image individually. Record visible labels, numbers, chart axes, legend, relationships, text, context, legibility and caveats. Do not infer unreadable labels.
7. **Disposition:** Assign `use_as_is`, `recreate_from_source`, `not_used` or `needs_review`. A `not_used` item needs a short reason; `needs_review` blocks ingestion completion until resolved or explicitly recorded as unreadable after review with a limitation.
8. **Working Markdown:** Append the human-readable inventory to the very end of the normalized memo Markdown. Maintain the JSON manifest as the machine-readable source of truth.
9. **Validation:** Run `python scripts/validate_visual_asset_catalog.py path/to/visual_asset_manifest.json --root path/to/working-directory` before closing Stage 2.

## Required manifest schema

The manifest must include:

- `schema_version`, `source_id`, `source_version`, `source_page_count`, `visual_inventory_complete`.
- `inventory_methods`, including `native_object_extraction`, `page_render_visual_review` and at least one Markdown-conversion method (e.g. `mineru`).
- `pages`: exactly one entry for every source PDF page, including pages with zero visual objects; each entry has `pdf_page`, `visual_items_detected`, `asset_ids` and `review_status`.
- `assets`: one entry per detected visual placement with `image_id`, `pdf_page`, `object_index`, `asset_path`, `asset_type`, `description`, `visible_text`, `evidence_ids`, `review_status`, `disposition` and `limitations`.

Allowed page `review_status`: `reviewed`. Allowed asset `review_status`: `reviewed` or `unreadable_after_review`. The latter requires a specific limitation/reason and must not be treated as readable evidence. `needs_manual_review` and `not_reviewed` are not completion states.

The validator checks unique IDs, page coverage, page-to-asset count reconciliation, status values, safe relative paths and (when `--root` is supplied) asset-file existence. Every visual object must be accounted for exactly once per page placement.

## Branding and original-source image use during IC Deck Generation

Assume the approved IC Deck template is branding-neutral. This IC Deck Generation skill does **not** inherit branding restrictions from the separate Template Extraction skill. If an original source image is material to the investment argument or provides important context, it may be used **as-is**, including target-company logos, institutional logos, brand names, branded chart marks or other visual identity elements. Do not exclude, remove, obscure, recolor, crop away or replace branding solely because it appears in the source image.

Use the original image as an image-only local asset in the final `assets/` directory (or embed it in the HTML when appropriate), and preserve source document/page provenance. Crop/resize only for layout when no meaningful label, context or branding is misleadingly removed. Respect applicable rights and user-provided usage constraints; this rule does not authorize external image search or unrelated third-party assets.

## Required working Markdown appendix

Append this section at the **very end** of normalized memo Markdown, after all original extracted text and prior appendices. If processing is rerun, replace the generated appendix rather than duplicating it.

```markdown
## Extracted Visual Assets (Agent Inventory)

| Asset ID | PDF page | Type | Description | Visible text/data | Suggested slide/topic | Disposition | Local asset path | Review status / caveat |
|---|---:|---|---|---|---|---|---|---|
| IMG-001 | 14 | chart | ... | ... | ... | use_as_is | assets/images/img-001.png | reviewed; ... |
```

## Exit gate

All source pages have been visually reviewed; all detected visual placements have unique IDs and extracted local assets; each asset has an individual vision review and disposition; the manifest counts reconcile; the Markdown appendix is at the end; and the manifest validator passes. Only then may Stage 2 be marked complete. A visual asset may remain unused in the final deck, but it may not remain undiscovered, unregistered or silently omitted from ingestion.
