# 08 — Wiki Operations and Storage

## 1. Purpose

Specify the minimum capability contracts an agent harness must expose for safe Wiki management. These are tool-agnostic requirements, not prescribed API names or implementation choices. Map them to actual tools available in the current environment. Never invent an operation or claim it exists.

## 2. Storage and identity

The preferred logical layout (a convention, not a mandatory filesystem contract — the actual folders are discovered dynamically):

```text
<project_root>/
├── source/
│   ├── raw/      # original uploaded files
│   └── parsed/   # P1 parsed artifacts
└── wiki/         # P2 thematic pages
    ├── W01-主体与集团结构/
    ├── ...
    └── W14-战略、预测与拟议交易/
```

- Resolve the authoritative project identity first, preferably the stable server-side `project_id`, never the displayed company name alone.
- Do not assume the source and Wiki directories physically reside under the same root; discover the actual layout dynamically.
- If more than one company project is detected, resolve the target company with the user before reading or writing.
- Related entities within a company project do not become separate projects solely because they are different legal entities.
- Renaming the company or changing its source root does not change Wiki ownership or content.
- Unknown same-name directories must not be overwritten.
- The system may initialize a Wiki even when no source root is connected.
- The Wiki may use any business-required nested directory depth, subject to platform limits.

## 3. Capability inventory

### 3.1 Context and authorization

Required operations:

- Resolve trusted tenant, project, session, parent task and stable `project_id`.
- Resolve the authorized Wiki root and current project state.
- Retrieve permitted source IDs/versions and allowed retrieval scope.
- Check allowed read/write/submit/review operations, model destination and cumulative budget.
- Check cancellation, lease and authorization revocation state.

Authorization must be enforced server-side before retrieval and again at submission. Child authorization is the intersection of parent task, project and domain permissions.

### 3.2 Initialization and navigation

Required operations:

- Inspect Wiki existence and initialization state.
- Initialize a project Wiki idempotently.
- Inspect and repair partial initialization.
- List directories/pages and retrieve taxonomy/applicability metadata.
- Read page metadata, stable IDs, aliases, current revisions and historical locations.

Initialization is complete only when the directory is ready. Partial failure must be represented as `initializing` or `failed` and be safely retryable. Initialization must not copy/register/parse sources or invoke a model. Do not pre-create blank pages or empty category directories.

### 3.3 Source retrieval

Required operations:

- List authorized source versions and parsed artifacts.
- Read source metadata, digest/quality flags and parse coverage.
- Retrieve specific parsed sections/pages/blocks/tables/cells or supported locations.
- Retrieve source version and artifact identity for citations.

Use P1 artifacts. The skill does not rebuild the parser. Progressive reading is preferred for large materials.

### 3.4 Wiki retrieval

Required operations:

- Search pages, aliases, entity profiles, observations, events, citations and relationships.
- Read page content and metadata.
- Read a specific page revision and review scope.
- Retrieve canonical records and version/effective-date information.
- Retrieve relevant proposals, pending changes and synchronization conflicts.

Retrieval must be constrained to the project, authorized source scope and page review scope before search/recall. Then apply deduplication, budget trimming and support checks. A zero-result search does not prove non-existence.

### 3.5 Classification and records

Required operations:

- Retrieve W01–W14 taxonomy and current taxonomy version.
- Read applicability, coverage and project-scoped extension definitions.
- Create/update a page or structured observation/event proposal.
- Create/update a canonical record proposal.
- Create/update semantic relationships and provenance dependencies.
- Register/version a project-scoped extension within authorization.

### 3.6 Page and directory management

Required operations:

- Create a page with stable ID.
- Update a page against an expected revision.
- Move/rename a page without changing its stable identity.
- Split/merge pages while preserving historical references.
- Create or move nested directories within the authorized Wiki root.
- Retrieve path limits and validate the actual target path.

The service must validate real paths, symlink/junction targets and operations against the current project Wiki. Links do not grant cross-project access. Path or size limits must produce explicit errors; do not truncate or flatten silently.

### 3.7 Proposal, change-set and persistence operations

Required operations:

- Create a proposed revision/change set.
- Inspect proposal diff and affected page/record set.
- Validate citations, source references, taxonomy and expected revisions.
- Submit an authorized change set using a single authoritative commit boundary for related page changes.
- Retrieve authoritative revision IDs and persistence receipt.
- Retrieve file/Markdown projection status separately.
- Retry idempotently and inspect partial failure/recovery state.

