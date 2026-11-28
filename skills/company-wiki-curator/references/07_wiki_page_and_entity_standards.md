# 07 — Wiki Page and Entity Standards

## 1. Purpose

Define the behavioral standard for pages, entities, observations, events, canonical records and relationships. This document does not prescribe a physical database schema. Use the fields and operations supported by the authoritative Wiki service.

## 2. Page identity

Content placement and directory placement are separate decisions. Use a section for information serving the same continuing question; an independent page needs its own business scope or lifecycle; a directory groups related pages for navigation/maintenance. Follow [reference 03 §5](03_taxonomy_and_extensions.md#5-page-split-merge-and-directory-changes) before creating a page or changing its path. A source file, new month or review-state change does not independently justify any of these splits.

Each page must have a stable page ID independent of its title and path. A move or rename must preserve the page ID, inbound references and history. A path is a storage location, not an identity key.

Where supported, retain:

- `project_id`.
- Stable `page_id`.
- Revision ID and expected revision.
- Current path and historical path/redirect references.
- Title and aliases.
- One `primary_category_id`.
- Subject entity IDs and relationship roles.
- Applicable period/as-of date.
- Main language and translation status.
- Body and structured observations/events.
- Source list and exact support references.
- Related pages and semantic relationships.
- Missing information, conflicts and limitations.
- Review scope/status and update time.

Do not fill optional sections with boilerplate when no information exists.

## 3. Page granularity

A page represents a continuing business subject, object or question. Before creating one, search current pages, aliases and extensions.

Create a page when an independent lifecycle, object, scope, definition or maintenance need justifies it. Update an existing page when a new source or reporting period contributes to the same continuing subject.

Examples:

- Multiple tax filing periods normally update a continuing tax page for the relevant taxpayer/jurisdiction.
- Patent portfolio summary and detailed register should be linked; do not create one Markdown page per patent by default.
- An important founder or executive may have a W04 profile; do not create a page for every employee.
- A customer mentioned once does not automatically require an entity page.
- A major dispute or complex financing arrangement may justify a dedicated page under its relevant category.

## 4. Canonical entity identity

Maintain one canonical identity profile for each confirmed entity. Roles such as customer, supplier, shareholder, investee, lender or related party are relationships attached to that identity.

Identity matching should use authoritative identifiers and corroborating context where available. Same name, similar logo, shared address or brand similarity alone is insufficient. When uncertain, keep entities separate and record the possible match for review.

A person profile should distinguish:

- Name and aliases as disclosed.
- Stable person identity where supported.
- Role(s) and effective dates.
- Relationship to company and relevant entities.
- Career facts supported by sources.
- Source-attributed perspectives, linked to the leadership-perspectives module when applicable.

Do not infer personal attributes or fill undisclosed biography fields.

## 5. Canonical records and one source of truth

For current values that must be consistent across pages, use one authoritative record. Other pages link to or display a versioned projection of that record; they do not maintain an independent editable copy.

Examples:

- W01 company/entity overview may reference registered capital and shareholders from W02.
- W04 may reference equity incentive dilution from W02.
- W08 customer page may reference the canonical customer identity in W01.
- W10 revenue recognition reconciliations remain authoritative in W10, while W08 provides commercial-stage context.

A summary must not become a second source of truth. Record the canonical record ID, revision and effective date where supported.

## 6. Observations and events

### 6.1 Structured observation

Use for dated/scoped values that may need period comparison, filtering or calculation. Preserve:

- Subject entity and metric name/definition.
- Value and original value.
- Unit/currency and denominator.
- Period/as-of date.
- Reporting/consolidation scope.
- Actual/forecast/budget/target status.
- Audit/review status where disclosed.
- Provenance type.
- Source-version and location support.
- Missingness/limitations.

### 6.2 Event

Use for a discrete occurrence or state transition. Preserve:

- Event subject and type.
- Parties/entities.
- Occurrence date and relevant milestone dates.
- Status and effective period.
- Terms/amounts when supported.
- Source support and provenance.
- Related prior/subsequent events.
- Unresolved gaps.

Do not infer that signing, payment, effectiveness and registration happened on the same date. For ownership/capital events, keep them distinct.

## 7. Narrative structure

A page's body should be readable and synthesized, not a pasted collection of disconnected excerpts. Use a structure appropriate to the topic. A useful default is:

1. Current supported understanding / overview.
2. Key facts, mechanisms or status.
3. Historical evolution or period observations.
4. Material relationships and dependencies.
5. Conflicts, limitations and open questions.
6. Source/evidence references and related pages.

This is guidance, not a mandatory template. Do not add empty headings.

## 8. Evidence table and claim-level citations

The service-generated four-column evidence table helps readers navigate but does not substantiate every sentence. Follow reference 04 for specific contribution briefs and reference 08 for actual proposal fields; the model writes body citation keys, not a duplicate table. Important facts, numbers, events and attributed statements need claim-level or record-level support. Keep the readable file name and stable source/artifact identifiers. Cite the specific location available in the source system.

## 9. Relationships

Keep semantic relationships separate from provenance dependencies.

Examples of semantic relationships:

- owns / is owned by.
- shareholder of.
- customer of / supplier to.
- founded by / employed by.
- product uses technology.
- subsidiary of / controlled by.

Examples of provenance dependencies:

- claim supported by source version/location.
- metric calculated from observation set.
- current record derived from prior event history.

A relationship link does not by itself establish legal control, causation, identity, validation or truth. Record the relationship's meaning and evidence.

## 10. Historical references and page changes

When moving, renaming, splitting or merging pages:

- Preserve stable IDs where identity continues.
- Preserve historical paths and redirect/navigation records.
- Preserve inbound links and revision history.
- For a split, map old content/references to new pages and keep the old page historically resolvable.
- For a merge, retain the superseded page's history and redirect relation.
- Never delete a user file or erase conflicting history as part of a merge.

## 11. Page-level review status

A page may contain content with different review states. Do not display a whole-page `validated` state if only some sections/records were reviewed. The review scope must identify the exact content, revision and evidence. Newly added material defaults to `review_required` and does not inherit validation from adjacent text.

## 12. Page completion checklist

- Stable page identity exists and is distinct from path/title.
- One primary category is assigned.
- Subject/entity and scope are clear.
- Existing-page and duplicate checks are complete.
- Material claims have specific support.
- Provenance types are correctly distinguished.
- Dates, periods, units and definitions are preserved.
- Structured records are used where they improve filtering/reconstruction.
- Canonical records are reused rather than duplicated.
- Conflicts, missing information and limitations are visible.
- Review status and revision scope are accurate.

### Project vault contract

The service owns Obsidian-compatible relative links and category navigation. Keep exact citation keys/briefs and genuine relations; never guess source paths or duplicate P1 text. Sources remain one physical identity even when cited across W01–W14. Unused source nodes may remain isolated. A graph edge is not proof of business support, coverage or validation. Fixed-revision dependencies retain their original revision; do not replace them with latest values.
