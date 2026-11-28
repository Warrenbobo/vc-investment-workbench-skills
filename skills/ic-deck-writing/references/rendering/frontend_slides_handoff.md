# Contract with the separately installed frontend-slides skill

## Preflight

1. Locate the installed `frontend-slides` skill and read its current `SKILL.md`, `html-template.md`, `viewport-base.css` and `animation-patterns.md`. Read only further design files required by its current instructions. Never assume a historical checkout is current.
2. Confirm the writing skill has either (a) an explicitly approved Pagination Design Document version/hash, or (b) an explicit user waiver recorded as `approval.status: explicitly_skipped`. A pending review blocks rendering.
3. Resolve language, density, confidentiality and asset permissions. The renderer must not request a competing investment outline or run its generic content-discovery workflow in place of the approved plan.
4. Temporary style previews remain intermediate working files. Only final `presentation.html` and optional image-only `assets/` are deliverables.
5. Assume the approved template is branding-neutral. Do not import branding prohibitions from Template Extraction into this generation task. Approved source images that carry investment evidence may be used as-is, including logos and brand marks; do not remove or obscure them solely due to branding.

## Rendering handoff fields

```yaml
handoff:
  project_id: "[safe id]"
  spec_version: "v1.0"
  spec_sha256: "[canonical spec JSON SHA-256]"
  spec_status: approved | explicitly_skipped
  pagination_design: {version: "v1.0 or null", sha256: "hash or null"}
  waiver_instruction: "[exact user wording only when explicitly_skipped]"
  language: "zh-CN"
  audience: "Investment committee"
  density: "reading-first"
  canvas: "1920x1080 fixed stage; uniform scaling"
  viewport_base_css: "copy exact current installed file verbatim into inline style block"
  no_external_investment_facts: true
  offline_and_confidential: true
  content_lock: "titles, claims, figures, units, dates, risk framing, chart series, attribution and citations"
  slides: "canonical page objects, exact text/data, source refs and layout hints"
  assets: "approved memo-derived images, asset IDs, allowed transformations and paths"
  output_contract: "one presentation.html with inline CSS/JS; optional assets/ images only"
```

## Responsibilities and fixed-stage requirements

`frontend-slides` owns visual style, typography, composition, animation, HTML/CSS/JavaScript and navigation. It must produce one self-contained HTML file. The complete current `viewport-base.css` must be copied **verbatim** into an inline `<style>` block. Do not rewrite selectors, substitute project variable names, normalize the source, remove comments or otherwise alter the file. Put theme colors in project-level `:root` custom-property declarations; do not edit the base CSS. Record the source CSS SHA-256 in the final HTML metadata.

Preserve the fixed 1920×1080 stage, uniform scaling, `.slide` active/visible behavior, keyboard/touch navigation and reduced-motion support. Do not reflow slide content for phone viewports.

Renderer may choose visual hierarchy, spacing, neutral decoration, chart rendering and animation. It must not change investment claims, source values, units, dates, risk framing, attribution or citations, or conduct external investment research. If content overflows, redesign or return an exception; do not silently delete or rewrite facts.

No separate CSS, JS, per-slide HTML or sidecar manifest may be emitted. Optional `assets/` contains image files only. Prefer embedded data URIs when practical; if relative images remain, use safe `assets/...` paths. Source evidence images may retain logos and brand marks as-is; do not strip or replace them merely to preserve template neutrality.

## Confidentiality precedence

No external research, remote factual images, remote scripts, telemetry, forms, fetch, beacons or other network-capable behavior. Confidentiality/offline constraints override renderer style defaults requiring remote fonts/styles. Use locally available/licensed fonts embedded in HTML when available; otherwise disclose the tradeoff. Static regex checks are not proof of zero egress; use a network-restricted browser sandbox for confidential production QA.

## Return contract

Renderer returns final HTML path, slide IDs/order/count, local image assets and visual issues. The writing skill must then run the **mandatory** finalizer and static validator, supplying the exact installed `viewport-base.css` path. If the CSS is not present verbatim, finalization must fail. If the renderer is unavailable, report the dependency as blocked; do not substitute a home-grown renderer or falsely claim invocation.
