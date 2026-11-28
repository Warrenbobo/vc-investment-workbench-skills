# Synthetic example — evidence, claim attribution and cross-validation

Everything below is fictional and used only to demonstrate provenance.

```yaml
- evidence_id: EV-001
  source_id: EXAMPLE-memo
  source_version: mock-v1
  location: {pdf_page: 9, section: Revenue}
  source_type: table
  claim_type: reported_fact
  fact_or_assertion: "Fictional revenue in FY2023 was 100 units"
  value: 100
  unit: synthetic currency units
  period: FY2023
  confidence_in_extraction: high
  used_by_claims: [CLM-001]
- evidence_id: EV-002
  source_id: EXAMPLE-memo
  source_version: mock-v1
  location: {pdf_page: 9, section: Revenue}
  source_type: table
  claim_type: reported_fact
  fact_or_assertion: "Fictional revenue in FY2024 was 120 units"
  value: 120
  unit: synthetic currency units
  period: FY2024
  confidence_in_extraction: high
  used_by_claims: [CLM-001]
```

Synthetic claim requiring cross-validation:

```yaml
claim_id: CLM-002
claim_text: "ExampleCo management says it is the leading supplier in a defined niche."
claim_origin: {actor: "company management", source_evidence_ids: [EV-003]}
claim_type: reported_opinion
scope: "defined niche / stated period"
validation:
  status: suggested
  other_source_evidence_ids: []
  source_independence: unknown
  consistency: not_assessed
  residual_uncertainties: []
cross_validation_suggestions:
  - other_source_type: "customer procurement perspectives and independent industry-expert interviews"
    purpose: "Corroborate the supplier's position and the scope of the claim"
    recommended_wording: "建议通过其他相对独立主体提供的客户采购情况及行业专家观点进行交叉验证。"
```

If the investment manager later says that customer and expert interviews have already been completed, record their results and source relationships as `user_reports_completed` or `partially_cross_validated`. Do not ask the manager to repeat those interviews. Independent subjective views can be cross-validation evidence, but should not be relabeled as official/objective fact.
