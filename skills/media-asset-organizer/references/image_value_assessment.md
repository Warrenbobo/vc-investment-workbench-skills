# Image Value Assessment

## 1. Purpose

Assess how useful each visually analyzed asset may be for two distinct investment deliverables:

- IC Memo — analytical explanation, evidence presentation and traceable support.
- IC Deck — concise visual communication, argument explanation and slide presentation.

Do not combine the two assessments into one aggregate score.

## 2. Preconditions

A value score requires actual visual inspection and enough context to make a bounded assessment.

If vision analysis is blocked, the image is unreadable or relevant context is insufficient, leave the score `null` and use an appropriate status. Do not assign score 0 merely because the image has not been assessed.

## 3. IC Memo value rubric

| Score | Label | Guidance |
|---:|---|---|
| 0 | None | No meaningful contribution to investment analysis or memo evidence identified. |
| 1 | Low | Contextual, illustrative or supplementary material; limited direct analytical contribution. |
| 2 | Medium | Useful supporting evidence or explanation for a material analytical point. |
| 3 | High | Strong, specific evidence or a particularly useful visual explanation for a material investment question. |

Consider: relevance to D01–D17 questions, specificity, visible information, ability to support or explain a point, and source traceability.

## 4. IC Deck value rubric

| Score | Label | Guidance |
|---:|---|---|
| 0 | None | No meaningful slide use identified. |
| 1 | Low | May provide context or a small supporting visual, but has limited communication value. |
| 2 | Medium | Useful chart, diagram, screenshot or photograph that can support a slide argument. |
| 3 | High | Strong candidate for communicating a key point clearly and efficiently. |

Consider: visual clarity, standalone interpretability, information density, relevance to investment arguments and likely usefulness in a presentation. Do not assume a specific deck storyline or template unless one is supplied.

## 5. Required rationale

Each score must have a concise, image-specific rationale. Avoid generic statements such as "useful for presentation."

Good examples:

- Memo 3: "Shows the disclosed process sequence and the technical stages relevant to manufacturing feasibility; source page is identifiable."
- Deck 2: "A clear process diagram that can explain the production flow, although labels may require enlargement."

## 6. Separate quality attributes

Record separately:

- `readability`: high, medium, low, unreadable or unknown.
- `visual_quality`: high, medium, low or unknown.
- `reusability`: high, medium, low or unknown.
- `limitations`: concrete issues such as clipped labels, low resolution, missing units, ambiguous date, partial crop or unclear source context.

Do not use visual quality as a substitute for value. A low-resolution source chart may still have high Memo value if its evidence is important, while its readability limitation must remain explicit.

## 7. Evidence role

Use one of:

- `direct_evidence`
- `explanatory`
- `illustrative`
- `management_claim`
- `third_party_claim`
- `marketing_material`
- `decorative`
- `unknown`

This describes the apparent role of the image, not whether its contents are true.

## 8. Reliability boundary

The skill organizes and describes assets; it does not independently authenticate the source or verify the depicted facts. Preserve source identity, date, page and any visible caveat. A high Memo score does not mean the image is reliable, official, current or independently corroborated.

## 9. Assessment status

Use `completed`, `not_assessed` or `blocked` for each deliverable assessment.

- `completed`: score 0–3 and rationale are present.
- `not_assessed`: score is null because assessment was not performed or context is insufficient.
- `blocked`: score is null because a prerequisite such as vision analysis was unavailable.

Do not conflate `not_assessed` with score 0.
