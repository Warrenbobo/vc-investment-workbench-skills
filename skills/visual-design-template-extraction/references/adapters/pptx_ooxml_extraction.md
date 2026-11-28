# PPTX Slides Adapter — OOXML, Master, Layout, and Theme Extraction

## 1. Ground-truth principle

A `.pptx` is an OOXML ZIP package. Parse its parts and relationships to understand how design elements are authored and inherited, but treat the presentation as opened in a PowerPoint-compatible application as the visual ground truth. OOXML inspection alone is not sufficient to claim visual fidelity.

Use Python standard-library `zipfile`, `xml.etree.ElementTree`, `posixpath`, and related modules for package inspection. Do not rely on `python-pptx` for the master/layout inheritance analysis; its high-level abstraction may hide the OOXML relationships required by this adapter. A renderer such as Microsoft PowerPoint or LibreOffice may be used for visual ground truth. Check runtime availability rather than assuming a fixed path.

## 2. Adapter output

The adapter must produce:

- slide inventory in presentation order;
- slide → layout → master → theme relationship map;
- layout usage frequency and orphan layout list;
- master/layout design-bearing element inventory;
- per-slide inherited-placeholder and self-drawn-element inventory;
- master effectiveness assessment with evidence;
- shape geometry, style, text-style, z-order, and asset references;
- media classification: `master_system`, `content`, `shared`, `orphan`, and `logo_candidate` (candidate classification requires visual confirmation);
- source render coverage and unresolved limitations;
- normalized observations for the shared Visual Design Model.

## 3. PPTX package map

| Package part | Typical content |
|---|---|
| `ppt/presentation.xml` | slide order and presentation settings |
| `ppt/_rels/presentation.xml.rels` | presentation → slide/master/theme relationships |
| `ppt/slides/slideN.xml` | slide shapes, pictures, groups, placeholders, text |
| `ppt/slides/_rels/slideN.xml.rels` | slide → layout and media relationships |
| `ppt/slideLayouts/slideLayoutN.xml` | layout shapes, placeholders, background and assets |
| `ppt/slideLayouts/_rels/slideLayoutN.xml.rels` | layout → master and media relationships |
| `ppt/slideMasters/slideMasterN.xml` | master shapes, placeholders, color mapping, text styles |
| `ppt/slideMasters/_rels/slideMasterN.xml.rels` | master → layouts and theme relationships |
| `ppt/theme/themeN.xml` | color scheme and font scheme |
| `ppt/media/*` | embedded media |
| `ppt/notesSlides/*` | notes (not automatically part of the visual template) |

Do not assume a single master, a fixed number of layouts, or contiguous numbering. Discover parts from package names and relationships.

## 4. Phase 0 — package and scope inventory

1. Verify the file is a readable ZIP package and contains expected OOXML parts.
2. Parse `ppt/presentation.xml` and its relationships to establish slide order. Do not rely solely on filenames such as `slide1.xml`, `slide2.xml`; relationship IDs and presentation order are authoritative.
3. Record hidden slides when indicated by presentation metadata. Include or exclude them according to the user's scope; do not silently mix hidden slides into the visible deck.
4. Inventory every layout, master, theme, media part, and relationship.
5. Identify unsupported, malformed, external, or missing relationships.
6. If a PPTX and its exported PDF are both supplied, link corresponding pages as one source slide each.

## 5. Phase 0-pre — Master / Layout effectiveness assessment

The question is not whether the package contains a master (normally it does); the question is whether master/layout design materially contributes to the slides' visible rendering.

### 5.1 Trace inheritance

For every slide:

`slideN.xml` → `slideN.xml.rels` (`slideLayout`) → `slideLayoutN.xml` → `slideLayoutN.xml.rels` (`slideMaster`) → `slideMasterN.xml` → related theme.

Resolve every relationship target relative to the source part using package URI rules. Do not use hard-coded layout numbering or naive string concatenation.

### 5.2 Detect design-bearing master/layout content

Inspect master and layout shape trees, background definitions, and relationships. Design-bearing signals include:

- pictures or media-backed shapes;
- non-placeholder custom shapes and groups;
- non-default fills, lines, effects, or background fills;
- logos, decorative marks, bars, frames, and other recurring elements;
- custom typography or text styles that are actually inherited;
- theme-linked colors/fonts that appear in rendered slides.

Default title/body/date/footer/slide-number placeholders alone do not prove a visual design system is carried by the master.

### 5.3 Inspect slide-level inheritance and overrides

For each slide, inspect:

- placeholder shapes (`p:ph`) and their types/indices;
- slide-local shapes, pictures, and groups;
- slide-level background overrides;
- full-canvas or near-full-canvas pictures that may cover layout backgrounds;
- custom slide-local text/shape formatting;
- `showMasterSp` and related visibility behavior where present;
- whether the slide is substantially self-drawn.

A slide containing a placeholder is evidence of placeholder inheritance, not proof that every master design element is visible. Conversely, a slide can inherit master graphics without having many obvious placeholders.

### 5.4 Status vocabulary

Report one of:

