# Writer Integration Contract

## 1. Responsibility boundary

The Media Asset Organizer owns project-level asset records, entity relationships, intrinsic qualification, provenance and retrieval.

The IC Deck / IC Memo Writer owns:
- page/section visual requirement identification;
- contextual suitability;
- required entity/content coverage;
- asset sufficiency;
- visual composition and placement;
- final crop/rendering and document embedding.

Do not persist task-specific suitability or placement decisions into the project-level asset catalog.

## 2. Task-level artifacts

The Writer may create three task-scoped JSON artifacts using the schemas bundled with this package:

1. `visual_requirement_manifest.json`
2. `asset_match_report.json`
3. `visual_placement_manifest.json`

These files belong to the writing task, not the project Media Library's canonical catalog.

## 3. Visual Requirement Manifest

Create after the outline/page purpose is known. It should identify:
- target slide or document section;
- narrative purpose and visual role;
- required entities;
- preferred asset types;
- key content requirements;
- coverage rule and minimum qualified asset count;
- composition preference and source requirements.

The requirement must be derived from the approved analysis/storyline, not from whatever images happen to exist.

## 4. Asset discovery

Use `search_assets` and `get_entity_assets` to retrieve candidates. Search by:
- entity IDs and aliases;
- D01–D17 dimension;
- content type;
- descriptive text/tags;
- source document type/year;
- evidence role and known source metadata.

Prefer exact entity IDs and relationships over broad keywords. `depicts` is required when the task needs a clear product photograph. `mentions` alone does not establish a depiction.

## 5. Contextual qualification

For each candidate, the Writer evaluates:
- identity match to the required entity;
- fit to the page's narrative purpose;
- whether it communicates the required information;
- visual form and readability at intended placement size;
- source period, geography, definition and units where relevant;
- whether it is an evidence screenshot, reconstruction source or illustrative visual.

Use `ready`, `conditional`, `not_suitable` or `insufficient_evidence` with a rationale. Intrinsic `usable` is necessary evidence but not sufficient for contextual readiness.

For market charts, verify market definition, geography, period, metric, unit, source identity and visible caveats. A clear chart is not automatically factually verified.

## 6. Sufficiency

Evaluate against the requirement manifest, not raw candidate count. For product matrix pages, check each required product entity separately. For market pages, check every required metric/scope/time element.

Possible overall statuses:
- `sufficient`
- `partially_sufficient`
- `insufficient`
- `unassessed`

Do not mark a page sufficient if a mandatory entity or evidence requirement has no qualified asset.

## 7. Strict Library Only (Q3=A)

- Do not search public websites, other projects or external image libraries.
- Do not use AI-generated substitutes for real company products, customers, factories, awards, certificates or market evidence.
- Do not substitute an unrelated image to fill a layout slot.
- Do not reconstruct a chart from unverified or missing data.
- If the Library lacks a qualified asset, create an explicit asset gap and request the corresponding project source material from the user.
- Newly extracted images may enter the library only when extracted from this same project's authorized source materials and processed through the Organizer workflow.

## 8. Placement Manifest

After selecting assets, record:
- target slide/section;
- placement ID;
- selected Image ID or null for an asset gap;
- entity ID;
- visual role;
- fit/crop instruction;
- caption;
- source occurrence;
- derivative path if one was explicitly created;
- placement status.

A null Image ID with `asset_gap` is valid and preferable to a false substitution.

## 9. Storage and rendering

Original assets remain in the Media Library/source directories. A writing task references them by Image ID. Copy only selected assets when the rendering workflow requires a task-local copy or derived version.

For a single-file HTML Deck, final selected images must be embedded into the HTML output. For DOCX/PPTX, images are embedded in the delivered document. The Writer must retain its own source-page/placement-level completeness checks; project Image IDs do not replace those IDs.
