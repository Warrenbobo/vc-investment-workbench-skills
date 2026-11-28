---
name: visual-design-template-extraction
description: Use when 提取幻灯片可复用视觉设计——从 PPTX/幻灯片式 PDF 逆向配色、字体、版式原型、装饰元素，重建内容中立/品牌中立的 HTML 模板 + 本地 assets。只做视觉；不提取投资内容结构（走 ic-deck-template-extraction）。
---

# Visual Design Template Extraction

## Purpose

Reverse-engineer a slide deck's reusable visual language and reconstruct it as a **branding-neutral, content-neutral HTML template**. The skill supports two input modes:

- **PPTX Slides Mode** — inspect OOXML, including Slide → Layout → Master → Theme relationships, and cross-check the parsed design against actual rendering.
- **PDF Slides Mode** — inspect page geometry, text, vector drawings, embedded images, and rasterized pages; infer the visual system from rendered pages because PDF does not preserve PowerPoint master/layout inheritance semantics.

Both adapters must normalize their findings into one shared Visual Design Model before archetype synthesis and HTML reconstruction.

## Scope and non-goals

This skill extracts **how slides look and how recurring layouts are composed**. It does not extract investment arguments, section hierarchies, slide messages, evidence requirements, analytical frameworks, or a content template. It may inspect visible text only to distinguish placeholders and decorative elements from case-specific information that must be removed.

Logical layout archetypes (logical-expression patterns such as pyramid, funnel, 2×2, waterfall, issue tree) are pre-curated, cross-template logical-expression references, not sample-derived visual design. They are managed by `ic-deck-writing` (as `logical_layout_library.html`) and are out of scope for this skill's extraction and output — do not emit or overwrite them.

Do not run full Content Structure Extraction as a prerequisite. Do not silently invoke another skill. If the user requests both content and visual templates, the content workflow and this skill may be run independently and coordinated through the optional handoff described below.

## Mode routing

1. Confirm the input is a slide deck: `.pptx` → `pptx_slides`; slide-based `.pdf` → `pdf_slides`.
2. A PDF report with continuous document flow is not a slide deck. Ask for a slide-format source if the requested task is visual slide-template extraction.
3. If a user provides both PPTX and a PDF exported from that same deck, use PPTX as the structural source and PDF/rendering as a visual cross-check. Do not count the two representations as separate occurrences.
4. If a user provides multiple genuinely distinct decks, inventory each independently and reconcile shared versus deck-specific visual systems only when requested.
5. Explicit visual-only requests enter this skill directly. Explicit combined requests authorize both relevant workflows without a redundant visual opt-in. For a general IC template request, the content skill may finish and pass a handoff; visual extraction starts only after explicit user opt-in.

## Execution sequence

1. **Scope and consent** — identify source files, requested slide range, language for labels/placeholders, output location, and any explicit constraints. Confirm visual extraction authorization when this skill is reached through an optional handoff.
2. **Ingestion and coverage** — inventory all slides/pages, dimensions, hidden/blank pages where detectable, embedded assets, and parsing/rendering coverage. Record limitations.
3. **Format adapter** — execute the PPTX or PDF adapter. Preserve raw source references internally for traceability.
4. **Visual normalization** — map observations into the shared Visual Design Model: canvas, design tokens, elements, regions, assets, z-order, archetype candidates, and provenance.
5. **Global design system extraction** — infer palette, typography, spacing, grid, background, shared components, and visual effects from representative pages and recurring evidence.
6. **Archetype extraction** — identify recurring spatial compositions. A layout archetype is eligible only when it occurs on at least **two distinct source slides** and the slides are structurally similar in region arrangement and information hierarchy. One-off layouts are excluded.
7. **Decorative element extraction** — independently identify recurring non-informational motifs. A recurring decoration must have evidence of repetition on at least two distinct slides; it need not belong to a qualifying layout archetype.
8. **Neutralization and asset selection** — remove source case content and brand identity. Retain only reusable design assets that are decorative or generic structural components and that may appropriately be reused.
9. **Brand-neutral HTML reconstruction** — generate one main HTML file plus a local `assets/` directory. The base template always uses a `[LOGO]` placeholder.
10. **Render and QA** — render the source and reconstructed archetypes, compare representative pages, validate all relative asset paths, and report each QA status separately.
11. **Optional logo insertion** — only after the brand-neutral template has passed its applicable QA, ask whether the user wants a logo variant. PPTX may yield logo candidates for user confirmation; PDF does not support simple logo-candidate extraction. A user-supplied image is accepted in either mode.
12. **Delivery** — deliver the complete folder/package, including HTML, required assets, and a concise extraction/QA report. Preserve the brand-neutral base when creating any logo variant.

