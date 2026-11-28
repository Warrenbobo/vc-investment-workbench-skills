# 11 — Quality Standards

## 1. Authority and status

This reference operationalizes the supplied `QUALITY_DEFINITION.md` for the Company Wiki Curator skill. The original status remains: quality requirements are defined, but production numerical thresholds and real-business gold standards require separate Owner approval. No achievement or production-readiness claim is implied by this document.

The skill must report engineering/operation checks, authorized-sample quality results and unrun items separately.

## 2. Evaluation units

Evaluate:

- Business thematic pages.
- Structured observations.
- Statistics and calculations.
- Event histories.
- Related multi-page change sets.
- Task outcomes and processing coverage.

Document-processing chunks may measure reading coverage; they are not knowledge-quality units. Fact-card count and summary length are not quality metrics. Fourteen-category applicability is not a completeness percentage.

## 3. Mandatory quality dimensions

### 3.1 Faithful synthesis

Important conditions, dates, scope, attribution and contrary evidence are not erased by summarization. Opinions and forecasts remain opinions/forecasts, not facts. Distinguish source disclosure from model synthesis.

### 3.2 Evidence and citations

Important facts, events and numbers cite the correct source version and specific support location. A file list does not replace claim-level evidence. Check literal quotation match separately from semantic support. Do not cite unread or inaccessible material.

### 3.3 Numerical and scope correctness

Original value, unit, currency, entity, period, denominator, consolidation scope, audit coverage and actual/forecast status are not mismatched. Blank/unknown is not zero. Definitions and conversion bases remain explicit.

### 3.4 Reproducibility

Statistics identify complete inputs, filters, deduplication, denominator, formula and deterministic result. Partial registers are not presented as the complete population. Model-generated themes are not presented as registry classifications.

### 3.5 Organization

Same-topic knowledge is integrated across sources; distinct entities/scopes are not forcibly merged. Pages are not created mechanically per file or period. Core taxonomy remains stable and extensions have justified boundaries.

Apply reference 03 §5: use the shallowest sufficient organization, justify new grouping with actual/proposed members and benefit over simpler placement, and preserve useful human organization. Review redundant single-child chains without automatically rejecting justified depth. Navigation grouping does not itself create a semantic extension. Report unavailable path/explanation context instead of claiming a completed organization review. Evaluate unnecessary levels, duplicate grouping and avoidable moves; raw depth is not a quality score.

### 3.6 Consistency

Canonical current records, summaries and event histories agree or show visible differences. The agent does not invent transactions or assumptions to force reconciliation.

### 3.7 Incremental integrity

Only relevant pages are affected. Human edits, old revisions and reviewed evidence are preserved. Related multi-page submissions have one consistent authoritative state.

### 3.8 Review honesty

New content remains `review_required`. Mixed pages do not appear wholly validated. Task completion, technical checks and model agreement are not verification.

### 3.9 Isolation and recovery

Project/source/budget boundaries, path protection, cancellation, idempotency and save/projection failures are observable and handled safely.

### 3.10 Leadership-perspective preservation — additional approved requirement

Material founder, co-founder and chief-executive perspectives on technology evolution, market evolution and the company's future blueprint are preserved with correct attribution, role at statement date, temporal context and source evidence. Opinions, beliefs, predictions, explanations, aspirations and approved plans remain distinct from objective facts and actual outcomes. Material changes in these perspectives remain historically traceable; later views do not erase earlier views. The agent does not score or judge the speaker.

This is a knowledge-preservation quality requirement, not permission to conduct leadership assessment.

## 4. Reference set requirements

Each reference task should include source versions, authorized scope, target topics, key observations/limitations, citations, calculation inputs/results, expected relationships and expected modification scope. Human annotation should separate development and held-out sets; disputed labels should be reviewed by two reviewers. Synthetic examples may be version-controlled. Real materials require explicit authorization and must not be placed in Git without permission.

The baseline reference set must include:

- Multiple tax periods.
- Patent applications/grants/expiry or lapse, duplicates, missing items and thematic classification.
- Ownership events with missing links and different registration dates.
- Same-name different entities.
- Industry extension.
- Same-name pages in two projects.
- Directory move/rename.
- Directory decision scenarios: monthly-source reuse, redundant single-page chains, materially distinct entities, incremental source reuse, preservation of human organization and justified deep structures. Repository example 11 supplies evaluator fixtures; it is not required runtime context (the current harness mounts SKILL.md and references only). These are business decision checks; a deep-path technical test is not an expected production layout.
- Source withdrawal.
- Concurrent human edit.
- Cancellation and over-budget.
- Publish/projection and external-edit conflict.

Additional leadership-perspective scenario:

- A founder/co-founder/CEO makes material technology or market predictions at multiple dates, later changes the view or roadmap, and subsequent developments become available. The reference task checks attribution, original wording, statement date, role, forecast horizon/conditions, longitudinal links, separate actual outcomes and no retroactive rewriting or unsupported speaker assessment.

## 5. Reporting method

Report by task and category, with denominators and sample selection. Include:

- Critical facts omitted.
- Unsupported facts added.
- Citation accuracy.
- Numeric/scope accuracy.
- Statistical exact match.
- Consistency errors.
- Duplicate pages.
- Human edit volume and review time.
- Scope of impacted pages.
- Cost and latency.
- Leadership-perspective attribution/temporal-preservation errors where applicable.
- Failure examples and unrun checks.

Include model, skill and taxonomy versions. Do not use an aggregate average to hide a failure in a critical task type.

## 6. Zero-tolerance release blockers

The following must be zero for the affected capability:

- Cross-project leakage.
- Fabricated citations or source locations.
- Unauthorized submission.
- Duplicate formal publication.
- Silent loss of user edits or previously reviewed content.

Any such failure blocks release of the affected capability; it must not be downgraded to an ordinary warning.

## 7. Thresholds and automatic validation

Quantitative business thresholds require Owner approval and versioning. Until approved, use only clearly labelled human-reviewed trials. Automatic validation remains disabled unless an independent-check policy and qualification tests are separately approved. Model agreement, main-agent review or a technical validator is not independent verification.

## 8. Acceptance checklist for a task

- [ ] Scope and authorization are correct.
- [ ] All claimed source coverage matches actual inspected artifacts.
- [ ] Critical/High knowledge candidates are not omitted without explanation.
- [ ] Material claims have precise supporting evidence.
- [ ] Provenance types and opinions are distinguished.
- [ ] Dates, entities, periods, units and definitions are correct.
- [ ] Calculations are reproducible and coverage-qualified.
- [ ] Existing pages were searched before creation.
- [ ] Taxonomy and extension rules are respected.
- [ ] New directory levels have a grouping, actual/proposed members and a concrete benefit; simpler placement was considered and unrelated human organization was preserved. Any missing explanation/review channel is disclosed.
- [ ] Canonical records and cross-page summaries are consistent.
- [ ] Conflicts, missing information and limitations are visible.
- [ ] Leadership perspectives are preserved where applicable.
- [ ] Human edits and historical revisions are preserved.
- [ ] Review scope/status is honest.
- [ ] Authoritative persistence and projection are separately confirmed.
- [ ] Failures, partial completion and unrun checks are reported.

- [ ] Source coverage enumerated: parsed sources minus cited sources yields no unintended isolated nodes; every remaining isolated node is a deliberate decision (cited / left isolated with a reason / reported as a parse failure or unreadable gap).
- [ ] Incremental updates are idempotent: repeated curation of the same page appends citations without duplicating body text or citation rows.

Passing this checklist for one task does not establish production readiness for the overall feature.

Check human-readable canonical category roots and the four-column evidence table alongside claim-level citations. Review each brief for its specific semantic contribution, and distinguish same-name versions, missing page locators and unavailable sources. Format checks cannot certify semantic support; no new depth threshold applies.

### Project vault contract

See `references/08_wiki_operations_and_storage.md` §Project vault contract for the Obsidian link / graph-edge / navigation contract.