Check `expected_revision` before submission. Related multi-page changes must not leave half of a new authoritative state. A file projection failure does not undo or imply failure of an authoritative save; report each state separately according to the service receipt.

### 3.8 Review operations

Required operations:

- Retrieve review state and exact reviewed content/revision/evidence scope.
- Submit content as `review_required` by default.
- Record a human/authorized review decision when explicitly authorized.
- Preserve rejected content/history and reviewer rationale.

Automatic validation is disabled unless a separate approved policy and qualification test exist. The agent must not approve its own work.

### 3.9 Governance and diagnostics

Required operations:

- Enforce idempotency keys and cumulative budgets.
- Cancel tasks and prevent post-cancellation work or late submissions.
- Enforce lease expiry and authorization revocation.
- Retrieve safe task state and error codes.
- Recover from initialization, write, projection, source, concurrency and budget failures.

Ordinary diagnostics must not log private source text, prompts, credentials, tool arguments containing sensitive content or private chain-of-thought. Store only safe operation identifiers, status and error codes as permitted.

## 4. Operation contract template

Document each actual operation using this structure:

```text
Operation name (actual harness name):
Capability group:
Purpose:
Preconditions:
Required inputs:
Optional inputs:
Authorization checks:
Expected outputs/receipt:
Possible failure states:
Retry/idempotency behavior:
Side effects:
Data returned or persisted:
```

Do not put invented API names in the skill. A capability may be implemented by one tool or multiple tools, but its behavioral contract must be satisfied.

## 5. Minimum read/write operation matrix

| Operation | Read-only / write | Required behavior |
|---|---|---|
| Resolve project context | Read | Return trusted project/tenant/session identity and Wiki root. |
| Check permissions | Read | Return permitted scope before any data retrieval/write. |
| Inspect/initialize Wiki | Read/write | Idempotent initialization; no source parsing/model invocation. |
| List/search/read Wiki | Read | Project-scoped and review-scope-aware retrieval. |
| List/read source artifacts | Read | Authorized P1 source/version/location retrieval. |
| Read taxonomy/extensions | Read | Stable W01–W14 and extension versions. |
| Create/update page proposal | Write proposal | Stable page ID, category and expected revision. |
| Create/update observation/event | Write proposal | Structured values/events with source support. |
| Create/update canonical record | Write proposal | One authoritative current record with version/effective date. |
| Create/update relationship | Write proposal | Explicit semantic/provenance relationship type. |
| Register extension | Write proposal | Complete project-scoped definition and version. |
| Inspect diff/change set | Read | Show all affected pages and expected revisions. |
| Submit change set | Authoritative write | Authorization and revision checks; one consistent commit boundary. |
| Read persistence receipt | Read | Confirm authoritative save and revision IDs. |
| Read projection status | Read | Confirm file/Markdown synchronization separately. |
| Read/record review | Read/write | Exact review scope; human-authorized decision only. |
| Cancel/retry/diagnose | Control | Respect cancellation, cumulative budget and idempotency. |

## 6. Direct filesystem access

Filesystem access may be used only where the runtime explicitly authorizes it and the service contract allows it. It must not bypass authoritative authorization, revision checks, change-set consistency or persistence receipts. A raw Markdown write is not proof that the Wiki service accepted the content.

Do not delete user files. When moving/renaming a managed page, preserve historical projection/path references; if a path is occupied by an unmanaged user file, do not overwrite it.

## 7. Failure handling

| Failure | Required behavior |
|---|---|
| Project unresolved or ambiguous | Stop before retrieval/write; ask for the minimum clarification. |
| Permission denied | Stop the affected operation; do not retry with broader scope. |
| Wiki initialization partial | Report `initializing`/`failed`; retry idempotently if authorized. |
| Source unavailable/unreadable | Continue only with accessible authorized sources; report exact coverage limitation. |
| Path escape/symlink/junction issue | Reject the operation. |
| Path/size limit | Report explicit platform limit; do not truncate/flatten. |
| Expected revision conflict | Do not overwrite; refresh, reconcile against human edit and prepare a new proposal. |
| Citation/validation failure | Do not submit affected proposal until repaired or explicitly reported as blocked. |
| Budget exhausted | Stop; preserve completed results and cumulative budget. |
| Cancelled/lease expired/revoked | Stop further requests and block late submission. |
| Persistence failure | Report failed/partial; do not claim save. Retry only idempotently and within original budget. |
| Projection failure | Report authoritative save and projection separately; follow service recovery path. |
| Output truncated/invalid | Treat as failure; at most one format repair using original cumulative budget. Never treat truncated output as complete. |

