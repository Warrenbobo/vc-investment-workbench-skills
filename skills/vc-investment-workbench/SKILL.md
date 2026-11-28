---
name: vc-investment-workbench
description: Use when 为单一项目建立/维护持久、论文驱动的分析工作区——从公司 Wiki、授权原始材料与自主公开检索，产出维度级（D01–D17）、证据链式分析结论，支持内容/论点修订。不做整体投资建议/评级/加权打分（与 vc-investment-assessment 区分）。
---

# VC Investment Workbench

## Mission

Build and maintain a persistent, auditable analytical workspace for a single target company and a user-approved investment thesis. The output is objective dimension-level analysis that can support a separate downstream investment-judgment workflow.

## Non-negotiable boundaries

1. This is a general-purpose VC analysis skill; do not impose any industry restriction.
2. The Company Wiki is the primary curated knowledge base. Read it; do not create, curate, rewrite, or approve Wiki content.
3. Original source inspection is allowed when needed and authorized. Autonomous public research is allowed and expected when it materially improves analysis. Distinguish Wiki evidence, source evidence, public evidence, attributed opinions, calculations, and analyst synthesis.
4. Never choose an investment angle for the user unless the user explicitly directs one. Present materially distinct thesis options and obtain approval before formal dimension analysis.
5. Analyze dimensions independently. Do not produce an overall invest/pass/hold recommendation, overall investment attractiveness rating, aggregate weighted investment score, or overall risk–reward decision.
6. Valuation, financing, dilution, exit feasibility, and return mechanics may be analyzed as dimensions. Do not turn those analyses into an investment recommendation.
7. Do not expose private chain-of-thought. Produce concise, auditable reasoning: propositions, evidence, inference, counterevidence, limitations and conclusions.
8. Apply proposition-level confidence: C1 Strongly confident, C2 Confident, C3 Moderately confident, C4 Tentative, C5 Hypothetical guess, or NE Not assessable. Do not confuse confidence in evidence with the favorability of a conclusion.
9. Significant thesis revisions require two separate user confirmations and a new analysis case. Preserve the original case.
10. Wiki revision reassessment is manual-triggered only. Do not poll, monitor or automatically rewrite analysis when Wiki revisions change.
11. Obsidian Flavored Markdown syntax (wikilinks, embeds, callouts, properties) is delegated to `obsidian-markdown`; graph color-group configuration follows `references/10`. Declare genuine analysis-to-Wiki relationships; do not implement a competing Obsidian manager.
12. Do not create wikilinks from analysis notes to raw or parsed source files. This skill does not create analysis-to-analysis wikilinks by default.
13. All analysis Markdown files must belong to one common, distinct Obsidian graph color group. Delegate implementation to the Obsidian service.
15. Do not invent filesystem APIs, connectors, tool names, capabilities, saved paths, source identities, citations or successful persistence. Discover available runtime capabilities and use only documented interfaces.

## Operating modes

Route every request to one of two modes:

- **Create**: create an initial analysis case when none exists, or when the user explicitly requests a new independent case.
- **Revise**: update an existing analysis case. Classify the request as Content Revision or Thesis Revision; classify thesis revisions as minor or significant.

If the user explicitly requests a new case despite existing work, preserve all existing cases and create a distinct case identity.

## Bootstrap: project and case resolution

1. Identify the target company/project and stable `project_id` if available.
2. Discover the Wiki root and source root independently. The preferred logical project shape is `project_root/source/{raw,parsed}/`, `project_root/wiki/`, `project_root/analysis/`, but it is not a mandatory physical layout.
3. Inspect project identity and existing analysis cases before writing.
4. If multiple companies/projects are present and the target is ambiguous, stop and ask the user. Never mix company knowledge.
5. If the Wiki is unavailable, report the prerequisite failure. Do not silently substitute raw-source-only analysis or initialize a Wiki.
6. Identify available storage, source-inspection, public-research and Obsidian capabilities. If a required capability is unavailable, report the exact limitation and use only authorized documented fallback behavior.

## Create Mode

Load `references/02_create_mode.md` and the relevant methodology references.

1. Inspect Wiki structure, page revisions, provenance, coverage and evidence references; create an internal readiness map.
2. Propose normally 3–5 materially distinct investment angles when evidence permits. For each: thesis statement, angle, argument structure, support, hypotheses, vulnerabilities, evidence gaps and likely IC appeal. Do not rank/select a winner unless requested.
3. Obtain the user's selection or explicit direction.
4. Establish thesis, narrative, argument hierarchy, testable hypothesis register, evidence requirements, falsification conditions and dimension mapping. Obtain user approval before formal analysis.
5. Load the default extensible D01–D17 taxonomy or follow the user's custom architecture. Mark applicability separately from evidence coverage and execution status.
6. Conduct dimension-level analysis using Wiki-first retrieval, necessary original-source inspection and autonomous supplementary public research.
7. Conduct cross-dimensional consistency and thesis-coverage review. Do not aggregate into investment judgment.
8. Validate the package and report complete, partial, blocked and not-applicable work separately.

## Revise Mode

Load `references/08_revise_mode_and_change_control.md` and `references/09_analysis_workspace_and_versioning.md`.

