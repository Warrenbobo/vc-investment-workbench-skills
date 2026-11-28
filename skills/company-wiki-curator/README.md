# Company Wiki Curator Skill

**Skill version:** 0.2.0 (directory-decision guidance, 2026-11-06)  
**Taxonomy baseline:** 1.0.0 (2026-11-04)  
**Language:** English instructions; authoritative W01–W14 category names retain Chinese and English labels.

## Purpose

A portable Agent Skills package for managing the lifecycle of an individual company's investment-research knowledge Wiki. It guides an agent to evaluate knowledge value, extract and preserve evidence, classify and synthesize knowledge, retrieve and reconcile information within one company, maintain pages and revisions, and report persistence/review status.

## Package contents

- `SKILL.md` — activation, role, boundaries, workflow routing, mandatory rules and reference-loading map.
- `references/` — 12 detailed behavioral and operational references.
- `examples/` — 11 synthetic behavioral examples plus this index.
- The current product loader mounts `SKILL.md` and `references/*.md`; examples are repository-side evaluation material. Runtime directory decisions are fully specified in reference 03 §5, not dependent on loading an example file.
- `QUALITY_DEFINITION.proposed.md` — proposed narrow update to the supplied quality definition, adding leadership-perspective preservation checks.

## Installation/use

Place the `company-wiki-curator/` directory in the target agent's skills directory, following that harness's skill-discovery convention. Keep the directory name and `SKILL.md` together. The skill is designed to be portable; actual tools must be mapped to the capability contracts in `references/08_wiki_operations_and_storage.md`.

Do not assume the target harness exposes the required operations. Before enabling write workflows, map and verify the actual operations for project resolution, authorization, Wiki retrieval, source retrieval, proposal/change-set creation, expected-revision checks, authoritative submission, persistence receipts and projection status.

## Authority

The skill does not replace the product requirements or the Wiki service. Its behavior is subordinate to the P2 feature requirements, Knowledge SPEC, WIKI_TAXONOMY and QUALITY_DEFINITION. See `references/12_requirements_traceability.md`.

## Important scope boundary

This skill manages knowledge within one company project. It does not perform cross-company comparisons, investment recommendations, valuations, legal judgments or autonomous public-web research.

## Leadership perspectives

The skill explicitly preserves material founder, co-founder and CEO opinions, predictions, beliefs and understanding about technology evolution, market evolution and the company's future blueprint. They remain attributed perspectives, not facts or agent-generated leadership assessments.

## Draft status and limitations

This is a detailed behavioral skill draft. It does not prove that a particular agent harness has the required Wiki tools, that the P2 service has been implemented, or that production quality thresholds have been met. The capability contracts must be mapped to actual tools. Production numerical thresholds and real-business gold standards remain subject to Owner approval.
