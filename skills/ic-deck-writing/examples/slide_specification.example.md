# Synthetic example — canonical slide object

```yaml
slide_id: SL-003
position: 3
page_type: content
section: Financials
subsection: Revenue trend
title: Fictional revenue increased between FY2023 and FY2024
subtitle: Synthetic units
core_message: Supplied synthetic data shows higher FY2024 revenue.
secondary_arguments:
  - Compare the two reported periods.
  - Do not extrapolate a forecast.
content_blocks:
  - type: chart
    exact_text_or_data:
      categories: [FY2023, FY2024]
      values: [100, 120]
      unit: synthetic currency units
    claim_ids: [CLM-001]
    evidence_ids: [EV-001, EV-002]
    calculation_ids: [CALC-001]
    asset_ids: []
visual_recommendation:
  format: two-column bar chart
  hierarchy: "title > bars and difference > caveat > source"
source_citations:
  - "Source: EXAMPLE memo, PDF p. 9; growth calculated from reported data"
linked_template_requirement_ids: [REQ-002]
sufficiency_status: supported
cross_validation_suggestions: []
risks_or_caveats: ["Synthetic example; no external facts"]
transition: {from_previous: "Overview", to_next: "Financial quality and forecast analysis"}
```

Once approved, claims, numbers, units, dates, risk framing and citations are content-locked for the renderer. Generic design choices remain flexible.
