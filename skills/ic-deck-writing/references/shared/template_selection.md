# Template selection, Applicability Envelope and normalization

## Selection and confirmation

- Validate any user-supplied Markdown template first. If supplied and suitable, use it; do not ask whether to use the default.
- Template 来源分两类：① 内置默认模板 `assets/templates/`（`default_ic_deck_template.md` + `default_visual_template.html`，内置于本 skill，可供用户选用）；② 项目级模板 `<project_root>/templates/`（当前项目用户提供的 sample 与 extracted template）。当两类模板并存时，不静默选择：列出候选让用户确认（项目级模板通常更贴合当前项目，可优先呈现，但最终由用户定夺）。
- Otherwise ask: **“Do you want to upload an IC Deck Markdown template, or use the configured default?”** Before offering the bundled default, verify `assets/templates/default_ic_deck_template.md` and `assets/templates/template_manifest.json`, including SHA-256 equality. The default is the latest user-supplied `ic-deck-template-hongjun-1028.md`; it is slide-oriented, Chinese, and specific to hard-tech core-chip investment proposals.
- Record selected template path/attachment, version/checksum, source/author if known, explicit user authorization, template mode and output-language rule. Never silently fall back to examples.
- If only a source IC Deck is supplied, use the separate Template Extraction Skill when available, then confirm the extracted template. Do not copy source-case facts into the target deck.

## Applicability Envelope (mandatory)

Assess the template against the target company's actual business model and investment argument—not just the broad industry label. Read the template's Applicability Envelope and compare all five dimensions:

1. `decision_type`: Is this the same kind of investment decision and document purpose?
2. `argument_chain`: Does the template's causal investment logic fit the target's business model?
3. `stage_profile`: Is the target at a comparable development, commercialization and financial stage?
4. `evidence_mechanisms`: Can the template's proof mechanisms test the target's products/services and customer adoption?
5. `institutional_or_deal_constraints`: Are its regulatory, institutional and transaction assumptions applicable?

Assign exactly one overall class:

- `core_fit`: Core argument chain and evidence mechanisms match; only target-specific evidence and labels need replacing.
- `adapt_fit`: The overall decision purpose and substantial argument structure transfer, but some technology, service model, commercial, regulatory or exhibit modules need conditional replacement or reframing.
- `out_of_scope`: The core argument chain or critical evidence mechanisms materially differ; multiple core sections would need rebuilding. Similar industry labels do not override this finding.

### Required adaptation behavior

- `core_fit`: proceed with normal template mapping.
- `adapt_fit`: create an applicability/adaptation map identifying each module as `retain`, `adapt`, `conditional`, `replace` or `not_applicable`; state why and which evidence mechanism replaces the original. Disclose the map and obtain user confirmation of the adapted template basis before detailed slide planning.
- `out_of_scope`: do not directly apply the template. Ask the user to provide a better-fitting template or explicitly authorize substantial adaptation. If authorized, create a more extensive adaptation plan and record the user's authorization; preserve transferable formatting only where it does not imply false analytical fit. Without authorization, block template-led deck generation.

The industry label alone is insufficient to establish template fit. Do not label a project `core_fit` merely because it belongs to the semiconductor industry. For example, a semiconductor analysis/testing service provider may have a different value-creation and evidence chain from a fabless core-chip designer; assess actual service/product delivery, customer qualification, utilization, pricing, capex and other relevant evidence against the template's declared chain.

## Template normalization

- Parse sections, subsections, page IDs, page budgets, conditional modules, exhibits, desired messages and layouts. Keep baseline, structural dividers, conditional pages, additions, removals and merges as separate count categories.
- The template's prose, placeholder figures and synthetic examples are instructions only, not target-company evidence.
- Give every checkable requirement a stable `REQ-NNN` identifier and path (`Section > Subsection > Requirement`), `requirement_type` (`required|recommended|conditional`), applicability class, exhibit advice and potential slide grouping.

## Completeness checks

Confirm the template is legible, has unambiguous hierarchy, names analytical expectations and is compatible with HTML slide output. Record contradictions and resolve by user instruction > approved mandatory rules > template recommendations. User overrides do not authorize outside research or invented facts.

## Configured default integrity

`assets/templates/default_ic_deck_template.md` must match the SHA-256 in `assets/templates/template_manifest.json`. The manifest records source filename, template mode, language, baseline core slide count, conditional backup/appendix counts and applicability categories. If a user edits the default template, update the manifest only after explicit template-version review; do not silently accept a hash mismatch.
