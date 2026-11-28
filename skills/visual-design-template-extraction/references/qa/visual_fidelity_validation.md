# Visual Fidelity Validation

## 1. Status definition

`VISUAL_PASS` is allowed only after the reconstructed HTML has been rendered and compared with the source deck's actual rendering. Code inspection alone cannot establish visual fidelity.

Use:

- `PASS` — required representative comparisons completed and material discrepancies resolved;
- `FAIL` — material discrepancies remain or the template does not preserve the observed visual system;
- `NOT_RUN` — no valid rendered comparison was completed;
- `PARTIAL` — only a subset could be compared; explain the exact scope.

### HTML render method (when no interactive browser is available)

Render the reconstructed HTML with headless Chromium via Playwright, rather than relying on an in-app browser tool:

- **One-time prerequisite:** install Chromium (`npx playwright install chromium`); a custom install location can be set with `PLAYWRIGHT_BROWSERS_PATH`.
- Render the reconstructed HTML to per-slide PNGs with a small Playwright script (headless launch → `goto` the local `file://` template → `locator('.slide').screenshot()`).
- Compare the PNGs against rendered source pages with the vision tool.

If the in-app browser-automation tool reports the browser missing, render directly with Playwright instead of marking `VISUAL_PASS` as `NOT_RUN`.

## 2. Comparison coverage

At minimum:

- render the full source deck or review a complete rendered contact sheet;
- inspect all pages for recurring structures;
- compare at least one representative source slide for every accepted archetype;
- compare every materially distinct layout family that contributes to the extracted global system;
- inspect each recurring decorative asset in context;
- inspect the reconstructed template at a comparable aspect ratio and scale.

If there are many variants, sample a representative slide for each variant that materially changes composition. Do not use one representative slide to validate multiple structurally different archetypes.

## 3. Comparison dimensions

Check:

1. canvas ratio and safe area;
2. major region count, position, and proportions;
3. title, body, evidence, and footer hierarchy;
4. typography family/fallback, size, weight, line height, and alignment;
5. colors, gradients, opacity, and contrast;
6. margins, spacing, grid, and alignment;
7. image crop, masks, and placement;
8. borders, radius, shadows, and effects;
9. background textures and recurring decorations;
10. z-order, overlap, and clipping;
11. placeholder placement and logo slot geometry;
12. absence of source case content.

## 4. Difference log

For each material issue, record:

| Field | Description |
|---|---|
| `archetype_id` | affected archetype or shared component |
| `source_slide_ref` | internal reference to representative slide |
| `dimension` | geometry, typography, color, asset, etc. |
| `observed_source` | what the rendered source shows |
| `template_before` | current template behavior |
| `correction` | adjustment applied |
| `status` | resolved / accepted approximation / unresolved |

Do not claim exact pixel parity if the source renderer and browser use different fonts or rendering engines. State reasonable visual fidelity and disclose substitutions.

## 5. Adapter-specific checks

### PPTX

- Cross-check Master/Layout inheritance assumptions against actual rendered pages.
- Confirm full-slide overrides and slide-local drawings are represented.
- Verify actual font rendering and text wrapping.
- Confirm image and transparency behavior.

### PDF

- Confirm text/vector extraction against rasterized pages.
- Verify CropBox, rotation, and page geometry.
- Check OCR or raster-inferred typography and region boundaries.
- Disclose any flattened structures that could not be recovered as editable elements.

## 6. Final report

The report must state source render method, HTML render method, number of source pages inspected, number of archetypes compared, representative slide coverage, unresolved differences, and `VISUAL_PASS` status.
