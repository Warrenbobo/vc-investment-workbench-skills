# Evidence ledger, claim attribution and cross-validation provenance

## Entity facts at first extraction

At first pass, create separate natural-person and corporate-entity records using `references/source_processing/entity_fact_schema.md`. Natural persons have separate nationality and foreign-residency-right fields. Companies have registration/legal-entity information, enterprise nature, shareholder composition and control structure. Do not create a standalone capital-source field. Never use a natural person's nationality or residency status to infer company enterprise nature. Preserve each attributed management claim separately from the verification status.

## Atomic evidence extraction

Create atomic `EV-NNN` records for material financial, operating, customer, market, competitive, legal, commercial, management, risk and transaction evidence. Each record contains source ID/version, exact page/span/table cell/figure, source type, claim type (`reported_fact|reported_opinion|derived_metric|analytical_inference`), extraction confidence, period, units, optional value and conflicts. Do not call a memo's opinion an independently verified fact.

```yaml
evidence_id: EV-014
source_id: memo-main
source_version: sha256-or-revision
location: {pdf_page: 18, printed_page: null, section: "Customer interviews"}
source_type: interview | table | contract | report | filing | management_presentation
claim_type: reported_opinion
fact_or_assertion: "[neutral summary of source statement]"
source_actor: "[management / customer / supplier / expert / other]"
source_relationship_to_target: "[management / customer / supplier / independent expert / unknown]"
source_date: "[date or unknown]"
value: null
unit: null
period: null
confidence_in_extraction: high
conflicts_with: []
used_by_claims: [CLM-003]
used_by_slides: [SL-014]
```

## Claim ledger and attribution

Keep evidence (`EV-NNN`), claim (`CLM-NNN`) and calculation (`CALC-NNN`) as distinct objects. Each material claim should record:

```yaml
claim_id: CLM-003
claim_text: "[claim as made, with scope]"
claim_origin: {actor: "company management", source_evidence_ids: [EV-014]}
claim_type: reported_opinion
scope: "[product / customer / region / period / comparison set]"
used_by_slides: [SL-014]
validation:
  status: suggested | user_reports_completed | partially_cross_validated | cross_validated | conflicting | not_assessed
  other_source_evidence_ids: []
  source_independence: independent | partially_independent | related | unknown
  source_dates: []
  consistency: not_assessed | consistent | partly_consistent | inconsistent
  residual_uncertainties: []
cross_validation_suggestions:
  - other_source_type: "[e.g. customer procurement / supplier data / independent expert interview]"
    purpose: "[what aspect it can corroborate or challenge]"
    recommended_wording: "建议通过其他相对独立主体提供的[信息类型]进行交叉验证。"
user_supplied_offline_validation: null
```

## Cross-validation principle (mandatory)

The skill must emphasize **cross-validation across relatively independent sources**, not assume that all claims require official or objective proof.

- Attribute the initial statement to its actual origin (management, customer, supplier, expert, investor/manager or documentary source).
- When further corroboration would strengthen a claim, phrase it as a suggestion: **“建议通过……进行交叉验证。”** Do not default to “尚缺第三方数据验证”, “尚未验证” or imperative language that presumes the investment manager has done no offline work.
- The user may report that they already interviewed customers, suppliers, experts or other parties. Record the reported result, source identity/type, date, scope and relationship to the original claimant; do not request the same work again.
- A second independent party's subjective opinion may corroborate or challenge the first party's opinion. Record it as cross-validation evidence, not as official/objective fact merely because opinions converge.
- Assess independence and potential incentives. A management affiliate, same controlling shareholder, coordinated channel partner or repeated copy of the same original statement may not be independent.
- Distinguish: `suggested` (no completion information provided), `user_reports_completed` (user says offline work was done, source details/results may still need recording), `partially_cross_validated`, `cross_validated` (multiple sufficiently independent sources are consistent for the stated scope), and `conflicting`.
- If sources disagree, preserve both positions, dates and scopes. Do not force consensus; explain what the difference means for the investment decision.
- Cross-validation does not prove universal truth. It supports a bounded claim within the corroborated scope.

## Citation generation

For material numbers, charts, assertions and thesis points, prepare concise reader-visible references such as `来源：投资备忘录，第 18 页` or `来源：管理层访谈纪要，2026-10-12；客户访谈交叉验证，2026-10-20`. Identify document/revision and source type. A slide footer cannot generically cover unsupported assertions. Visual assets cite source document/page, not only `IMG-001`.

## Conflict and uncertainty handling

Link disagreeing records via `conflicts_with`; inspect definitions, periods and scope. For partially unreadable material use low extraction confidence and `extraction_uncertain`, not `absent`. For contradictory statements use `conflicting`. Never present unresolved claims as unqualified slide headlines.

## Handoff and integrity

Evidence and detailed provenance ledgers are internal audit artifacts; do not embed full memo excerpts or ledgers in `presentation.html`. Traverse every material final slide claim back through claim/evidence/derivation mappings. The renderer preserves claim attribution, cross-validation caveats and visible source references verbatim.
