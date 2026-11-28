# Document Ingestion Adapter

> Defines document parsing and information acquisition rules for `vc-investment-assessment`.

## Mandatory parsing

Before substantive analysis, parse PDF / Word / PowerPoint / Excel / image-based project materials into structured content.

Do not directly inspect raw binary project documents with a generic text-file reader.

## Parser selection (unified)

Parsing must yield structured Markdown with page/section mapping, tables, and image/chart references. A clean text layer does not imply complete parsing — image/chart references must be preserved and traceable. Prefer a parser with visual capability (e.g. MinerU, PyMuPDF), using whatever parsing capability the harness already provides. If no such parser is available, fall back to native text extraction + OCR + per-page visual review, and record the actual parsing method used. Never treat a text layer as proof that a document has no images; mark missing critical information as undisclosed and request it — do not fabricate.

For long materials, preserve:

- Page / slide number.
- Headings.
- Tables.
- Chart / image references.
- Source locations.

## Visual fallback

If critical information is missing from extracted text:

1. Locate the target page / slide.
2. Render it to an image.
3. Use visual analysis.
4. If information remains unreadable, mark it as undisclosed.

Never infer a missing transaction term, customer number, financial figure, or ownership fact.

## IM lightweight header parsing

When used with the IM attachment adapter, parse the first few pages / slides first to identify:

- Company name.
- Core product / business.
- Document type.
- Broad industry.

This is only for routing and attachment grouping; it does not replace full parsing before investment analysis.
