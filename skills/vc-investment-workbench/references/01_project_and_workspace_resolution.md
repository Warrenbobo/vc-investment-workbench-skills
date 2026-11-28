# 01 — Project and Workspace Resolution

## Purpose
Resolve one authoritative company project and its Wiki/source locations before reading or writing analysis artifacts.

## Authority and identity

The Company Wiki Curator contract requires stable server-side `project_id`; a displayed company name is not a project identity. Use the trusted project/vault service or runtime manifest if available. Do not infer or synthesize IDs from folder names.

Resolve independently:
- project identity (`project_id`, legal/display name, aliases, entity scope);
- Wiki root (the Wiki curator describes `<wiki_kb_root>/<project_id>/wiki/` as its expected logical location);
- source root and authorized raw/parsed artifact locations;
- analysis root/case registry;
- available service/runtime capabilities and write authorization.

Preferred logical shape only:

```text
<project_root>/
├── source/{raw,parsed}/
├── wiki/<wiki_categories>/
└── analysis/<analysis_case_id>__<thesis_slug>/
```

Do not assume all roots share a physical parent. A folder called `wiki` is not authoritative merely because of its name.

## Resolution procedure

1. Inspect trusted workspace/project metadata before broad filesystem search.
2. Enumerate candidate company projects only within authorized scope.
3. Compare stable project IDs and legal entity identity; distinguish group, subsidiary, brand, product and project names.
4. Identify the Wiki service/adapter and its supported retrieval methods. Follow its own authority and storage contract.
5. Identify source artifact IDs/versions exposed by the Wiki. Do not reconstruct source paths.
6. Inspect the analysis root for existing case manifests. Do not assume a folder name alone proves a valid case.
7. Record resolved roots and identity in the analysis manifest.

## Ambiguity and failure gates

Stop and ask the user when multiple independent company projects remain plausible or the target entity cannot be resolved. Never combine evidence from separate companies. If Wiki access is unavailable, state that prerequisite failure; do not initialize a Wiki or substitute raw-only analysis without explicit user direction and a separate authorized scope. If a root is inaccessible, report exact unresolved location/capability; do not invent a path.

## Multi-entity materials

If a document discusses parent, subsidiary, JV, customer or competitor entities, classify each claim's subject. Include subsidiary facts in target-company analysis only where the ownership/control/operational relationship and relevance are clear. Do not mistake a group-level result for target-entity performance.

## Project identity manifest fields

- project_id (exact stable ID, if available)
- legal_name and display_name
- aliases
- entity scope and group relationship
- wiki_root and resolution method
- source_root and resolution method
- analysis_root
- runtime/service capabilities discovered
- access/authorization boundaries
- resolution timestamp and unresolved ambiguities
