# visual-design-template-extraction

Portable Agent Skill for extracting reusable slide visual systems from PPTX and slide-based PDF files.

## Modes

- `pptx_slides`: OOXML-aware extraction, including Master / Layout / Theme analysis.
- `pdf_slides`: PDF page, text, vector, image, and raster analysis.

Both modes use a shared visual model (see `references/core/visual_model.schema.json`) and produce a branding-neutral HTML template plus local relative-path assets.

## Quick start

1. Read `SKILL.md`.
2. Read the shared core references listed there.
3. Read the adapter reference for the input mode.
4. Execute the workflow and record extraction coverage.
5. Build `visual_design_template.html` and its `assets/` folder.
6. Run `python scripts/validate_visual_template.py <path-to-html>`.
7. Run the appropriate adapter inventory helper when useful:
   - `python scripts/inspect_pptx_ooxml.py <file.pptx> --out <report.json>`
   - `python scripts/inspect_pdf_slides.py <file.pdf> --out <report.json>` (requires PyMuPDF / `pymupdf`).
8. Complete visual comparison and publish `validation_report.md`.

## Packaging rule

The deliverable is one main HTML file with inline CSS and local relative-path assets. Do not use remote resources or absolute machine paths. The default template is branding-neutral and uses a `[LOGO]` placeholder. Logo insertion is a separate, explicitly authorized derivative step.

## Dependencies

- Core PPTX inspection helper: Python standard library only.
- PDF inspection helper: optional `pymupdf` package.
- Rendering: use an available PowerPoint-compatible renderer (for example Microsoft PowerPoint or LibreOffice) and a browser renderer. Tool availability must be checked at runtime; do not assume a fixed OS path.

See `CHANGELOG.md` and `revision_manifest.md` for package scope and migration provenance.
