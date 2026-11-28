# 10 — Wiki and Obsidian Integration Contract

## Company Wiki Curator boundary

The Company Wiki Curator is upstream and owns source ingestion/curation, W01–W14 taxonomy, page identity, citations, source/evidence records, review and revision governance. This skill is a read-only downstream analytical consumer.

Do not create, curate, approve, modify or reorganize Wiki pages. Do not change source records, source identity, citation keys, evidence locations or taxonomy. If external findings indicate stale Wiki content, flag a suggested Wiki curation task for the curator.

## Project and evidence interfaces

Respect the curator's stable server-side `project_id`; Wiki root and source root are separate. Expected Wiki logical location is `<wiki_kb_root>/<project_id>/wiki/`, subject to actual service resolution. Use actual adapter/service contracts; do not invent APIs. Preserve the curator's provenance distinctions: source disclosure, deterministic calculation, model classification/synthesis and attributed opinion.

Important Wiki rules to preserve:
- One primary W01–W14 category per page; secondary discovery through genuine relationships/tags/search.
- Specific citation key and one-sentence brief for each citation.
- Evidence table is service-managed where the Wiki service says so; do not handwrite/duplicate it.
- Source identity is one physical identity even if referenced from several Wiki pages/categories.
- A graph edge is not proof of business support, coverage or validation.
- Fixed-revision dependencies retain original revision; do not replace with latest values.
- Preserve entity, period, units, currency, actual/forecast distinction and review status.

## Analysis-to-Wiki relationship declaration

For each analytical document, declare genuine relationships to the exact relevant Wiki Markdown pages. One analysis dimension may reference multiple Wiki pages; one Wiki page may support multiple dimensions. The analysis must explain proposition-level support; a link alone is not evidence.

This skill does not implement Obsidian Flavored Markdown syntax. Delegate wikilinks, embeds, callouts, and properties to `obsidian-markdown` and follow its installed contract. Graph color-group and vault-lifecycle guidance is provided in this reference (see 'Graph color group'). Do not duplicate these rules.

## Strict prohibited links

Do not create Obsidian wikilinks from analysis Markdown to:
- raw source files;
- parsed source files;
- source ingestion artifacts;
- source document copies or extracted chunks.

Original sources may be inspected via authorized Wiki evidence references, but inspection does not authorize a local source link. External public evidence should be recorded as external citations/research register entries, not as local source-file nodes.

Do not create analysis-to-analysis wikilinks by default. The Obsidian service may manage navigation independently without inventing analytical relations.

## Graph color group

Declare that every Markdown file produced by this skill belongs to one shared, distinct graph color group. Ensure new files and revisions retain the group. If the service cannot apply/verify it, report that limitation; do not claim success.

Graph color-group configuration (`graph.json`): write only while Obsidian is fully closed (it overwrites on exit); `path:` queries misparse hyphenated folder names, so use short ASCII codes (e.g. `path:W01`, `path:analysis`) or the Chinese category name without the `Wnn-` prefix.

## Service unavailable

Use a direct filesystem fallback only if the runtime explicitly authorizes direct writes and the Obsidian skill's documented fallback applies. Do not improvise a competing link manager. If no authorized fallback exists, produce the analytical content and report that link/group persistence remains blocked.
