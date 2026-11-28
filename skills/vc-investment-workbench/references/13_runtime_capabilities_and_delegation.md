# 13 — Runtime Capabilities and Delegation

## Portable behavior
This skill must run in a single-agent environment. Multi-agent delegation is an optional optimization, not a prerequisite. Do not assume a specific filesystem, shell, browser, web search, document parser, Wiki API, Obsidian API or worker function.

## Capability discovery
Before using a capability, inspect the installed runtime/tool catalog and the relevant skill/service contract. Confirm operation, input schema, authorization, project scope and output semantics. Do not infer APIs from examples or invent function names.

## Capability classes
- project/Wiki discovery and retrieval;
- source artifact inspection (PDF, DOCX, XLSX, PPTX, images as supported);
- public web research and URL retrieval;
- filesystem read/write or artifact service;
- Obsidian vault management;
- optional worker/delegation runtime;
- versioning/conflict detection.

## Delegation
If supported, delegate bounded dimensions to workers with a task contract containing: project/case identity; approved thesis/hypotheses; dimension scope; authorized roots; source/Wiki access rules; evidence/confidence framework; expected output schema; no-thesis-change/no-overall-judgment constraints; dependency register fields. Workers must return evidence clusters, contrary evidence, confidence rationale and unresolved gaps. Main agent owns thesis, case identity, dependency register, cross-dimensional reconciliation, final validation and user reporting.

Do not delegate the same proposition without a reason. Avoid duplicated research and conflicting writes. Prefer workers to return drafts to the main agent rather than directly modifying shared control artifacts. If parallel execution is unavailable, execute sequentially.

## Failure and fallback
If a capability is absent, do not simulate success. Continue only with the subset that remains authorized and valid. Distinguish analysis content completion from persistence, indexing, Obsidian-link validation and graph configuration. Report exact blocked operations and their consequences.

## Safe writes
Use the runtime's supported write API. Check destination and existing case before write. Preserve prior versions and user edits. Detect conflicts where supported; if conflict detection is absent or a write may overwrite user changes, stop and report rather than destructively overwrite.
