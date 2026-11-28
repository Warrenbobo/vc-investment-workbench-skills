# Canonical slide specification (semantic source of truth)

## Slide object

Use equivalent JSON/YAML/internal structures; field names below define the contract.

```yaml
slide_id: SL-009
position: 9
page_type: content # cover|contents|section_divider|content|backup|appendix|closing
section: "[template-derived first-level section]"
subsection: "[template-derived second-level section or null]"
source_template_page_ids: [S8]
page_change: {type: split, rationale: "Separate investment terms from exit-path analysis"}
title: "[source-grounded, evidence-bounded title]"
subtitle: null
core_message: "[what the evidence supports and why it matters to the investment decision]"
secondary_arguments: []
content_blocks:
  - type: text | data_table | chart | diagram | image
    claim_ids: []
    evidence_ids: []
    calculation_ids: []
    asset_ids: []
    exact_text_or_data: null
visual_recommendation:
  format: "[exhibit/layout]"
  hierarchy: "[claim > proof > caveat/attribution > citations]"
source_citations: []
linked_template_requirement_ids: []
sufficiency_status: supported | narrowly_supported | unresolved | structural
cross_validation_suggestions: []
risks_or_caveats: []
transition: {from_previous: "...", to_next: "..."}
```

## Rules

- `slide_id` is stable across reorderings; `position` may change. Structural cover/contents/divider/closing pages need not assert investment facts.
- Each slide must specify first-level section and second-level subsection where applicable.
- Titles must be conclusion-led but bounded by the evidence. Separate a principal claim from its caveat or verification status.
- For financial values, include source IDs/pages, units, currency, period and calculation IDs. Derived figures link to `CALC-NNN`.
- Each chart/table block specifies exact source-derived data, axis/category labels, units, footnotes and intended takeaway. Every factual image points to `IMG-NNN` and an allowed transformation.
- For material attributed claims, identify claim origin and cross-validation state/suggestions. Phrase future work as “建议通过…进行交叉验证”; do not presume the investment manager has not completed offline diligence.
- Layout instructions specify semantic hierarchy, not rigid HTML coordinates. `frontend-slides` owns detailed rendering.
- Do not pass unresolved substantive factual claims to rendering as validated. Structural pages use `structural` status.
- Link each slide to `REQ-NNN`, `CLM-NNN`, `EV-NNN` and `CALC-NNN` records.

## Investment and exit page semantics

Where the template combines both concepts, create distinct slide objects if needed:

- `投资方案`: invest/no-invest recommendation, proposed amount, pre-/post-money valuation, post-money ownership, fund/entity, transaction structure and protective terms/rights.
- `退出方案`: exit routes, timing/holding period, comparable exit/valuation anchors and source-supported return assumptions.

Do not let an IPO route substitute for the investment terms. Carry every applicable template requirement into one of the resulting slides or record the reason it is omitted.

## Approval package

The user-facing Pagination Design Document is the readable approval artifact. The canonical JSON is its machine-readable companion. Under the default path, record the exact document version and SHA-256 plus explicit user approval. Under explicit waiver, record `approval.status: explicitly_skipped` and the exact waiver instruction; never fabricate approval fields.
