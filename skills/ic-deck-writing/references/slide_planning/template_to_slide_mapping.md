# Template-to-slide mapping, applicability and page-budget reconciliation

## Parse and map

Break approved template sections, exhibits and analytical instructions into atomic, checkable `REQ-NNN` entries. For each record capture section path, requirement type (`required|recommended|conditional`), applicability, supporting evidence IDs, planned slide IDs, final slide IDs, gaps, suggested materials, priority and resolution status.

Coverage statuses (exactly one per requirement):

- `fully_supported`
- `partially_supported`
- `absent` — relevant evidence has no source-supported basis after verified source coverage
- `not_applicable` — source facts demonstrate genuine irrelevance; explain why
- `extraction_uncertain` — source pages/visuals could not be read adequately
- `conflicting` — material supplied evidence contradicts itself without justified reconciliation
- `user_excluded`

Track `open|resolved|accepted_by_user` separately. An accepted omission does not change `absent` into `fully_supported`. A requirement supported by the memo but omitted for editorial reasons is not absent.

## Applicability mapping

Use the template's five-dimensional Applicability Envelope. Every requirement inherits a default applicability class but may be overridden with a reason. For `adapt_fit` and explicitly authorized `out_of_scope` use, maintain an adaptation map with `retain|adapt|conditional|replace|not_applicable` decisions. Do not carry over sector-specific labels or evidence requirements that do not fit the target's business model without explaining the replacement logic.

## Page-budget reconciliation

Never equate the template's `Total baseline` with the final rendered slide count. Record separate counts:

```yaml
page_budget:
  template_baseline_core: 25
  structural_dividers: 5
  conditional_backup_enabled: 0
  conditional_appendix_enabled: 0
  added_core_pages: 0
  removed_core_pages: 0
  merge_net_reduction: 2
  split_net_addition: 1
  final_rendered_slides: 29
  reconciliation_note: "Illustrative only; replace with actual approved counts."
```

Use the arithmetic: `retained_baseline + structural_dividers + enabled_backup + enabled_appendix + additions - removals - merge_net_reduction + split_net_addition = final_rendered_slides`. Avoid double-counting a split as both an addition and a split. The reconciliation model must account for:

- Baseline template pages retained.
- Structural chapter divider pages (separate from baseline unless the template explicitly counts them).
- Conditional backup and appendix pages activated.
- New pages added to support evidence density or a separate decision object.
- Pages removed because a requirement is inapplicable, unsupported or user-excluded.
- Merges and splits, including the net page-count effect.

Each final slide records `page_type` (`cover|contents|section_divider|content|backup|appendix|closing`), source template page ID(s), and any add/remove/merge/split rationale. Final page numbers and cross-references must be generated only after page order is frozen.

For the configured Hongjun template, its 25 baseline core slide IDs, B1–B4 conditional backup pages and A1–A4 conditional appendix pages are a budget reference, not a mandatory output count. If section divider pages are inserted, count and disclose them separately.

## Mapping logic

Document template: one subsection may span multiple slides or combine adjacent material. Slide template: respect its narrative sequence and recommended allocation, but right-size to evidence and approved target length. Never create unsupported filler slides.

**Investment proposal vs exit proposal:** If a template page combines them, separate the two decision objects whenever needed for clarity or field completeness:

- `投资方案` answers whether to invest and on what terms: investment recommendation/status, round/transaction, proposed amount, pre-money valuation, post-money valuation, post-money ownership, proposed fund/entity, investment method and protective terms/rights.
- `退出方案` answers how and when the investment may be realized: candidate exit paths, exit timing/holding period, comparable exit/valuation anchors, return assumptions and dependencies.

Preserve all applicable source-template fields when splitting. Do not treat an IPO route as the investment proposal. Missing fields remain clearly marked as not supplied; do not infer them.

## Final reconciliation

After rendering, populate `final_slide_ids` from actual deck content. Distinguish evidence availability from slide inclusion. Base final supplementation advice only on open applicable gaps, extraction uncertainty and unresolved conflicts.
