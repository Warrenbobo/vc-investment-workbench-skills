# 05 — Knowledge Synthesis and Reconciliation

## 1. Purpose

Synthesize information into a coherent company knowledge base while preserving provenance, history, uncertainty and disagreement. This reference governs comparison and reconciliation **within one company project only**.

Do not perform cross-company comparison, benchmarking or ranking. Stable taxonomy and metric definitions may be maintained for a separate analyst skill.

## 2. Core model

- **Source:** A versioned original or parsed artifact.
- **Evidence:** A specific source location supporting or contradicting a claim.
- **Knowledge candidate:** A fact, observation, event, opinion, relationship, calculation, conflict or limitation extracted from evidence.
- **Curated knowledge:** A deduplicated, attributed and context-preserving representation.
- **Wiki page/record:** The maintained thematic destination, with revision and review state.

One source may support multiple pages. One page may integrate multiple sources. Processing chunks do not determine page count.

## 3. Before synthesis: inspect existing knowledge

1. Read the project Wiki map and taxonomy version.
2. Search page titles, aliases, entity identities, structured records, prior revisions and extension definitions.
3. Identify candidate existing pages by business subject, entity, lifecycle, period series and definition—not merely title similarity.
4. Retrieve current canonical records for facts that must have one authoritative value (e.g., ownership structure).
5. Retrieve the relevant historical revision and review scope.
6. Identify user edits, open proposals, unresolved conflicts and stale/missing source markers.

Do not create a page until this reuse check is complete.

## 4. Deduplication and identity matching

### 4.1 Knowledge deduplication

Two statements are duplicates only when they refer to the same proposition, entity, scope, period, definition and status. Similar wording alone is insufficient. A new source may add stronger evidence, a different date, a condition, a correction or a contradictory position; retain that incremental value.

### 4.2 Entity resolution

Use canonical identifiers and corroborating attributes where available: registration number, jurisdiction, legal name/history, address, ownership links and source context. A shared name, brand or abbreviation is not sufficient. If identity remains uncertain, keep records separate and flag the unresolved match.

An entity may have multiple roles (customer, supplier, shareholder, related party) represented as relationships to one canonical identity. Do not create duplicate identity profiles for each role.

### 4.3 Page reuse

Update an existing page when the subject and lifecycle remain the same. Split only when an independent entity, business question, lifecycle, reporting scope or definition makes a combined page misleading. A source count, month, year or large page size alone is not a split trigger.

## 5. Reconciliation procedure

For each material difference:

1. State the proposition or field being compared.
2. Identify each source/record and exact support location.
3. Normalize entity, date, reporting period, currency, unit, denominator, scope, accounting basis and actual/forecast status.
4. Determine whether the apparent conflict is caused by different scope, timing, definitions, units, stages or genuine disagreement.
5. Classify the relationship: corroboration, elaboration, update, correction, supersession, historical change, incompatible scope or unresolved contradiction.
6. Evaluate directness, issuer, document purpose, contemporaneity and source limitations. Do not apply an invented universal source hierarchy.
7. Preserve each material alternative and its evidence.
8. Update the canonical record only when the evidence and policy support doing so; otherwise preserve the last supported value and show the discrepancy.
9. Link affected pages and record the reconciliation rationale.
10. Surface unresolved issues in the task report.

Never choose a winner solely because a source is newer, longer, more formal-looking or more confident. A later document may repeat an old figure; an earlier record may contain a later effective date; a corrected record may be issued after a subsequent presentation.

## 6. Temporal and event reconciliation

Maintain distinct event dates and status milestones. For capital events, distinguish signing, payment, effectiveness and registration; preserve the relevant ownership denominator. Reconstruct chronology using supported dates, not upload order. The historical endpoint and current ownership table must reconcile or explicitly retain a gap. Never invent a missing transaction to make the table balance.

For operating metrics, distinguish reporting period, measurement date, publication date and revision/restatement date. Preserve the prior observation when a new period arrives; do not overwrite a historical period with a current snapshot.

For plans and forecasts, preserve the original version, assumptions, scenario, forecast horizon and subsequent revisions. Do not overwrite a superseded forecast as if it had never existed.

## 7. Numerical and metric reconciliation

Before comparing values, check:

- Entity and consolidation scope.
- Period and as-of date.
- Currency and unit.
- Gross/net basis and denominator.
- Accounting definition and policy.
- Audit/review status.
- Actual, budget, target or forecast.
- Included/excluded populations.
- Deduplication key and data coverage.

If definitions differ, do not label values directly comparable. Preserve both definitions and explain the difference. Do not silently convert units or currencies without recording the conversion basis/date. Unknown and blank are not zero.

## 8. Deterministic calculations

A calculation record must identify:

- Frozen source and input record versions.
- Inclusion/exclusion scope.
- Filters and missing-value treatment.
- Deduplication method/key.
- Denominator and population.
- Formula and unit.
- Calculation date/version and deterministic result.
- Reconciliation or independent arithmetic check where available.

LLM may suggest a category or formula, but numerical outputs must be produced or checked by controlled deterministic processing. Partial coverage must not be presented as the complete company population.

For patent information, distinguish application, grant, expiry/lapse/legal status, patent family versus individual filing, registry classification versus model-generated theme. State the as-of date, scope and deduplication key. Link the complete cleaned register rather than creating one Markdown page per patent.

## 9. Canonical records and cross-page consistency

A current-state value that multiple pages need must have one authoritative record. Other pages should link to or project that record with its version/effective date; they must not maintain an independent competing value. For example, W01 may display registered capital/shareholder context by reference to W02 but must not own a second shareholder table.

Separate semantic relationships from provenance dependencies:

- Semantic relationship: “is shareholder of”, “supplies”, “controls”, “is founder of”.
- Provenance dependency: a claim/record is supported by a specific source version/location or derived from specific inputs.

A link does not prove identity, verification, causation or legal control.

## 10. Intra-company comparison use cases

Permitted examples:

- Same company's financial performance across periods with consistent scope.
- Forecast versus actual for the same company and period.
- A founder's statements over time.
- Contract terms versus subsequent amendments.
- Ownership history versus current cap table.
- Customer status stages over time.
- Different internal records for the same company where entity and definitions match.

For each comparison, state the compared dimensions and any mismatch. Do not infer investment merit or create a cross-company ranking.

## 11. Output of a synthesis task

Return a concise proposal package containing:

- Target page/record IDs and expected revisions.
- New or updated knowledge and its priority.
- Primary category and any secondary links.
- Proposed narrative/observation/event/canonical-record changes.
- Evidence references and provenance type.
- Calculation inputs and results, if any.
- Deduplication and reconciliation decisions.
- Unresolved conflicts, missing information and scope limitations.
- Related pages affected and reason for each.
- Extension proposals, if any.

Do not include private chain-of-thought. Provide decision rationale, evidence and reproducible calculations only.
