# Recurring Decorative Element Extraction

## 1. Purpose

Identify non-informational visual motifs that recur across the source deck and can be reused independently of layout archetypes.

## 2. Eligible motifs

Examples include:

- background textures, gradients, grids, dots, subtle patterns, and abstract circuit motifs;
- abstract, non-factual technology illustrations (for example, generic nodes, waves, networks, or chip-like glow motifs);
- geometric decorations such as polygons, diagonal bands, circles, corner marks, and decorative lines;
- repeated non-informational visual motifs such as hexagons, waves, or node patterns.

A recurring decoration may vary slightly in position, scale, or color and still represent the same motif if its visual identity remains recognizable.

## 3. Recurrence threshold

A decorative element is eligible when it appears on at least **two distinct source slides** and is recognizably the same motif. This rule is independent of layout-archetype recurrence. Do not count duplicate PPTX/PDF representations of one slide as separate occurrences.

A motif that appears once is excluded from the reusable template, even if it is visually attractive. It may be noted as a one-off source element in internal QA, but must not be carried into the reusable asset package.

## 4. Decorative versus informational classification

| Source element | Treatment |
|---|---|
| Repeated abstract circuit background | Retain or reconstruct the motif |
| Repeated geometric corner mark | Retain |
| Repeated non-factual technology illustration | Retain or generalize without factual claims |
| Actual technical architecture / process diagram | Remove source facts; retain only a generic frame if reusable |
| Product, factory, customer, or team photograph | Replace with neutral image placeholder |
| Customer/partner ecosystem map | Remove entities and factual relationships; optionally retain generic layout |
| Chart with actual data | Remove data; retain generic chart frame and visual grammar |
| One-off decorative illustration | Exclude |

If an element's decorative status is unclear, treat it as informational. Remove its case-specific content and retain only a generic layout if that layout is independently reusable.

## 5. Reconstruction preference

Use the least lossy and most maintainable method:

1. CSS for simple patterns, gradients, and geometric primitives;
2. inline SVG for scalable, simple vector motifs;
3. local image asset for complex recurring raster or vector artwork that cannot be faithfully reconstructed;
4. never use an entire source slide screenshot as a decorative background.

Do not flatten an editable geometric motif into a raster image without a reason. Conversely, do not approximate a complex recurring image with a crude CSS effect if that materially harms visual fidelity.

## 6. Decoration record

```yaml
decoration_id: DEC-001
type: background_texture
name: subtle radial node grid
occurrence_count: 8
source_slide_refs: [S001, S002, S004, S006]
asset_path: assets/backgrounds/bg_001.svg
reconstruction_method: inline-svg
scope: global
confidence: high
```

Record source references internally. Do not expose case-specific slide maps in the visible template.
