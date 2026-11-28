# Optional Logo Insertion Workflow

## 1. Two-phase policy

Logo handling is deliberately separated from visual template extraction.

### Phase A — brand-neutral base (mandatory)

- Remove source logos and wordmarks.
- Preserve the logo slot's position, dimensions, aspect ratio, alignment, clear space, and neutral container.
- Use `[LOGO]` in the HTML.
- Complete structural, asset, visual, and content-neutrality QA.
- Deliver or stage the brand-neutral base before asking about logo insertion.

### Phase B — optional logo variant (requires explicit user approval)

After Phase A is complete, ask whether the user wants to replace the placeholder with a logo. If yes, identify the permitted source:

| Mode | Permitted logo source |
|---|---|
| PPTX Slides Mode | A candidate asset extracted from the PPTX, after user selects and authorizes it; or an image supplied by the user |
| PDF Slides Mode | An image supplied by the user only |

Do not claim to extract a PDF logo candidate. PDF image extraction may technically expose an image region, but this skill does not classify or offer it as a reusable logo candidate.

## 2. PPTX logo candidate discovery

Candidate discovery may inspect assets referenced by the presentation, layouts, and masters. A candidate may be considered only when there is evidence that it is the deck owner's logo, such as:

- repeated placement in a consistent logo slot across multiple slides;
- placement in a master/layout region intended for a deck identity;
- consistent dimensions and appearance across the deck;
- visual confirmation that it is a logo/wordmark rather than a partner, customer, portfolio-company, or chart entity mark.

Do not classify an asset as a logo based only on filename, dimensions, or the fact that it is referenced by a master. Present ambiguous candidates for user selection; do not silently choose one.

Keep candidate files in a temporary/staging location, not in the neutral base `assets/logos/` folder. A candidate is not permission to reuse it.

## 3. User-supplied logo

Accept a user-supplied standalone image in either mode. Preserve transparency, aspect ratio, and image quality. Do not redraw or recolor the logo unless requested. Fit it into the existing logo slot using contain-style sizing; do not stretch it.

## 4. Derivative output

When approved, create a separate derivative package, for example:

```text
visual_design_template_logo_variant/
├── visual_design_template.html
├── assets/
│   └── logos/
│       └── logo_001.png
└── logo_variant_manifest.json
```

The neutral baseline must remain unchanged. Record the chosen logo source, the user's approval, and the variant's relationship to the baseline. The logo variant must pass asset and rendering checks again.

## 5. If the user declines or does not respond

Deliver only the brand-neutral base. Do not treat silence as consent. Do not repeatedly ask if the user has already declined for this run.