## 8. Persistence vocabulary

Use precise status language:

- `planned`: operation planned, not executed.
- `proposed`: change prepared but not submitted.
- `submitted`: service accepted submission request; authoritative save not yet confirmed unless receipt says so.
- `persisted`: authoritative Wiki service confirms saved revision.
- `projection_synced`: file/Markdown projection is confirmed synchronized.
- `review_required`: saved content awaits review.
- `validated`: authorized review confirms the specific content/revision/evidence scope.
- `rejected`: human/authorized reviewer rejected the defined scope.
- `failed` / `partial` / `cancelled`: exact task or operation state.

Never collapse these into one “done” status.

## 9. Shipped workspace adapter

The Python workspace maps the illustrative records in these references to its strict `Proposal` schema. Use the actual tool schema, not the illustrative YAML as a tool argument. `wiki_get_context` reads the map or a granted page; `wiki_read_source` reads granted P1 blocks (follow `next_offsets`); `wiki_calculate` checks arithmetic; `wiki_dispatch` delegates a bounded topic; `wiki_submit_proposal` validates a worker proposal; `wiki_coordinate` combines related proposals; `wiki_publish` performs the main agent's authorized commit. Only use tools present in the current session.

A proposal contains `request_id` and `page_operations`. Each new page uses `expected_revision: 0`, no `page_id`, a relative forward-slash `.md` path such as `W02-股权、资本沿革与股东权利/当前股权.md`, `title`, `primary_category`, `subject`, `markdown`, `observations` and `citations`. Updates copy the existing page ID and expected revision. Do not use absolute paths, Windows backslashes, unprefixed or independently translated category titles as path roots, or invented transport fields. When a block supplies `citation_identity`, copy that entire object and add an exact `quote` from its text plus a specific one-sentence `brief`; do not rename its fields. A citation copies `source_version_id`, `job_id`, **`artifact_id`**, `digest` from the returned source and `block_id`, complete `locator` and an exact `quote` from the returned block. Give it a local `key`; observations refer to that key in `supports`. Retain citation keys in Markdown as `[cite:key]`. Never infer artifact identity from its filename.

For leadership perspectives, use stable observation `key`, disclosed speaker in `subject`, explicit statement type in `predicate`, statement date in `as_of`, forecast horizon in `period`, role-at-date and conditions in `scope`, faithful/original text in `value`/`original_value`, and exact citations in `supports`. Keep `nature: attributed_opinion` for personal views. Record separately evidenced actual developments as distinct `source_disclosed` observations with `actual_forecast: actual`. Preserve earlier records when adding changed views; explain their dated relationship in the page timeline. Cross-page dependencies bind page ID, revision and observation key. Unknown dates, roles and conditions remain explicitly unknown. These field mappings do not prove semantic completeness or replace human review.

The first path component must equal the task taxonomy `directory_name` for `primary_category`. Bare Wnn roots are rejected. Never submit server-owned `evidence_rows`, `rendered_markdown`, source filenames or table numbers. The service freezes these at publication. External edits may change body text but must preserve the generated evidence region and reference links; change evidence through a structured proposal, not filesystem edits. Revision reads preserve the table snapshot even when source availability changes.

### Project vault contract

The service owns Obsidian-compatible relative links and category navigation. Keep exact citation keys/briefs and genuine relations; never guess source paths or duplicate P1 text. Sources remain one physical identity even when cited across W01–W14. Unused source nodes may remain isolated. A graph edge is not proof of business support, coverage or validation. Fixed-revision dependencies retain their original revision; do not replace them with latest values.

For Obsidian markdown link syntax (escaping ASCII spaces/parentheses, parse-aware verification) and vault config (`.obsidian/` location, `graph.json` write timing, color-group legend), follow the `obsidian-vault-management` skill rather than restating those mechanics here. When the Wiki service is unavailable and the runtime authorizes direct filesystem writes, the agent applies this same contract itself: it still emits the four-column evidence table with relative source links and a per-row `brief` (never bullet lists), and never invents citations or source paths.
