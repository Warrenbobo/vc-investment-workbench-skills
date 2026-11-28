# Example 01 — Empty Wiki Initialization

## Scenario

A user creates a company project by entering a company display name. No source root is connected yet. The user asks: “Initialize the Company Wiki for this project.”

## Trusted context

- The harness provides a trusted `project_id` and tenant/session context.
- The user is authorized to initialize the Wiki.
- No Wiki directory currently exists for this project.
- No source root or P1 artifacts are connected.

## Expected agent behavior

1. Resolve the trusted project ID and authorized Wiki root. Do not derive a directory name from the company display name.
2. Check whether a Wiki already exists before creating anything.
3. Initialize the empty Wiki idempotently.
4. Do not copy, register, parse or inspect sources; do not call Mineru; do not invoke a model for knowledge synthesis.
5. Do not create blank Markdown pages or empty W01–W14 directories.
6. Set all 14 category applicability values to `undetermined` if the service initializes category metadata.
7. Wait for the service to confirm directory readiness.

## Expected outcome

- One empty Wiki associated with the stable project ID.
- Logical location `<wiki_kb_root>/<project_id>/wiki/`.
- No fabricated company facts or pages.
- No source-processing activity.
- Category applicability is `undetermined`, not `not_applicable`.

## Failure variant

Suppose directory creation succeeds but metadata initialization fails. The agent must report `initializing` or `failed`, not complete success. An authorized retry should repair the same Wiki idempotently without creating a second project or overwriting unknown same-name content.

## Example user report

“Wiki initialization is incomplete. The project Wiki directory was created, but the service did not confirm metadata readiness. No source files were read or parsed. Status: `failed` (repair can be retried).”

## Checks

- [ ] Stable project ID used.
- [ ] Wiki root separate from source root.
- [ ] No model or parsing request.
- [ ] No empty page/category tree created.
- [ ] All categories remain undetermined.
- [ ] Partial failure not reported as success.
- [ ] Retry is idempotent and preserves existing content.
