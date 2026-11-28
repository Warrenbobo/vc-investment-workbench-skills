# Memo ingestion and long-source coverage

## Input transformation

1. Confirm the original format and record source ID, file version and checksum where possible. Word and PDF are supported. Convert Word → PDF if necessary to preserve stable printed-page vs PDF-page provenance.
2. **Parser selection (unified).** Parsing must yield structured Markdown with page/section mapping, tables, and image/chart references. A clean text layer does not imply complete parsing — image/chart references must be preserved and traceable. Prefer a parser with visual capability (e.g. MinerU, PyMuPDF), using whatever parsing capability the harness already provides. If no such parser is available, fall back to native text extraction + OCR + per-page visual review, and record the actual parsing method used. Never treat a text layer as proof that a document has no images; mark missing critical information as undisclosed and request it — do not fabricate.
3. Keep the original file available for spot checks. Preserve tables and figure references as structured Markdown/asset links when recoverable. Annotate which page/section each chunk came from. Distinguish PDF page index from page numbers printed in the document.
4. **Visual ingestion is mandatory, not optional.** In addition to the Markdown converter's figure outputs, enumerate native embedded image objects from the source document (for PDF, use native object extraction; for example, PyMuPDF `get_images()` / `extract_image()` where available) and render/review every source page to detect charts, diagrams, screenshots, vector graphics or figures not represented in the text layer. Extract every detected visual placement to a local image asset, assign a stable `IMG-NNN` ID, and record its source page. Do not rely on `get_text()` or a clean text layer as proof that the document contains no images.
5. Use vision to inspect every extracted visual individually. Capture a neutral description, legible labels/numbers, context, evidence relevance and limitations. If unreadable, record `unreadable_after_review` and the reason; never infer illegible content.
6. Reconcile the number of visual objects detected and registered on every source page. Pages with zero visuals still need an explicit page-review record. Maintain a machine-readable `visual_asset_manifest.json` and append the human-readable visual inventory to the very end of the normalized Markdown. Run `scripts/validate_visual_asset_catalog.py` before marking ingestion complete.
7. If parsed text loses tables or critical visual labels, inspect the original page/image instead of guessing missing figures. Do not fabricate extracted pages.

## Long-document coverage

Segment by real chapter/section boundaries, not an arbitrary number of tokens when possible. Process 30-, 100-, or 200+-page memos in batches. Carry short overlap at chunk edges and deduplicate repeated headers, footers and tables. Never treat chunk boundaries as new IC sections. Track appendices and footnotes; evidence can reside there even if no corresponding main-body claim exists.

### Coverage ledger schema

| Field | Definition |
|---|---|
| `source_id`, `source_version` | Stable identity, may include checksum |
| `page_range` | PDF page index and printed page label when known |
| `chapter_or_topic` | Document organizational context |
| `content_type` | text / table / chart / image / appendix |
| `extraction_status` | `processed`, `verified`, `uncertain`, `unreadable`, `skipped` |
| `issue` | Precise extraction failure or ambiguity |
| `evidence_ids` | Related evidence records |

Do not label coverage complete until every source page is represented (including appendix pages and intentionally skipped blank pages), every page has a visual-review status, all detected visual placements have `IMG-NNN` IDs and extracted assets, and substantive uncertainty is reviewed. `unreadable` is **not** evidence that a business field is absent. Keep interim Markdown/ledger in a private workspace, not in the delivered slide folder unless explicitly requested.

## Exit gate — Visual Asset Completeness Gate

Ingestion is **not complete** until all of the following are true:

- Every source page (including appendices) is represented in the page-coverage ledger and has a visual review record, even if it contains zero visual objects.
- Markdown conversion is complete and source-addressable Markdown exists.
- Native embedded-object extraction and page-render visual review have been performed in addition to text extraction.
- Every detected embedded image/figure/chart/diagram/screenshot has a stable `IMG-NNN` ID, local extracted image/crop, source page, description, vision-review status and explicit disposition.
- Per-page detected counts reconcile with the IDs in the visual manifest; no image is silently dropped.
- The machine-readable manifest passes `scripts/validate_visual_asset_catalog.py`; the human-readable inventory appendix is present at the end of working Markdown.
- Unreadable assets are recorded as `unreadable_after_review` with a reason and are carried into the information-gap report.

A text-only extraction, even when the PDF has a clean text layer, is a hard ingestion failure. If a visual object cannot be extracted or reviewed, record the exact blocker and do not claim complete ingestion.
