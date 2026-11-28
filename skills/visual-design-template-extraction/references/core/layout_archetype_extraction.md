# Layout Archetype Extraction

## 1. Purpose

Identify recurring spatial compositions that can be reconstructed as empty slide canvases. Archetypes are based on **layout geometry and visual information hierarchy**, not on slide title, subject matter, or color alone.

## 2. Mandatory recurrence threshold

A layout archetype is eligible only when:

1. It appears on at least **two distinct source slides**; and
2. Those slides have substantively similar spatial composition and information hierarchy.

One-off layouts are always excluded, even when visually distinctive, expensive to produce, or common in other decks. Do not invent a second occurrence by counting the PPTX and its exported PDF as separate slides.

The recurrence threshold is a minimum, not an automatic clustering rule. Two slides with the same number of boxes are not necessarily the same archetype.

## 3. Structural similarity dimensions

Compare at least:

- number and purpose of major regions;
- relative position and dimensions of regions;
- title/header and body placement;
- column or panel relationships;
- reading order and visual hierarchy;
- relationship between text, chart, image, table, and callout areas;
- shared component arrangement;
- footer, page-number, and source-note placement.

Minor changes in wording, values, chart labels, or component content do not create a new archetype. A material change in region arrangement, relative proportions, or reading hierarchy does.

### Cluster decisions

- Same composition with different content: merge into one archetype.
- Same composition with small, repeatable variants: one archetype with documented variants.
- Similar topic but materially different composition: separate candidates.
- Uncertain similarity: conservatively split or exclude; record uncertainty.
- One occurrence only: exclude.

## 4. Typical page families are not exemptions

Cover pages, chapter dividers, content pages, appendix pages, and closing pages may each form archetypes, but only when the two-slide recurrence and structural-similarity criteria are met. A single cover and a single content page do not create a qualifying archetype merely because both are standard slide roles.

## 5. Archetype record

Each accepted archetype must contain:

```yaml
archetype_id: VD-001
name: Two-column analytical layout
occurrence_count: 4
source_slide_refs: [S003, S005, S009, S012]
composition:
  canvas: "16:9"
  regions:
    - id: R1
      role: title
      bbox: [0.05, 0.04, 0.90, 0.12]
    - id: R2
      role: primary-content
      bbox: [0.05, 0.20, 0.43, 0.68]
    - id: R3
      role: supporting-visual
      bbox: [0.52, 0.20, 0.43, 0.68]
hierarchy:
  - slide-title
  - primary-content
  - supporting-evidence
  - source-note
components: [CMP-HEADER-001, CMP-CARD-001, CMP-FOOTER-001]
decorative_tokens: [DEC-001]
variants:
  - variant_id: V1
    condition: "right region uses chart instead of image"
    source_slide_refs: [S009]
```

Coordinates in the record are normalized fractions of the logical canvas (`x`, `y`, `width`, `height`). Internal source references are for traceability and must not leak into visible template content.

## 6. Stable identifiers

- Archetypes: `VD-001`, `VD-002`, ...
- Variants: `VD-001-V1`, ...
- Regions: `VD-001-R1`, ...

IDs must be unique within the output package and stable across revisions when the archetype identity remains materially unchanged. Do not renumber unrelated archetypes merely because another one is added.

## 7. Archetype QA

Check that:

- every accepted archetype has at least two distinct source slides;
- structural similarity is explained, not inferred from a shared topic;
- one-off layouts are excluded;
- duplicate archetypes have not been created for content-only differences;
- materially different region relationships have not been collapsed;
- all source slides are accounted for as assigned, excluded, or unresolved;
- each archetype has a neutral name and empty content slots.

## 8. Zero-archetype outcome

Zero qualifying archetypes is a valid result. Report `zero_qualifying_archetypes` and explain why candidates failed the recurrence or similarity threshold. The workflow may still deliver a global design system, reusable shared components, and independently recurring decorative assets. Never lower the threshold to force an archetype into the output.