- `effective`: design-bearing master/layout elements are visibly inherited on the relevant slide families;
- `partially_effective`: inheritance is visible for only some layouts or slide families, while others are self-drawn or override it;
- `ineffective`: master/layout design is absent, hidden, overridden, or not materially visible in the deck's rendered pages;
- `indeterminate`: relationships, rendering, or source evidence are insufficient to make a reliable decision.

The status must be supported by a per-layout/per-slide evidence summary. Never infer effectiveness from `p:ph` count alone.

## 6. Layout usage and orphan layouts

For every layout, record:

- layout part and relationship identity;
- referenced master;
- slides using it;
- usage count;
- design-bearing elements and media;
- whether it is an orphan (zero slide references).

An orphan layout is not automatically part of the reusable template. It may be noted for audit, but should not generate a visible archetype unless the user explicitly asks to inspect unused layouts.

## 7. Placeholder versus self-drawn elements

A shape with a `p:ph` element is a placeholder candidate whose position/style/content may be inherited or overridden. A shape without `p:ph` is generally slide- or layout-authored content. However:

- placeholder style can be overridden at slide level;
- placeholders can inherit geometry and style from layouts/masters;
- some visible master graphics are inherited without appearing as local slide shapes;
- grouped shapes and graphic frames need separate handling.

Record source part, placeholder type/index, geometry source, and whether slide-level overrides exist. Do not treat every non-placeholder shape as reusable design: it may be case content.

## 8. Design tokens and geometry

### 8.1 Theme and actual shape formatting

Extract theme `clrScheme` and `fontScheme`, but inspect actual shape/run formatting because layouts and slides may override theme values. Record scheme colors and resolved RGB values where possible. Include alpha/opacity transformations and theme color modifiers.

### 8.2 Coordinates

PowerPoint geometry is generally expressed in EMUs. Convert with:

- `1 inch = 914400 EMU`
- `1 inch = 144 logical px` for a 1920 px-wide 13.333-inch 16:9 canvas.

Prefer normalizing against the actual slide size from `ppt/presentation.xml` (`p:sldSz`) rather than assuming all decks are 13.333 × 7.5 inches. For a 16:9 source, map to 1920×1080. For other ratios, preserve the ratio and choose a consistent logical canvas.

### 8.3 Fills, lines, opacity, and effects

Inspect solid fills, scheme colors, gradients, pattern fills, no-fill, line properties, alpha, shadow, glow, and other effects where supported. An alpha value of 100000 means fully opaque. Preserve unknown or unsupported effects as provisional and verify by rendering.

### 8.4 Typography and alignment

Inspect actual run and shape properties, including Latin and East Asian font declarations where present, size, bold, italic, color, paragraph alignment, body anchor, margins/insets, line spacing, and text fitting. Theme fonts are fallback evidence, not a guaranteed rendered font. Missing alignment properties must remain unspecified until render comparison; do not assume an XML default matches PowerPoint's visible behavior.

## 9. Z-order and grouped objects

Within a shape tree, document order generally represents back-to-front drawing order. Preserve group transforms, nested shapes, clipping, and relationships where possible. A full-slide background picture may be behind overlay shapes; do not flatten the entire stack unless required and justified.

## 10. Media classification

Classify embedded media using relationship references and resolved package targets:

- `master_system`: referenced by master/layout and not by slide content;
- `content`: referenced by slides only;
- `shared`: referenced by both master/layout and slides;
- `orphan`: present in `ppt/media/` but not referenced by inspected package relationships;
- `logo_candidate`: a provisional semantic classification requiring visual confirmation; it is orthogonal to the preceding usage classes.

Do not classify by filename stem. Different files such as `image2.png` and `image2.tiff` may be duplicates or variants; inspect the actual relationship target and binary content. Do not treat every master/layout image as a logo. Use `logo_insertion_workflow.md` for candidate handling.

## 11. Render cross-check

1. Render the full source deck with an available PowerPoint-compatible renderer.
2. Inspect a contact sheet of all pages.
3. Select at least one representative source slide per qualifying archetype and per materially distinct layout family.
4. Render the reconstructed HTML canvas at the same aspect ratio and comparable scale.
5. Compare position, proportions, typography, colors, opacity, image crops, background motifs, z-order, and missing elements.
6. Record differences and corrections. If the renderer fails or a slide cannot be rendered, mark the visual check partial or not run and explain the fallback.

Use actual Office rendering as preferred ground truth. LibreOffice is an acceptable practical renderer but may differ from PowerPoint in fonts, text wrapping, unsupported effects, and certain transitions. Disclose such differences.

## 12. Limitations and safeguards

- Macros, embedded OLE objects, 3D models, SmartArt, charts with complex external data, and unsupported media may need raster/render inspection.
- Do not execute macros or active content from the source file.
- Do not extract or redistribute embedded fonts without appropriate permission.
- Treat external relationships as untrusted; do not fetch external resources automatically.
- Do not use a source screenshot as a shortcut for a reusable slide canvas.
- Treat notes and hidden slides according to user scope; they may contain sensitive information not visible in the deck.
