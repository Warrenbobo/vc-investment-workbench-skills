# PDF Slides Adapter

## 1. Purpose and limitation

Extract visual design from a PDF whose pages are slides. PDF preserves rendered page appearance and may preserve text, fonts, vector drawings, and embedded images, but it does **not** preserve PowerPoint's Master / Layout inheritance semantics. The adapter therefore infers recurring design structures from page objects and rendered appearance.

A continuous report PDF is outside this adapter's scope. Confirm that the source is slide-based using page dimensions, aspect ratios, page sequence, and representative page inspection.

## 2. PDF types

Classify each page or the deck as one of:

- `vector_text_rich`: selectable text and vector drawings are available;
- `mixed`: selectable text plus raster images and/or complex flattened regions;
- `rasterized`: pages are primarily full-page images or scans;
- `hybrid`: different page families have materially different representation types.

A deck can contain mixed page types. Record page-level coverage rather than assigning one simplistic quality label to the entire PDF.

## 3. Ingestion and page geometry

1. Verify the PDF opens and record page count.
2. Extract each page's MediaBox and CropBox (or library-equivalent visible page rectangle).
3. Record page width, height, rotation, and aspect ratio.
4. Detect blank pages and pages with unusually different dimensions.
5. Render a complete contact sheet for visual sequence review.
6. Record encryption, malformed pages, missing fonts, unsupported content, and extraction failures.

Do not assume that all pages share the first page's dimensions. Do not silently crop content outside the visible page box.

## 4. Text extraction

Where available, extract:

- text spans and reading order;
- bounding boxes;
- font name and size;
- bold/italic flags where exposed;
- fill color and opacity where exposed;
- text direction, rotation, alignment, and line spacing where available.

Text extraction order may differ from visual reading order. Use bounding boxes and rendered inspection to reconstruct the visible hierarchy. Do not infer the exact source font if the PDF uses a subsetted or embedded font whose family cannot be resolved reliably; mark it uncertain and use a disclosed fallback in HTML.

## 5. Vector drawing extraction

Inspect PDF drawing objects and paths for:

- rectangles, lines, curves, polygons, and other paths;
- fill and stroke colors;
- stroke width, dash patterns, joins, and caps;
- opacity/alpha and blend behavior where available;
- bounding boxes and drawing order.

Normalize path coordinates into the page's visible coordinate system. Apply page rotation and CropBox offsets correctly. Complex clipping paths, transparency groups, patterns, gradients, or blend modes may require raster inspection or approximation; document material deviations.

## 6. Image extraction

Extract embedded images with their placement, dimensions, masks, and transparency where available. Distinguish:

- recurring decorative/background images;
- generic component images;
- case-specific photographs/screenshots;
- chart or diagram raster regions;
- full-page raster scans.

A single extracted image may be reused on several pages; count its actual page occurrences. Do not infer a logo candidate or offer a PDF-derived logo for insertion. The post-template logo workflow for PDF accepts only a standalone image supplied by the user.

## 7. Rasterization and visual analysis

Render every page to a consistent review resolution, and render selected pages at higher resolution for detailed measurement. Use the rendered pages to:

- verify text and vector extraction;
- identify background textures and subtle gradients;
- inspect image crops, overlays, shadows, and z-order;
- determine reading order and layout regions;
- identify recurring archetypes and decorative motifs;
- detect content leakage in reconstructed pages.

Rendering is mandatory, not optional — vector and text extraction alone has two blind spots that only pixel sampling covers:

- **Raster-embedded motifs.** Semi-circles, arcs, silhouettes, and other recurring artwork are often flattened into embedded images; vector extraction sees only the image bbox, not the motif inside. Sample rendered pixels (e.g., scan for a signature color) before classifying an image as informational vs decorative.
- **Thin micro-elements.** Title bars, corner squares, and thin rules are a few pixels wide and disappear under area-based drawing filters. Do not filter drawings by minimum area; query thin strokes/fills separately and confirm title/margin/corner zones by pixel sampling.

For rasterized pages, OCR can provide text candidates and bounding boxes, but OCR is not a reliable source for exact typography or vector geometry. Use visual inference and report the lower reconstruction confidence.

## 8. Scanned and flattened PDF pages

When a page is a scan or flattened image:

1. Render the page at sufficient resolution.
2. Apply OCR only where text recovery materially helps.
3. Use visual analysis to identify regions, hierarchy, shapes, and repeated motifs.
4. Reconstruct geometry approximately using normalized coordinates.
5. Mark typography, opacity, and layer relationships as inferred unless directly supported.
6. Avoid claiming exact source font or original vector recovery.

Do not use OCR output as if it were the original editable text layer. Do not create fabricated text to fill unreadable regions.

## 9. Logo handling

PDF mode always uses `[LOGO]` in the neutral base. Do not crop a visible logo from a PDF page and present it as an extracted candidate. Once the neutral template has passed QA, the user may provide a standalone logo image for a separately authorized logo variant.

## 10. Normalize to shared visual model

For each page, emit normalized observations for:

- page/canvas dimensions and rotation;
- text spans and text boxes;
- vector paths and shapes;
- image references and bounding boxes;
- drawing order where available;
- major visual regions;
- design tokens and recurring components;
- archetype candidates and decorative candidates;
- provenance and confidence.

Use normalized page coordinates (`0..1`) as the adapter's stable intermediate representation. Convert to the shared logical canvas during reconstruction.

## 11. Limitations to disclose

Potential limitations include:

- scanned/flattened pages;
- missing or subsetted fonts;
- OCR uncertainty;
- unsupported vector features or clipping;
- flattened chart/table structures;
- image masks or transparency not fully reconstructed;
- ambiguous reading order;
- page rotation or CropBox complications;
- lack of native master/layout information.

If a feature cannot be recovered from PDF, do not imply that it was. Use the rendered appearance as evidence and report the inferred approximation.
