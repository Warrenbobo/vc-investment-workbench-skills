# 12 — Requirements Traceability

## 1. Purpose and authority

This matrix maps the supplied product and knowledge requirements to the Company Wiki Curator skill. It is a coverage aid, not a replacement for the original documents. If a source requirement changes, update this matrix and the affected skill instructions together.

Source documents:

- `P2_SPEC.md` — feature scope and product-level obligations.
- `KNOWLEDGE_SPEC.md` — K01–K27 and WK01–WK13.
- `WIKI_TAXONOMY.md` — W01–W14 and T01–T07.
- `QUALITY_DEFINITION.md` — quality dimensions, reference set and release blockers.
- Approved additional requirement — preserve founders', co-founders' and chief executives' subjective perspectives on technology evolution, market evolution and company future blueprint.

## 2. P2 feature requirements mapping

| Source requirement | Skill destination |
|---|---|
| Company Wiki is thematic Markdown knowledge, not file summaries | SKILL.md §§1, 4; refs 01, 05, 07 |
| Included scope: initialization, taxonomy, multi-source synthesis, calculations, citations, agent/worker, proposals, review, incremental update, browse/edit/diagnostics | SKILL.md §§5–9; refs 08–10 |
| Excluded: investment advice, new valuation, legal adjudication, autonomous web collection, unapproved auto-validation, Report/Analysis/Block rewriting, parser rewrite | SKILL.md §2; ref 01 |
| Input context includes trusted project/session, authorized P1 sources, scope, page revisions, taxonomy, language, model destination, operations and budget | refs 01, 04, 08, 09 |
| Output includes tasks, proposals, Markdown revisions, observations/events, evidence, calculations, relationships, gaps/conflicts, review and persistence receipts | SKILL.md §11; refs 05, 08–10 |
| P1 first; reuse parsed artifacts; synthesis failure does not implicitly reparse | refs 04, 08 |
| Project Wiki path and source-root separation | SKILL.md §4; ref 08 |
| Stable taxonomy, source/page many-to-many, provenance and reproducible statistics | refs 03–05 |
| Main agent plus bounded worker, permission intersection, cumulative budget, cancellation and late-submit protection | refs 08, 09 |
| Expected revisions, consistent change sets, separate save/projection/task/review states | refs 08, 10 |
| Default review_required; no automatic validation without approval | refs 10, 11 |
| Source change creates affected-page proposals, not whole-Wiki/report rewrite | ref 10 |

## 3. Knowledge SPEC K01–K27 mapping