## Shared hard rules

- **Branding neutral by default.** Never embed a source company/institution logo, wordmark, or other source brand identity in the base template. Preserve the logo slot's geometry and use `[LOGO]`.
- **No case-content leakage.** Remove source company names, case-specific claims, actual data, customer/partner identities, quotations, financial values, and factual relationships.
- **Archetype threshold.** At least two distinct slides plus substantive structural similarity. Similar topic, color, or component alone is insufficient.
- **Decorations are independent.** Recurring abstract textures, geometric motifs, and non-factual illustrations can be shared across archetypes if repeated and reusable.
- **Default canvas.** Use 1920×1080 (16:9) as the default logical canvas. Preserve another common source slide ratio rather than stretching or cropping it; document the chosen logical dimensions and mapping.
- **Packaging.** One main HTML file, inline CSS, only necessary inline JavaScript, and local relative-path assets. No remote CSS, JS, fonts, images, CDN, or absolute machine-specific paths.
- **Ground truth.** The source deck's actual rendering is the visual ground truth. Parsed XML/PDF object data is evidence, not a substitute for rendered comparison.
- **No fabricated detail.** Mark uncertain properties as inferred/provisional. Never invent data to fill empty charts or tables.
- **No silent PASS.** If rendering or visual comparison was not performed, `VISUAL_PASS` is `NOT_RUN`.

## Required references

Read only the references needed for the selected mode, but always read the shared core and applicable QA documents.

### Shared core — required for both modes

- `references/core/visual_extraction_workflow.md`
- `references/core/visual_model.schema.json` (machine-readable normalized model contract)
- `references/core/design_system_extraction.md`
- `references/core/layout_archetype_extraction.md`
- `references/core/decorative_element_extraction.md`
- `references/core/content_brand_neutralization.md`
- `references/core/asset_management.md`
- `references/core/html_template_specification.md`
- `references/core/logo_insertion_workflow.md`

### PPTX Slides Mode

- `references/adapters/pptx_ooxml_extraction.md`
- `references/adapters/pptx_parsing_recipes.md`

### PDF Slides Mode

- `references/adapters/pdf_slide_extraction.md`

### QA — required before delivery

- `references/qa/visual_fidelity_validation.md`
- `references/qa/asset_validation.md`
- `references/qa/content_neutrality_validation.md`

## Output contract

Default output directory（默认落位于项目级模板目录 `<project_root>/templates/visual_design_template/`）：

```text
visual_design_template/
├── visual_design_template.html
├── assets/
│   ├── backgrounds/
│   ├── decorations/
│   ├── components/
│   └── images/
├── extraction_manifest.json
└── validation_report.md
```

Optional logo variant (only after explicit approval):

```text
visual_design_template_logo_variant/
├── visual_design_template.html
└── assets/...
```

The HTML is the single main document. Assets are separate local files referenced with relative paths. The manifest records source format, page count, canvas, extraction version, asset inventory, archetype IDs, internal source references, adapter limitations, logo status, and QA statuses. Do not expose sensitive source paths or unnecessary case-specific slide mapping in the visible template.

每次提取完成后，追问用户：「是否将新视觉模板设为默认模板？」若用户确认，用提取的 `visual_design_template.html` 覆盖 `<ic-deck-writing>/assets/templates/default_visual_template.html`，替换内置默认视觉模板；否则保留在 `<project_root>/templates/` 作为项目级模板。

## QA status vocabulary

Report these independently:

- `STRUCTURAL_PASS | FAIL`
- `ASSET_PASS | FAIL`
- `VISUAL_PASS | FAIL | NOT_RUN`
- `CONTENT_NEUTRALITY_PASS | FAIL`
- `ADAPTER_TRACEABILITY_PASS | FAIL | PARTIAL`

Overall status is `PASS` only when all applicable checks pass. If a mode-specific extraction limitation prevents a check, report `PARTIAL` or `NOT_RUN` with the reason; do not convert it to PASS.

## Optional cross-skill handoff

This skill is independently executable. When reached after an IC Content Extraction workflow:

- Accept the original source-file references and already answered user constraints.
- Do not require the content template or its section hierarchy as an input to visual extraction.
- Do not repeat questions already answered in the handoff.
- Independently inspect the source file for visual evidence and coverage.
- Keep visual authorization separate from logo insertion authorization.

A general template request defaults to content extraction first; after content QA, the content workflow asks whether to invoke this skill. Explicit `visual_only` and `combined` requests do not require that extra opt-in. A content-only request must not trigger this skill.