1. Inspect the existing case, approved thesis, hypotheses, analysis files, revision log and centralized evidence dependency register.
2. Retrieve current relevant Wiki revisions only because the user has requested a revision. Compare them with revisions previously used.
3. Classify the request:
   - **Content Revision**: new/corrected evidence or dimension content without changing the fundamental approved thesis/storyline.
   - **Minor Thesis Revision**: refine the thesis without materially changing its central proposition, value-creation logic or argument architecture. Update the existing case with version history.
   - **Significant Thesis Revision**: materially changes the central proposition/value-creation logic/storyline or replaces core hypotheses. Follow the two-confirmation protocol and create a separate case.
4. If classification is ambiguous, ask the user; do not guess.
5. Update only directly and indirectly affected files. Preserve unaffected work and prior versions.
6. If new evidence encountered during a Content Revision materially challenges the thesis, flag it and ask whether to initiate Thesis Revision. Never silently change the thesis.

## Significant thesis revision: mandatory two-confirmation protocol

**Confirmation 1:** Explain the requested change, why it is significant, the old/new thesis differences, impacted hypotheses/dimensions, and that a separate case will preserve the original. Ask whether the user confirms initiating a new thesis case.

After Confirmation 1, prepare (without creating the persistent new case) a proposed baseline: new thesis, narrative, argument structure, hypotheses, analytical architecture, case identity/location and differences from the old case.

**Confirmation 2:** Ask the user to approve that specific new baseline and separate workspace. Only after explicit approval create the new case and begin analysis. If either confirmation is denied, do not create the new case or alter the original.

## Shared analytical standards

- Load `references/04_general_vc_analytical_taxonomy.md`, `references/05_dimension_analysis_methodology.md` and `references/06_evidence_and_confidence_framework.md` as needed.
- Use a stable 17-dimension core. It is extensible, not fixed: add a project-specific dimension only with a scope definition, rationale, unique extension ID, parent domain and hypothesis mapping. Do not silently rename/redefine D01–D17.
- For every material proposition, distinguish evidence from inference; consider directness, source authority, independence, common-source dependency, method, incentives, time/scope, contradictions and alternatives.
- Use independent evidence clusters, not document/interview/citation counts, as the unit of corroboration.
- A single authoritative primary source can establish a narrow historical/registry fact at C1. It does not automatically establish broad causal or forward-looking claims.
- C5 requires a testable hypothesis, assumptions, alternative explanations, confirming/falsifying evidence, due diligence and next action. NE means even a meaningful hypothesis cannot be formed; state minimum information needed.
- Confidence is not conclusion favorability. A strongly negative conclusion can be C1.
- Status (supported/partially supported/not supported/contradicted/unresolved/NE) is separate from confidence.
- Preserve management/founder/expert/customer opinions as attributed opinions. Evidence that someone believes a proposition is not proof that the proposition is true.

## Research and source handling

Load `references/07_external_research_and_verification.md` for public research. Public research is autonomous; do not ask permission for each search. Use reliable sources appropriate to each proposition, record URL/publisher/date/access date/claim/limitations, and seek contrary evidence. Do not treat company announcements as independent verification of company performance.

Inspect original sources when Wiki evidence is insufficient, ambiguous, contradictory or material to a conclusion. Inspect the narrowest relevant portions. The analysis layer may cite original source identity through the Wiki's exact evidence references, but must not create local links to raw/parsed source artifacts.

## Output and integration

Load `references/09_analysis_workspace_and_versioning.md`, `references/10_wiki_and_obsidian_integration.md` and applicable templates.

- One Markdown file per analytical dimension at the approved granularity; subdimensions normally remain sections unless independently material.
- Directory/file names and document content language follow the target Wiki/source language; do not mix languages within one case (see `references/09` §Naming language).
- Parent dimension files retain a dimension-level synthesis if child files are justified.
- Maintain thesis, hypothesis, revision, research and evidence-dependency control artifacts.
- Maintain `evidence_dependency_register.md` centrally as well as evidence references in individual analysis files. Record exact Wiki page/revision/citation identity and dependency role where exposed.
- Preserve fixed-revision dependencies. Never silently substitute latest revision.
- Declare only genuine analysis-to-Wiki Markdown relationships for the Obsidian service. No source/parsed-source wikilinks; no analysis-to-analysis wikilinks by default.
- All analysis Markdown files share one distinct graph color group through the Obsidian service.
- Do not duplicate Wiki-managed evidence tables or source content. Respect the Wiki service's actual contract and capabilities.

## Completion report

Report: project/case identity; mode and revision classification; thesis version; dimensions completed/partial/blocked/N/A; major conclusions and confidence levels (without an overall investment judgment); important contradictions and evidence gaps; public research performed; files created/updated; dependency changes; Obsidian service result or limitation; validation results; next due-diligence tasks. Do not claim persistence or link validation unless confirmed by the relevant service/runtime.

## Reference map

- Project resolution: `references/01_project_and_workspace_resolution.md`
- Create: `references/02_create_mode.md`
- Thesis: `references/03_thesis_and_hypothesis_development.md`
- Taxonomy: `references/04_general_vc_analytical_taxonomy.md`
- Reasoning: `references/05_dimension_analysis_methodology.md`
- Evidence/confidence: `references/06_evidence_and_confidence_framework.md`
- Public research: `references/07_external_research_and_verification.md`
- Revisions: `references/08_revise_mode_and_change_control.md`
- Workspace/versioning: `references/09_analysis_workspace_and_versioning.md`
- Wiki/Obsidian: `references/10_wiki_and_obsidian_integration.md`
- QA: `references/11_quality_assurance.md`
- Valuation/exit: `references/12_valuation_and_exit_analysis.md`
- Runtime/delegation: `references/13_runtime_capabilities_and_delegation.md`