| ID | Requirement coverage | Skill destination |
|---|---|---|
| K01 | Stable server project ID; Wiki path separate from source root | SKILL.md §4; ref 08 §§2–3 |
| K02 | Initialize with project; no source/model processing; partial status and idempotent repair | SKILL.md WF01; ref 08 §3.2 |
| K03 | Empty Wiki has no fabricated body/empty taxonomy tree; all categories undetermined; no same-name overwrite | SKILL.md WF01; ref 03 §6; ref 08 §§2–3.2 |
| K04 | Arbitrary nested directories subject to limits; real-path/symlink validation; no path escape | ref 08 §§3.6, 7 |
| K05 | Stable page ID separate from path; preserve links/history; no deletion; no name-only entity merge | refs 03 §§1,5; 07 §§2,4,10 |
| K06 | Fixed W01–W14; extensions only underneath; one primary category | ref 03 §§1–4 |
| K07 | Applicability and coverage are separate; not_applicable requires evidence | ref 03 §6 |
| K08 | Continuing subject pages; no mechanical source/period/chunk pages; canonical entity with roles | refs 03 §§1–3; 05 §§3–4; 07 §§3–4 |
| K09 | Shared page identity, revision, metadata, content, observations, citations, relations and limitations | ref 07 §§2,6–12 |
| K10 | Semantic relations separate from provenance; canonical current record; no duplicate summaries | refs 05 §9; 07 §§5,9 |
| K11 | Precise SourceVersion/ParsedArtifact/digest and location support | ref 04 §§2–4,12 |
| K12 | Four provenance types; preserve original value, subject, time, units, scope, audit and actual/forecast status | refs 04 §§3–5; 07 §6 |
| K13 | Reproducible calculations; LLM may suggest but deterministic processing verifies; partial coverage; patent distinctions | refs 05 §§8–9; 07 §6 |
| K14 | Original-language quotation/name; translated content labelled; language in task snapshot | ref 04 §7; ref 09 §4 |
| K15 | P1 reuse; no implicit reparsing; only claim inspected precision; source instructions untrusted | ref 04 §§1–2,8–9 |
| K16 | Capital event milestone dates and denominator; chronology by supported dates; no invented transaction; preserve conflict | ref 05 §§6–7 |
| K17 | Main agent coordinates; one bounded wiki-curator; shared Wiki, not private memory | ref 09 §§1–3 |
| K18 | Worker dispatch context and progressive reading | ref 09 §4 |
| K19 | Worker returns proposals/evidence/calculations/gaps; no chain-of-thought or persistence claim | ref 09 §5 |
| K20 | Child permission intersection; no recursion/extra budget; cancellation/revocation blocks late submission | ref 09 §8 |
| K21 | User-editable Wiki; new/material change review_required; validation scope limited; human rejection; auto-validation off | ref 10 §§3,11; ref 11 §7 |
| K22 | Expected revision and consistent multi-page change set; one authoritative commit boundary | ref 10 §§2,4,6 |
| K23 | External edit imported as pending revision; conflicts visible; no silent overwrite | ref 10 §§5,8 |
| K24 | Source additions/corrections/withdrawals identify affected pages; proposals only; frozen source/page versions | ref 10 §7 |
| K25 | Authorization/review-scope filter before retrieval; recall/deduplicate/budget/review; zero hit not proof of absence | ref 08 §3.4; SKILL.md WF03 |
| K26 | Separate create/execute/propose/save/project/review receipts; partial state and idempotent retries | refs 08 §§3.7–3.9, 8; 10 §10 |
| K27 | Recoverable initialization/write/source/concurrency/budget/cancel/revocation; safe diagnostics | refs 08 §7; 09 §§8–9 |

## 4. Knowledge SPEC acceptance scenarios WK01–WK13

| ID | Scenario | Skill example / rule coverage |
|---|---|---|
| WK01 | Two source-less projects get separate empty Wikis; no parse/model request; categories undetermined; same-name pages isolated | Example 01; refs 03 §6, 08 §§2–3 |
| WK02 | Initialization failure and idempotent repair; existing content preserved | Example 01; ref 08 §§3.2,7 |
| WK03 | Deep directories, move/rename history, path escape and limits | Example 10; refs 07 §10, 08 §§3.6,7 |
| WK04 | Multi-period tax data consolidated with period/value/citations | Example 03; refs 03 W12, 05 §§7–8 |
| WK05 | Reproducible patent statistics and complete register; no false completeness/classification | Example 08; refs 03 W06, 05 §8 |
| WK06 | Ownership history/current table/canonical identity; missing events not invented | Example 04; refs 03 W02, 05 §§6,9 |
| WK07 | Extension rules, fixed taxonomy and comparable metric definitions | Example 07; ref 03 §§4,8 |
| WK08 | Source change impacts only related pages; concurrent human edits preserved; consistent multi-page state | Example 09; ref 10 §§5–7 |
| WK09 | Worker scope/recursion/budget/cancellation/retry controls | Example 10; ref 09 §§7–9 |
| WK10 | New content does not inherit whole-page validation; model/technical/human checks distinct | Example 09; refs 10 §3, 11 §3.8 |
| WK11 | Save/projection recovery and external-edit conflict | Example 10; refs 08 §§3.7–3.9, 10 §8 |
| WK12 | Semantic relationship separate from evidence support; missing source/truncation visible | Example 04; refs 04, 07 §9 |
| WK13 | Wiki can be built from project, P1 and shared harness without a second processing engine | SKILL.md §§8–9; refs 08–09 |

## 5. Taxonomy acceptance T01–T07 mapping

