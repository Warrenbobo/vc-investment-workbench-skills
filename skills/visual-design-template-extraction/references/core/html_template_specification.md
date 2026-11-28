# HTML Visual Template Specification

## 1. Deliverable

Produce one main HTML5 file named `visual_design_template.html` plus a local `assets/` directory for required images and other external visual assets. The HTML must open offline in a modern browser when the complete output folder is kept intact.

## 2. Canvas and aspect ratio

- Default logical canvas: **1920 × 1080**, aspect ratio 16:9.
- Preserve a different common source ratio (for example 4:3) rather than stretching or cropping it into 16:9.
- If the source has a non-standard/custom size, preserve its ratio and record the mapping used.
- Use a consistent logical canvas for all archetypes from the same deck.
- The outer preview page may scale the slide responsively, but the slide's internal coordinate relationships must remain stable.
- Do not confuse preview width with logical canvas dimensions.

Example:

```css
:root {
  --slide-width: 1920px;
  --slide-height: 1080px;
  --slide-ratio: 16 / 9;
}
.slide-canvas {
  position: relative;
  width: min(100%, 1280px);
  aspect-ratio: var(--slide-ratio);
  overflow: hidden;
}
```

For a 4:3 deck, use a corresponding logical canvas such as 1440×1080 or another exact ratio-preserving mapping; document the choice.

## 3. HTML/CSS/JS rules

- CSS must be inline in one or more `<style>` blocks.
- JavaScript is optional. If needed, inline it and restrict it to local navigation, index toggles, or simple presentation behavior.
- No external stylesheets, scripts, CDN, remote images, remote fonts, or network dependencies.
- Images and substantial SVG/raster assets should be local files referenced with relative paths.
- Do not reference absolute local paths.
- Do not rely on a build step or package manager to view the output.
- Use semantic, maintainable class names and CSS variables for extracted design tokens.

## 4. Suggested HTML structure

1. Document metadata: source format, canvas dimensions, extraction version, logo status, QA status.
2. Design token declarations in `:root`.
3. Optional template index/navigation outside slide canvases.
4. Shared components: header/footer, logo slot, card, chart/table frame, image frame, callout, source note.
5. One empty canvas for each qualifying archetype.
6. Visible labels outside the canvas identifying each archetype.

## 5. Archetype canvas requirements

Every archetype canvas must have:

- a unique `VD-NNN` ID;
- a neutral, content-independent name;
- source recurrence count of at least two distinct slides;
- a structurally grounded region layout;
- neutral placeholders rather than source text or data;
- the `[LOGO]` placeholder wherever the source layout contains a logo slot;
- references to local assets only;
- internal provenance metadata that does not expose source case content.

Example:

```html
<section class="slide-canvas" id="VD-001"
         data-archetype-id="VD-001"
         data-occurrence-count="3"
         data-logo-treatment="placeholder">
  <header class="slide-header">
    <h1>[SLIDE TITLE]</h1>
    <div class="logo-slot">[LOGO]</div>
  </header>
  <main class="two-column-layout">
    <section class="content-region">[CONTENT AREA]</section>
    <section class="visual-region">[CHART / IMAGE AREA]</section>
  </main>
  <footer>[SOURCE NOTE] <span>[PAGE NUMBER]</span></footer>
</section>
```

## 6. Placeholder policy

Allowed neutral placeholders include:

- `[SLIDE TITLE]`
- `[SECTION TITLE]`
- `[TARGET COMPANY]`
- `[LOGO]`
- `[BODY CONTENT]`
- `[ARGUMENT AREA]`
- `[CHART AREA]`
- `[TABLE AREA]`
- `[IMAGE PLACEHOLDER]`
- `[KEY TAKEAWAY]`
- `[SOURCE NOTE]`
- `[PAGE NUMBER]`

Do not retain actual source company names, case headlines, financial values, chart data, customer identities, quotations, conclusions, or factual relationships. Empty charts must not contain plausible fabricated data.

## 7. Asset path rules

All local assets must be referenced relative to `visual_design_template.html`, e.g. `assets/decorations/decor_001.svg`. A folder with missing or unresolved referenced assets is an incomplete deliverable. See `asset_management.md` and `references/qa/asset_validation.md`.

## 8. Branding and logo

The neutral base always uses `[LOGO]`. The base HTML must not embed a source logo. If the user approves a logo after QA, create a separate derivative HTML/package and preserve the neutral base unchanged. See `logo_insertion_workflow.md`.

## 9. Accessibility and responsive preview

- Provide meaningful `alt` text for informative assets; use empty alt text for purely decorative images.
- Ensure the preview page can scale down without changing the slide's aspect ratio.
- Keep archetype labels and navigation outside the slide canvas so they do not alter source composition.
- Do not claim the template is an editable slide deck; it is an HTML visual reference/reconstruction.
