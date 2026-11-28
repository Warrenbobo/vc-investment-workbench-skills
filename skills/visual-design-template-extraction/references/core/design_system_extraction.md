# Global Design System Extraction

## 1. Objective

Extract the recurring visual language that makes the source deck feel like one coherent presentation. Separate reusable deck-level rules from styling that belongs only to a particular chart, photograph, or case-specific page.

## 2. Extraction dimensions

| Dimension | Inspect | Normalize into |
|---|---|---|
| Canvas | page size, aspect ratio, safe area | logical width/height, aspect ratio |
| Background | base color, gradients, textures, recurring images | background tokens and reusable assets |
| Color | dominant, secondary, accent, neutral, semantic colors | named CSS variables with evidence |
| Typography | families, sizes, weights, line height, tracking | type scale and font stacks |
| Grid | margins, columns, gutters, alignment axes | grid and region rules |
| Spacing | repeated gaps, padding, offsets | spacing scale |
| Components | headers, footers, cards, callouts, dividers, page numbers | shared component specifications |
| Effects | border, radius, shadow, opacity, blur | effect tokens |
| Data visuals | chart/table frame, label style, legend, axis, gridline | generic chart/table visual rules |
| Image treatment | crop, mask, border, radius, overlay, caption | image-frame rules |

## 3. Evidence hierarchy

Use evidence in this order:

1. Actual rendered slide appearance.
2. Repeated properties across multiple slides/layouts.
3. Native source properties (PPTX OOXML or PDF objects).
4. Single-slide observations.
5. Heuristic inference.

A theme color or master font is not automatically the visible style. A slide or layout may override it. Conversely, a visible recurring style may be embedded in a raster image and not represented in native text/shape properties.

## 4. Token extraction rules

### Colors

- Record exact values when available and visually confirmed.
- Distinguish background, text, accent, divider, surface, and semantic colors.
- Record alpha/opacity independently from color.
- Do not average a textured background into a misleading single color.
- If a source theme token is overridden on most slides, report the rendered recurring value as the primary token and the theme value as source metadata.

### Typography

- Extract actual run/shape fonts where available; do not rely on theme fallback alone.
- Record family, weight, size, line height, letter spacing, alignment, and text-box insets separately.
- If the font is unavailable or cannot be embedded with permission, use a compatible system fallback and disclose the substitution.
- Do not infer exact font identity from visual appearance alone; mark it inferred.

### Geometry and spacing

- Normalize all element boxes to the selected logical canvas.
- Preserve relative position, proportions, safe areas, alignment, and z-order.
- Use consistent units in the model. Prefer normalized coordinates or logical canvas pixels; do not mix raw EMU, PDF points, inches, and CSS pixels without explicit conversion metadata.

### Components

Extract recurring component rules rather than case-specific contents. Examples include a title strip, page number, footer line, card shell, image frame, chart container, source note, and takeaway callout.

### Data visualization styling

Retain visual grammar such as axis treatment, gridlines, series colors, legend placement, label hierarchy, and table row styling. Remove actual values, labels, and case-specific claims. Empty charts must not contain invented data that could be mistaken for source facts.

## 5. Global versus local classification

Classify each property as one of:

- `global`: repeated across the deck or inherited consistently;
- `archetype_specific`: repeated within a particular layout family;
- `component_specific`: repeated only within a shared component;
- `slide_specific`: one-off and not generalized;
- `uncertain`: insufficient evidence.

Only the first three normally become reusable design tokens. Slide-specific properties should be excluded unless they are necessary to preserve a qualifying archetype's composition.

## 6. Output record

```yaml
design_token:
  token_id: TOK-COLOR-001
  category: color
  name: accent-primary
  value: "#315D83"
  scope: global
  origin_status: observed
  evidence:
    slide_refs: [S002, S004, S006]
  confidence: high
  notes: "Visible accent used in recurring title and chart elements."
```

The visual template is a reference for visual reuse, not a mandatory brand standard for the downstream target company. Do not describe source colors, fonts, or motifs as requirements for a new company's brand identity.
