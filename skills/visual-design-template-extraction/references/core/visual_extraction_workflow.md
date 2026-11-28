# Shared Visual Extraction Workflow

## 1. Purpose and governing principle

The shared workflow converts format-specific observations into a reusable visual system. The first source of truth is the source slides' **actual rendered appearance**. PPTX OOXML and PDF object models explain how an element may have been constructed; rendering confirms what a viewer actually sees.

The workflow is not an analytical-content extraction process. It may inspect text, logos, charts, photographs, and diagrams only to determine what must be neutralized, what is a generic component, and what is genuinely decorative.

## 2. Input routing

Use exactly one adapter mode per source representation:

- `pptx_slides`: native PowerPoint package, including OOXML relationships and inheritance.
- `pdf_slides`: PDF whose pages are slides, whether vector-rich, text-based, or rasterized.

A PDF containing continuous report pages is not automatically `pdf_slides`. Confirm the visual page structure from page samples and page distribution. If it is a report, ask for a slide-format source or explain the scope limitation.

When both a PPTX and its exported PDF are supplied, treat them as two representations of one deck. Use PPTX as the structural source and PDF as a rendering cross-check where useful; do not inflate occurrence counts by counting the same slide twice.

When multiple distinct decks are supplied, inventory each deck independently. Do not merge their design systems unless the user asks for a consolidated template or a comparative visual analysis.

## 3. User intent and authorization

Classify the request:

| Intent | Route |
|---|---|
| Visual template / visual design only | Run this skill directly |
| Content structure only | Do not run this skill |
| Explicit content + visual | Run content and visual workflows independently; no redundant opt-in |
| General IC template request without visual scope | Content workflow first; ask after content QA whether to add visual extraction |

Visual extraction authorization does not authorize logo insertion. Logo insertion is a separate post-QA decision.

Do not ask for information already supplied. Ask only when an unresolved choice materially affects the output, such as the slide range, ambiguous source identity, or whether multiple distinct decks should be consolidated.

## 4. Coverage inventory

Before extraction, create an internal inventory containing:

- source file identifier and format;
- total slide/page count;
- slide order and hidden/blank pages where detectable;
- page dimensions and aspect ratios;
- parser and renderer coverage;
- missing, unreadable, corrupted, or unsupported parts;
- whether the source contains selectable text, vector objects, embedded images, or flattened page images;
- source version relationship when duplicate representations are supplied.

Every slide must be accounted for as inspected, excluded with a reason, or not accessible. Do not claim complete coverage if only representative slides were inspected. Representative sampling is acceptable for detailed measurement only after the complete deck has been inventoried and visually scanned.

## 5. Normalized Visual Design Model

Both adapters must produce observations that can be represented in the following shared model. The model may be stored as JSON/YAML internally; it is not required as a separate user deliverable unless useful.

```yaml
source:
  source_id: SRC-001
  format: pptx | pdf
  slide_count: 0
  render_ground_truth: available | partial | unavailable
canvas:
  width: 1920
  height: 1080
  aspect_ratio: "16:9"
  source_dimensions: {}
  coordinate_mapping: {}
design_tokens:
  colors: []
  typography: []
  spacing: []
  grid: []
  effects: []
slides:
  - slide_ref: S001
    dimensions: {}
    regions: []
    elements: []
    assets: []
    inherited_layout_ref: null
    z_order: []
archetype_candidates: []
decorative_candidates: []
asset_registry: []
provenance: []
limitations: []
```

### Required observation properties

Each extracted visual element should carry, where available:

- `element_id` — stable internal identifier;
- `element_type` — text, shape, image, vector, background, placeholder, group, chart-frame, table-frame, etc.;
- `bbox` — normalized x/y/width/height;
- `z_index` or drawing order;
- `style` — fill, stroke, opacity, font, alignment, radius, shadow, etc.;
- `asset_ref` — local extraction asset identifier if applicable;
- `source_ref` — source slide and source object locator;
- `confidence` — observed, inferred, or uncertain.

Do not fabricate absent values. Preserve unknown values as `null` or mark them `inferred` with an explanation.

## 6. Extraction phases

### Phase A — inspect the complete deck

Create a contact sheet or equivalent overview, inspect the entire sequence, and identify recurring visual systems. Do not infer a whole-deck design from the cover alone.

### Phase B — extract global design system

Measure recurring colors, typography, spacing, grid, backgrounds, shared components, and effects. Distinguish deck-wide tokens from one-off content styling.

### Phase C — identify layout archetypes

Cluster by spatial composition and visual hierarchy, not by subject matter or slide title. Apply the minimum two-slide threshold and structural similarity test in `layout_archetype_extraction.md`.

### Phase D — identify recurring decorations

Independently cluster non-informational motifs under `decorative_element_extraction.md`.

### Phase E — classify and neutralize content

Apply `content_brand_neutralization.md`. When an element's informational/decorative status is uncertain, treat it as informational and remove its case-specific content.

### Phase F — manage assets

Apply `asset_management.md`. Preserve only assets that are reusable, permitted, and necessary to reproduce the visual system. Keep source-logo candidates in a separate staging area until the optional logo decision.

### Phase G — reconstruct

Follow `html_template_specification.md`. Use the 1920×1080 logical canvas for 16:9 by default; preserve other common ratios without distortion.

### Phase H — validate

Run structural and asset validators, perform rendered visual comparison, inspect neutrality, and report adapter traceability. See the QA references.

## 7. Confidence and uncertainty

Classify findings:

- `observed`: directly supported by parsed source properties or repeated visible evidence;
- `inferred`: deduced from repeated rendering or visual pattern where source properties are unavailable;
- `uncertain`: evidence is insufficient or conflicting.

Do not promote uncertain findings into mandatory design tokens. Disclose unresolved font substitutions, flattened images, uncertain opacity, hidden/unsupported slide content, and rendering differences.

## 8. Handoff from content extraction

If this skill is invoked after `ic-deck-template-extraction`:

- accept the original source file references and the user's already answered constraints;
- treat `visual_authorized` as the authorization gate for visual extraction;
- do not use the content template as a substitute for source inspection;
- do not require a section tree, slide messages, or evidence requirements;
- do not repeat the visual opt-in question if the user explicitly requested both;
- ask about logo insertion only after the neutral template has passed its applicable QA.

A concise handoff object may include `source_files`, `source_format`, `requested_outputs`, `output_language`, `visual_authorized`, `source_slide_scope`, `user_constraints`, and `canvas_preference`. `logo_insertion_authorized` must default to `false`.