| ID | Requirement | Skill destination |
|---|---|---|
| T01 | Same 14 stable first-level IDs across companies; extensions only add subtopics | ref 03 §§1–2 |
| T02 | Complete extension definition, boundaries and version; no duplicate topics | ref 03 §4 |
| T03 | Applicable/missing, not applicable and undetermined distinguishable | ref 03 §6 |
| T04 | Same-name different entities not merged; one identity for multiple roles | refs 03 §1, 05 §4, 07 §4 |
| T05 | Move/rename/split preserves stable references/history; no second canonical ownership table | refs 03 §5, 07 §§5,10 |
| T06 | Comparable categories/metric definitions are maintained; cross-company analysis is outside this skill | ref 03 §8; SKILL.md §2 |
| T07 | All categories have definition/page conditions/sources/presentation rules; coverage is not production quality | ref 03 §2; ref 11 |

## 6. Quality Definition mapping

| Quality requirement | Skill destination |
|---|---|
| Faithful synthesis | refs 04–06, 11 §3.1 |
| Evidence/citation correctness | ref 04 §12; ref 11 §3.2 |
| Numerical and scope correctness | refs 04 §5, 05 §7, 07 §6; ref 11 §3.3 |
| Reproducible calculations | ref 05 §8; ref 11 §3.4 |
| Organization and taxonomy | refs 03, 05; ref 11 §3.5 |
| Cross-page consistency | refs 05 §9, 07 §5; ref 11 §3.6 |
| Incremental integrity | ref 10; ref 11 §3.7 |
| Review honesty | ref 10; ref 11 §3.8 |
| Isolation and recovery | ref 08; ref 11 §3.9 |
| Reference set and zero-tolerance blockers | ref 11 §§4–7 |
| Leadership-perspective preservation (approved addition) | ref 06; ref 11 §3.10 |

## 7. Additional approved requirement traceability

The user-approved leadership-perspective requirement is implemented in:

- `02_knowledge_value_framework.md`: leadership information may be valuable even when not a direct operating fact.
- `03_taxonomy_and_extensions.md`: W04 identity anchor and W06/W07/W14 subject placement; no W15.
- `04_source_and_evidence_management.md`: attribution, statement date, source location and opinion provenance.
- `05_knowledge_synthesis_and_reconciliation.md`: longitudinal perspective reconciliation.
- `06_leadership_perspectives.md`: dedicated end-to-end module.
- `07_wiki_page_and_entity_standards.md`: person and perspective record treatment.
- `11_quality_standards.md`: explicit quality requirement and reference scenario.

## 8. Known scope interpretation

The taxonomy's T06 comparability requirement is retained as a structural consistency requirement for future use. The Company Wiki Curator skill does not perform comparisons between different companies. It may compare information and knowledge within one company, as required by the approved skill scope.

## 9. Maintenance rule

Directory-decision update (2026-11-06, skill 0.2.0): K04 and WK03 retain unlimited business-required depth while distinguishing capability from recommended layout; T02 distinguishes navigation grouping from semantic extension; T05 preserves identity/history during justified moves. Implementation guidance: SKILL rule 21, WF02/WF05 and proposal validation; ref 03 §5 owns the decision procedure; refs 07/09 cover granularity and main/worker review; ref 11 and example 11 cover organization quality. No new backend depth limit or rationale field is implied. The examples are synthetic review cases, not executed-model acceptance evidence.

When P2, Knowledge SPEC, taxonomy or quality requirements change:

1. Identify affected requirement IDs and affected skill references/examples.
2. Update this matrix and the relevant behavioral instructions together.
3. Preserve old taxonomy and page/review history; do not silently migrate existing Wiki content.
4. Record the skill version and source requirement versions used.
5. Re-run affected examples and approved reference tests.

K04/K06/WK03/T01/T05: canonical Wnn-Chinese-title roots and stable IDs; references 03/08. K09/K11/K21-K23/WK10-WK12: four-column revision-bound evidence tables, specific brief, exact provenance, protected external table region; references 04/07/08/10/11. The first-version contract has no old-project migration requirement.

### Project vault contract

The service owns Obsidian-compatible relative links and category navigation. Keep exact citation keys/briefs and genuine relations; never guess source paths or duplicate P1 text. Sources remain one physical identity even when cited across W01–W14. Unused source nodes may remain isolated. A graph edge is not proof of business support, coverage or validation. Fixed-revision dependencies retain their original revision; do not replace them with latest values.
