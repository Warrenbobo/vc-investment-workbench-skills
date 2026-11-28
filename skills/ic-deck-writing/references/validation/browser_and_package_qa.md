# Browser, visual and single-HTML quality gates

## Static output validation (mandatory)

1. Before rendering, verify source ingestion with `scripts/validate_visual_asset_catalog.py` against the machine-readable visual manifest; a text-only extraction or incomplete visual inventory is a blocker. After rendering, run `scripts/validate_single_html.py` with both the canonical design spec and the current installed `frontend-slides/viewport-base.css`. Both inputs are required.
2. Confirm the final directory contains exactly one code file, `presentation.html`, and optionally `assets/` containing image files only. No sidecar code, additional HTML, build files or manifest.
3. Confirm HTML/CSS/JavaScript are inline. Verify the **entire exact source text** of installed `viewport-base.css` appears verbatim inside an inline `<style>` block. Do not normalize whitespace or accept a rewritten semantic equivalent. Verify project theme colors use `:root` custom-property overrides rather than edits to the base CSS.
4. Confirm metadata: spec version, spec SHA-256, status, slide count, rendered slide-content fingerprint and viewport CSS SHA-256. If status is `approved`, the approved-spec legacy aliases may exist and must match. If status is `explicitly_skipped`, approved aliases must be absent and the canonical spec must include the exact waiver instruction.
5. Check safe relative image references under `assets/`; reject traversal, symlinks, remote scripts, remote factual images, external stylesheets, tracking and common network-capable APIs. This is heuristic, not proof of no egress.
6. Confirm stable slide IDs/order/count and content fingerprint.

## Browser checks (required for production release)

- Open the final `presentation.html` through the supported local preview flow. Verify first/middle/last navigation, keyboard controls and touch/swipe if enabled.
- Render at 1920×1080 and 1280×720, plus a narrow/phone viewport. The stage must remain fixed 16:9 and scale uniformly without responsive content reflow.
- Inspect screenshots of **every** slide, focusing on dense tables, charts, references, legends, footnotes, image labels and long Chinese text. No clipped elements, overflow, overlaps or illegibly tiny critical labels.
- Verify source images, chart/table values, citations, reveal/animation and reduced-motion behavior.
- For confidential decks, use a browser sandbox with outbound network denied. Static regex checks cannot prove arbitrary JavaScript never accesses the network.

## Common layout-defect checklist

During per-slide screenshot review, actively check for three recurring layout defects and their typical fixes:

- `height:100%` inside a flex column can push trailing content (e.g. 待验证/gap boxes) off the bottom of the stage. Prefer `height:auto` or explicit flex allocation; re-test after any reflow.
- `object-fit:cover` on a portrait or mixed-ratio image crops critical content (faces, captions, award text). Switch to `contain` (accept minor letterboxing) when the subject must stay intact.
- A half-width tilde `~` (U+007E) renders top-aligned in Chinese fonts and reads as a malformed symbol; use full-width `～` (U+FF5E).

Overflow root-cause patterns to resolve rather than shrink text:

- Vertical stacking of KPI/callout cards fills a column and pushes a trailing callout out of the stage → reflow cards horizontally (e.g. three KPI cards in one row).
- A callout squeezed inside a split column overflows the bottom → move it out of the split or compress the cards above; verify the page number no longer overlaps it.

## Regression checks for investment-writing rules

Run the writing QA against the current target deck and test at least:

- Chapter divider pages have chapter number/name and scope summary; count is reconciled against template baseline.
- Investment proposal and exit proposal are separate decision objects with their respective fields.
- Cover subtitle uses a supported positioning/service/differentiator pattern when appropriate.
- Claim and caveat are separate; governance facts and mechanisms are layered.
- Multi-region slides use semantic subheadings/separation.
- Reader-visible references do not expose internal slide IDs.
- Acronyms are expanded on first use; currency units are consistent; metaphors are professionalized.
- Experience is explicitly mapped to current technical challenges.
- Material superlative claims are attributed and use cross-validation suggestions; user-reported offline verification is incorporated.
- Natural-person nationality or foreign-residency-right status is not used to infer company enterprise nature; the company/person records are separate and no standalone capital-source field is created.
- Relative material dates are source-anchored to absolute years/periods; ambiguous connectors are removed without inventing causality.
- Source-disclosed key quantitative thresholds remain explicit in the headline or adjacent card rather than being reduced to qualitative adjectives.
- Every source-page visual is registered and individually reviewed; source images containing logos may be used as-is when material, with provenance retained.

## Blocker and recovery

Missing HTML/spec/CSS, non-exact base CSS, false/missing spec status metadata, wrong slide count/order, navigation failure, broken critical assets, content/spec mismatch, unreadable citations, ownership category errors or known unsupported investment claims are blockers. If browser QA is unavailable, report `NOT RUN`; do not claim visual validation passed.
