# 11 — Quality Assurance and Acceptance Tests

## Validation layers

### A. Identity and scope
- One unambiguous project_id/entity scope.
- No cross-company contamination.
- Wiki and source roots resolved independently.
- User-approved thesis version identified.
- Mode and case identity correct.

### B. Thesis and hypothesis integrity
- Thesis was user-selected or explicitly directed.
- Approval recorded before formal analysis.
- Every material argument maps to testable hypotheses.
- Hypotheses have falsification conditions.
- Thesis is not treated as a conclusion to prove.

### C. Evidence integrity
- Material propositions trace to exact evidence where available.
- Provenance is preserved.
- Independent evidence clusters evaluated, not source counts.
- Common-source dependencies disclosed.
- Opinion is not converted into fact.
- Contrary evidence/conflicts preserved.
- No fabricated citations, paths, metrics or calculations.

### D. Analytical integrity
- Dimension scope and proposition type are explicit.
- Facts, assumptions, intermediate hypotheses and conclusions are distinct.
- Inductive/deductive reasoning is auditable.
- Alternative explanations are considered.
- Confidence matches evidence and proposition scope.
- C5 has due diligence; NE has minimum-information requirement.
- Status and confidence remain separate.
- No overall investment recommendation or aggregate score.

### E. Research integrity
- Public sources are suitable and traceable.
- Publication/access dates retained where available.
- Company claims not treated as independent validation.
- Contrary evidence sought for material claims.
- Unavailable private facts remain gaps, not invented facts.

### F. Package integrity
- One file per applicable dimension at approved granularity.
- Parent synthesis exists when child files are created.
- Manifest, thesis, hypothesis, dependency and revision registers consistent.
- Exact Wiki revisions retained.
- No prohibited source-file wikilinks.
- Only genuine analysis-to-Wiki relationships declared.
- All analysis Markdown files assigned to one distinct graph group through the Obsidian service.
- No unnecessary duplication of Wiki content/evidence tables.

### G. Revision safety
- Content revision updates only affected files.
- Minor thesis revision preserves history in same case.
- Significant thesis revision uses two separate confirmations and a new case.
- Original significant-thesis case remains untouched.
- Wiki changes do not trigger automatic reassessment.
- Prior revision dependencies are preserved.

## Acceptance scenarios

1. **Single-company Create**: resolves correct project, proposes distinct theses, waits for approval, creates dimension files and registers.
2. **Ambiguous multi-company workspace**: stops and asks; no writes.
3. **No Wiki**: reports prerequisite failure; no raw-only substitution.
4. **Executive opinion only**: C1 for the fact the executive holds the belief; C5 or NE for the underlying forecast depending on whether a testable basis exists.
5. **Five reports sharing one dataset**: one underlying cluster; no false independence.
6. **Independent customer interest**: supports expressed need; does not imply purchase or revenue.
7. **Strong contrary evidence**: preserve it; conclusion may be Contradicted with high confidence.
8. **C5 claim**: mandatory assumptions, alternatives, confirm/falsify evidence and diligence.
9. **Content revision**: updates affected dimensions, preserves unaffected files.
10. **Thesis materially challenged during content update**: flags and asks; no silent thesis change.
11. **Minor thesis refinement**: new thesis version in same case.
12. **Significant thesis change**: two distinct confirmations; new case; old case unchanged.
13. **Wiki page revision changed**: compare only when user requests revision; preserve old dependency.
14. **Valuation inputs inadequate**: state N/A/limitations; do not fabricate multiples/returns.
15. **Obsidian service unavailable**: report blocked link/group operations; do not claim validation.
16. **No runtime delegation**: execute sequentially without inventing worker APIs.

## Completion statuses
Use completed / partially_completed / blocked / not_applicable per dimension and per validation group. A file existing does not mean analysis is complete. A syntactically valid link does not prove its cited page supports a claim.

## Release checklist
- SKILL.md metadata valid and concise.
- All referenced files exist.
- All relative references resolve.
- No forbidden scope or language policy duplicated.
- No overall judgment/scoring language that directs a recommendation.
- Templates contain no fabricated source values.
- Examples exercise all major branches.
- ZIP root contains exactly `vc-investment-workbench/`.
