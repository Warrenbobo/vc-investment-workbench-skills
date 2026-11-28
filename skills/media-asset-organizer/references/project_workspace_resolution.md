# Project and Workspace Resolution

## 1. Purpose

Resolve one authoritative company project and its authorized source, parsed and media-library locations before reading or writing catalog artifacts.

This reference follows the supplied `01_project_and_workspace_resolution.md` contract. A displayed company name or folder name is not a stable project identity.

## 2. Identity and roots

Resolve independently:

- Stable `project_id`.
- Legal/display name and aliases, where available.
- Entity/project scope needed to disambiguate the target.
- Original source root(s).
- Parsed-artifact root(s), including MinerU or other parser outputs.
- Project media-library root.
- Runtime capabilities and write authorization.

Do not assume all roots share a physical parent. Do not assume a folder called `source`, `parsed`, `media` or `wiki` is authoritative merely because of its name.

The media library is project-scoped and shared across analysis viewpoints for that same project. It is not analysis-case-specific.

## 3. Resolution procedure

1. Inspect trusted workspace/project metadata or runtime manifest before broad filesystem search.
2. Enumerate candidate projects only within authorized scope.
3. Compare stable project IDs and legal/entity scope. Distinguish group, subsidiary, brand, product and project names.
4. Identify the authoritative source and parsed roots exposed by the workspace.
5. Resolve the media-library destination using the project's storage convention or explicit user instruction.
6. Confirm read access to each source root and write authorization to the media-library root.
7. Record resolution method, roots, authorization boundaries and unresolved ambiguities in the run manifest/report.

Do not reconstruct source paths from names or infer stable IDs from folder paths.

## 4. Ambiguity and failure gates

Stop and ask the user when:

- Multiple independent projects remain plausible.
- The target project identity cannot be resolved.
- Two candidate source roots appear to represent different entity scopes and cannot safely be reconciled.
- The output location is ambiguous and no trusted workspace rule resolves it.

If a root is inaccessible, report the exact unresolved location and capability. Do not invent a substitute path, silently switch projects or write outside the authorized scope.

If read access is available but write authorization is not, an inventory-only or preview result may be produced if useful, but it must be clearly marked non-persistent. Never claim that a catalog was saved.

## 5. Source scope

Include only source and parsed directories authorized for the resolved project. A source document may discuss a parent, subsidiary, JV, customer or competitor. Its images may still be cataloged as source assets, but do not silently reclassify the depicted entity as the target company.

Preserve source-document identity and entity context where available. An image's depicted subject and the project that stores the image are separate concepts.

## 6. Manifest fields

Record, when available:

- `project_id`
- `project_display_name`
- `project_legal_name`
- `source_roots`
- `parsed_roots`
- `library_root`
- `resolution_method`
- `read_authorization`
- `write_authorization`
- `runtime_capabilities`
- `resolved_at`
- `unresolved_ambiguities`

Do not store secrets, credentials or unrelated personal data in the manifest.
