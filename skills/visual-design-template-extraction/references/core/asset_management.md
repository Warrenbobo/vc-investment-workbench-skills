# Visual Asset Management

## 1. Objective

Manage images, SVGs, and other reusable visual assets as local files referenced by the single main HTML document. Avoid both extremes: embedding every large asset as Base64 and leaving the template dependent on arbitrary external files.

## 2. Package structure

```text
visual_design_template/
├── visual_design_template.html
├── assets/
│   ├── backgrounds/
│   ├── decorations/
│   ├── components/
│   ├── images/
│   └── logos/                 # only in an approved logo variant
├── extraction_manifest.json
└── validation_report.md
```

Create only folders that are needed. Keep file names stable, descriptive, and neutral. Do not use source company or project names in asset filenames.

## 3. Asset classes

| Class | Examples | Default treatment |
|---|---|---|
| Background | recurring textures, gradients, abstract backgrounds | retain/reconstruct if recurring and reusable |
| Decoration | abstract illustration, geometric motif | retain/reconstruct if recurring and non-informational |
| Component | generic icon, chart ornament, reusable frame | retain if generic and reusable |
| Content | product photo, case diagram, company screenshot | remove or replace with placeholder |
| Logo candidate | source deck-owner logo found in PPTX | quarantine in staging; never include in neutral base |
| User logo | image explicitly supplied and approved by user | include only in a derivative logo variant |
| Orphan | unreferenced or unexplained media | do not include unless independently verified as reusable |

## 4. Extraction and deduplication

- Resolve assets through source relationships, not filename assumptions.
- Deduplicate identical binary assets using a content hash.
- Do not assume files with the same basename or stem are duplicates.
- Preserve the asset's transparency and aspect ratio.
- Record crop, mask, scaling, opacity, and placement as part of the referencing component when these are applied by the source slide.
- Inspect transparent PNGs using alpha-channel statistics before visual interpretation. Very low-alpha pixels may appear differently in image analysis tools.
- Do not use average color alone to characterize low-contrast backgrounds; combine pixel analysis with visual inspection.

## 5. Relative paths

Every local asset reference in HTML must be relative to the HTML file's directory, for example:

```html
<img src="assets/backgrounds/bg_001.png" alt="">
```

Never use:

- `C:\...`, `/Users/...`, `/mnt/data/...`, or another machine-specific absolute path;
- `file://` URLs;
- remote `http://` or `https://` images;
- external CSS, JS, or font URLs.

Data URIs may be used for small, genuinely inline vector assets when they materially simplify the file, but they are not a substitute for storing large images in `assets/`.

## 6. Image format and optimization

- Preserve original quality when fidelity depends on it.
- Prefer SVG for simple scalable geometry and icons.
- Prefer PNG for transparency and sharp interface-like artwork.
- Prefer JPEG/WebP for photographic assets when allowed and supported by the intended offline browser.
- Avoid lossy conversion of logos or fine-line decorative assets.
- Optimize large assets without changing visible composition or transparency.

## 7. Manifest

Every included asset should be recorded:

```json
{
  "asset_id": "AST-001",
  "path": "assets/backgrounds/bg_001.svg",
  "class": "background",
  "source_refs": ["S001", "S003", "S006"],
  "reconstruction": "extracted-and-cleaned",
  "sha256": "...",
  "license_or_permission": "user-provided-source; reuse not independently verified",
  "included_in_neutral_base": true
}
```

Do not claim that a source asset is licensed merely because it was supplied by the user. If permission is unknown, note it and prefer reconstruction or a placeholder.

## 8. Logo candidate staging

PPTX logo candidates must be kept outside the neutral deliverable until the user approves a specific candidate. Candidate records should include source relationship, source part, slide/layout/master references, dimensions, transparency, and a preview if available. Do not infer that every image on a master/layout is a logo. PDF mode does not perform simple logo candidate extraction.
