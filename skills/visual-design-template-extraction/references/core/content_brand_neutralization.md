# Content and Brand Neutralization

## 1. Objective

Preserve reusable visual form while removing source-case content and source brand identity. A neutral visual template must not communicate that the source company, fund, client, product, or investment case is the intended downstream user.

## 2. Always remove or generalize

Remove or replace:

- company, fund, institution, project, product, and brand names;
- source logos, wordmarks, brand signatures, and identifiable brand lockups;
- case-specific headlines, claims, recommendations, investment conclusions, and quotations;
- real financial figures, valuations, operating metrics, forecasts, and dates;
- customer, supplier, partner, competitor, investor, and employee identities;
- factual relationships in ecosystem maps, org charts, process maps, and technical diagrams;
- product, factory, office, customer, team, or other case-identifying photographs;
- QR codes, URLs, contact details, legal notices, and proprietary footers unless they are explicitly generic and approved for reuse.

Use neutral placeholders such as `[SLIDE TITLE]`, `[SECTION TITLE]`, `[TARGET COMPANY]`, `[LOGO]`, `[BODY CONTENT]`, `[CHART AREA]`, `[TABLE AREA]`, `[IMAGE PLACEHOLDER]`, `[KEY TAKEAWAY]`, `[SOURCE NOTE]`, and `[PAGE NUMBER]`.

## 3. What may be retained

Retain only visual features that are reusable and do not carry source-case facts:

- global visual tokens (color, type, spacing, grid, effects);
- qualifying recurring layout archetypes;
- qualifying recurring abstract decorative elements;
- generic component frames and visual grammars;
- non-identifying neutral illustrations where permitted and reusable.

A source color palette may be retained as a visual reference, but must not be described as a required identity for the downstream target brand.

## 4. Logo and brand policy

The base template is always branding-neutral:

- replace the source logo with `[LOGO]`;
- preserve the logo slot's position, dimensions, aspect ratio, alignment, surrounding whitespace, and any neutral container treatment;
- do not embed a source logo in the base HTML or base assets;
- do not retain customer, partner, competitor, or portfolio-company marks from analytical content.

A PPTX may contain candidate logo assets. Candidate discovery is not permission to insert or reuse the asset. Keep candidates in a separate staging area and require explicit user selection and authorization after the neutral template passes QA.

PDF logo extraction is not supported as a simple candidate workflow. For PDF input, the user may provide a standalone logo image after the neutral template is complete. A user-supplied image can also be used for PPTX input.

See `logo_insertion_workflow.md` for the two-phase process.

## 5. Charts, tables, diagrams, and images

- Retain chart and table frames, axes, legend placement, label hierarchy, line weights, and visual styling where they form reusable components.
- Remove all actual values and case-specific labels.
- Do not add plausible sample data. Use empty placeholders or explicitly non-data-bearing marks.
- Retain generic diagram geometry only when it does not preserve source entities or factual relationships.
- Replace case-specific photographs and screenshots with `[IMAGE PLACEHOLDER]`.
- Do not use a source slide screenshot as a shortcut for reconstruction.

## 6. Copyright and permissions

A recurring visual asset is not automatically cleared for reuse. Prefer reconstruction using CSS/SVG where possible. Embed or copy a source asset only when the user has the right to reuse it or its reuse is otherwise appropriate. If permission is unclear, preserve a placeholder or reconstruct the generic visual pattern without copying the asset.

## 7. Neutrality QA

Search rendered HTML, source text, filenames, metadata, comments, and asset names for source identities, actual values, URLs, and brand marks. Inspect image assets visually; text scanning alone cannot detect a logo or case-specific image. Any allowed post-QA logo variant must remain separate from the neutral baseline and be clearly labeled as user-authorized.
