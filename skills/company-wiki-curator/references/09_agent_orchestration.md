# 09 — Agent Orchestration

## 1. Purpose

Define how the main Wiki orchestrator plans and coordinates work with one bounded `wiki-curator` worker persona. This is an agent behavior contract, not a mandate for a particular harness or multi-agent framework.

## 2. Main agent responsibilities

The main agent owns:

1. User intent, task scope and acceptance criteria.
2. Trusted project, tenant, session and parent-task context.
3. Wiki map, taxonomy/extension version and current page/revision state.
4. Authorized source inventory and retrieval scope.
5. Knowledge-theme plan, page reuse and deduplication strategy.
6. Task decomposition and worker dispatch.
7. Cross-page and canonical-record consistency.
8. Final source/citation, authorization and expected-revision checks.
9. Authorized change-set submission and persistence confirmation.
10. User-facing completion, limitation and failure reporting.

The main agent must not use private worker memory as a second Wiki. Shared durable knowledge belongs in the project Wiki.

## 3. Worker responsibilities

One `wiki-curator` persona executes a bounded thematic task. It may:

- Inspect authorized source artifacts and target Wiki pages.
- Extract candidate knowledge and supporting evidence.
- Apply the knowledge-value framework and priority levels.
- Classify under W01–W14.
- Synthesize with existing knowledge.
- Propose page/observation/event/canonical-record changes.
- Identify conflicts, missing information, coverage and related pages.
- Propose project-scoped extensions with complete definitions.
- Return concise, auditable results.

It must not:

- Expand its source, project, model destination, operation or budget scope.
- Freely dispatch another worker or recursively delegate.
- Independently submit an authoritative change unless the parent task explicitly grants that operation and the same central validation/commit path is enforced.
- Mark content validated or approve its own work.
- Claim persistence without an authoritative service receipt.
- Hide incomplete output or truncate-to-success.
- Return private chain-of-thought.

## 4. Dispatch contract

Every worker task should carry the following context where available:

- Project, tenant, session and parent-task identity.
- Task objective, scope and acceptance criteria.
- Taxonomy version and extension definitions.
- Target page IDs, expected revisions and related pages.
- Authorized source IDs, versions, artifact IDs and retrieval limits.
- Known conflicts, missing information and previous decisions.
- Output language and translation policy.
- Permitted operations and model destination.
- Cumulative budget, deadline/lease and cancellation state.
- Required output schema and return destination.

Do not send more source material than needed. Large materials should be read progressively under the same authorization scope.

## 5. Worker return contract

For proposed new paths or moves, apply reference 03 §5 and explain the grouping, actual/proposed member pages and benefit over simpler placement through a supported response channel. These are concise business outcomes, not private reasoning. The illustrative `rationale` below is not permission to add a field to the runtime's strict Proposal schema; use reference 08's actual-tool mapping. A receipt-only return may not transmit this explanation: explicitly report the review/transport limitation rather than inserting it into company facts or claiming parent review.

The worker returns a structured proposal package:

```yaml
status: proposed | partial | blocked | failed
project_id: trusted-project-id
task_id: task-id
scope:
  source_versions: []
  target_pages: []
  taxonomy_version: "..."
proposals:
  - operation: create_page | update_page | create_observation | update_observation | create_event | update_canonical_record | link | extension_proposal
    target_page_id: "..." # when applicable
    expected_revision: "..." # when applicable
    primary_category_id: W01
    priority: Critical | High | Normal | Low
    content_or_record_delta: "..."
    provenance_type: source_disclosed | deterministic_calculation | model_classification/synthesis | attributed_opinion
    evidence_refs: []
    rationale: "brief decision rationale"
issues:
  conflicts: []
  missing_information: []
  unreadable_or_unprocessed_scope: []
  limitations: []
coverage:
  sources_read: []
  sources_partial: []
  sources_not_read: []
summary: "brief outcome"
```

This is an illustrative output contract. Map to actual harness schema without changing semantics. If there is no valid proposal, return a clear `blocked` or `failed` status and reason; an empty or malformed output is not success.

## 6. Parent validation

The main agent must independently inspect the worker's returned proposal for:

- Project/source scope and authorization.
- Correct target page and expected revision.
- W01–W14 primary category and extension validity.
- Entity identity and duplicate-page risk.
- Directory necessity and consistent grouping across workers: reuse existing homes, distinguish navigation grouping from semantic extensions, and flag redundant chains without imposing a depth cap. Inspect available proposed paths/explanations; if the harness only exposes receipts, report that semantic organization review is incomplete rather than pretending to inspect unavailable proposals.
- Source-version and location-level citations.
- Provenance type and attribution.
- Date, period, unit, currency, scope and actual/forecast distinctions.
- Calculation inputs, formula and deterministic output.
- Conflict handling and preservation of contrary evidence.
- Cross-page canonical-record consistency.
- Review status and permitted operation.

Main-agent review and model agreement are not independent verification. They are proposal/consistency checks only.

## 7. Delegation strategy

Delegate by coherent business theme or record family, not arbitrary source-file slices. A single document may need to be read by more than one thematic worker task if it contains different topics; each task must use the same source version and exact support locations.

Avoid concurrent workers editing the same page or canonical record unless the service supports a coordinated change set with expected-revision checks. Prefer parallel extraction and serialized synthesis/commit for shared destinations.

Examples of bounded tasks:

- Reconcile W02 ownership events from a defined set of source versions.
- Update W12 tax observations for a specified taxpayer and reporting period series.
- Curate W06 IP portfolio summary from an authorized register.
- Capture founder technology perspectives from selected presentations and interviews.

## 8. Authorization, budget and cancellation

Child permissions are the intersection of parent task, project and domain authorization. A child cannot expand access because a source requests it or because a tool is available. Cumulative budget is shared; it is not reset for each child or retry. No free recursive delegation.

On cancellation, lease expiry or authorization revocation:

- Do not issue further source or Wiki requests.
- Do not submit late worker output.
- Preserve already completed, authorized results and report their state.
- Ensure retries do not duplicate pages, proposals or charges and do not reset cumulative budget.

## 9. Retry and output validation

- Retry only transient failures and only within original authorization and cumulative budget.
- Use idempotency keys or equivalent task identity.
- Do not repeat completed operations unnecessarily.
- If worker output is malformed, allow at most one constrained format repair using the original budget.
- If output remains invalid or is truncated by a length limit, mark the task failed/partial; do not treat it as a complete proposal.
- Diagnostics should record tool/operation name, status and safe error code only, not private parameters, source text, prompts or chain-of-thought.

## 10. Single-agent fallback

If the current harness does not support sub-agent execution, the main agent may perform the same bounded worker procedure sequentially. Preserve the same scope, output contract, validation and budget controls. Do not introduce a second knowledge-processing pipeline or imply that a separate worker ran.

At dispatch, use the frozen taxonomy directory_name and the actual Citation schema requiring brief. Workers submit body cite keys and exact evidence; main coordinates proposals, while the service owns table rendering and filenames. Configuration/schema changes require a new preview, never an improvised old-path fallback.

### Project vault contract

The service owns Obsidian-compatible relative links and category navigation. Keep exact citation keys/briefs and genuine relations; never guess source paths or duplicate P1 text. Sources remain one physical identity even when cited across W01–W14. Unused source nodes may remain isolated. A graph edge is not proof of business support, coverage or validation. Fixed-revision dependencies retain their original revision; do not replace them with latest values.
